"""Grey Workbench blockout for shot B01 (blacksmith push-in), rendered headless to a 9:16 H.264 MP4.

  blender -b --factory-startup -P make_blockout.py -- <out.mp4> [--still <frame1.png>]

Matches the approved still: blacksmith centred, forge doorway behind, anvil at right. One eased push-in, last 0.8 s held.
"""
import math
import sys

import bpy

argv = sys.argv[sys.argv.index("--") + 1:]
OUT = argv[0]
STILL = argv[argv.index("--still") + 1] if "--still" in argv else None
FPS, SECS, HOLD = 24, 5.0, 0.8

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene


def box(name, size, loc, grey, bevel=0.03):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    m = o.modifiers.new("bevel", "BEVEL")
    m.width, m.segments = bevel, 2
    o.color = (grey, grey, grey, 1)
    return o


# Ground and the forge front wall (x = width, y = depth away from camera, z = up). Wall face at y = 2.2,
# doorway 1.7 m wide with its lintel 0.35 m above his head, as in the still. Greys spread wide so the forms read.
box("ground", (30, 30, 0.1), (0, 5, -0.05), 0.92)
box("wall_left", (3.0, 0.3, 4.0), (-2.35, 2.35, 2.0), 0.80)
box("wall_right", (3.0, 0.3, 4.0), (2.35, 2.35, 2.0), 0.80)
box("lintel", (1.7, 0.3, 1.65), (0, 2.35, 3.175), 0.80)
box("forge_back", (6, 0.2, 4.0), (0, 4.4, 2.0), 0.18)          # dark interior seen through the doorway
box("forge_hearth", (0.9, 0.8, 1.0), (-0.45, 3.8, 0.5), 0.30)
box("anvil", (0.6, 0.3, 0.75), (0.65, 2.9, 0.375), 0.40)
box("tool_rack", (0.5, 0.05, 0.5), (0.5, 4.25, 1.55), 0.35)

# The blacksmith: a stout capsule, 1.75 m tall, standing just in front of the doorway.
bpy.ops.mesh.primitive_cylinder_add(radius=0.38, depth=1.0, location=(0, 1.0, 0.88))
body = bpy.context.object
body.name = "blacksmith_body"
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.38, location=(0, 1.0, 1.38))
top = bpy.context.object
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.38, location=(0, 1.0, 0.38))
bottom = bpy.context.object
for o in (top, bottom):
    o.select_set(True)
body.select_set(True)
bpy.context.view_layer.objects.active = body
bpy.ops.object.join()
body.color = (0.55, 0.55, 0.55, 1)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.17, location=(0, 1.0, 1.88))  # head
bpy.context.object.name = "blacksmith_head"
bpy.context.object.color = (0.55, 0.55, 0.55, 1)

# Camera: 40 mm, eye level, one eased dolly-in from medium-full to waist-up, then a hold.
cam_data = bpy.data.cameras.new("cam")
cam_data.lens = 40
cam_data.sensor_fit = "AUTO"
cam = bpy.data.objects.new("cam", cam_data)
sc.collection.objects.link(cam)
sc.camera = cam
cam.rotation_euler = (math.radians(90), 0, 0)  # looking along +y
end = int(FPS * SECS)
move_end = int(FPS * (SECS - HOLD))
for frame, (y, z, tilt) in ((1, (-2.4, 1.30, 90)), (move_end, (-0.45, 1.55, 90)), (end, (-0.45, 1.55, 90))):
    cam.location = (0, y, z)
    cam.rotation_euler = (math.radians(tilt), 0, 0)
    cam.keyframe_insert("location", frame=frame)
    cam.keyframe_insert("rotation_euler", frame=frame)
for fc in cam.animation_data.action.fcurves:
    for k in fc.keyframe_points:
        k.interpolation = "BEZIER"
        k.easing = "EASE_IN_OUT"

# Workbench render: per-object greys, studio light, shadow from high front-left (midday), cavity on, no overlays.
sc.render.engine = "BLENDER_WORKBENCH"
sh = sc.display.shading
sh.light, sh.color_type = "STUDIO", "OBJECT"
sh.show_shadows, sh.show_cavity = True, True
sh.shadow_intensity = 0.55
sc.display.light_direction = (0.45, -0.35, 0.82)
sc.world = bpy.data.worlds.new("w")
sc.world.color = (0.80, 0.80, 0.80)
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 720, 1280, 100
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, end

if STILL:  # frame 1 only, to line it up against the approved still
    sc.frame_set(1)
    sc.render.image_settings.file_format = "PNG"
    sc.render.filepath = STILL
    bpy.ops.render.render(write_still=True)
sc.render.image_settings.file_format = "FFMPEG"
ff = sc.render.ffmpeg
ff.format, ff.codec, ff.constant_rate_factor = "MPEG4", "H264", "HIGH"
sc.render.filepath = OUT
bpy.ops.render.render(animation=True)
print("blockout written:", OUT)
