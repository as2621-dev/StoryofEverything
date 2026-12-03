"""Detailed grey Workbench blockout for shot B02: 15 s orbit around the blacksmith at his anvil, 9:16 H.264 MP4.

  blender -b --factory-startup -P make_blockout_b02.py -- <out.mp4> [--frames 1,72,...] [--frames-dir <dir>]

World axes: x = right of frame at start, y = depth, z = up. The smith stands at the origin and, after turning from the
forge, faces -y towards the anvil. Greys only; brighter values mark hot iron and fire so the model can find them.
"""
import math
import sys

import bpy
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
OUT = argv[0]
FRAMES = [int(f) for f in argv[argv.index("--frames") + 1].split(",")] if "--frames" in argv else []
FRAMES_DIR = argv[argv.index("--frames-dir") + 1] if "--frames-dir" in argv else None
FPS, SECS = 24, 15.0
END = int(FPS * SECS)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene


def f(sec):
    return max(1, round(sec * FPS) + 1)


def finish(o, name, grey, bevel):
    o.name = name
    if bevel:
        m = o.modifiers.new("bevel", "BEVEL")
        m.width, m.segments = bevel, 2
    o.color = (grey, grey, grey, 1)
    return o


def box(name, size, loc, grey, bevel=0.02, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=[math.radians(a) for a in rot])
    o = bpy.context.object
    o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if parent:
        o.parent = parent
    return finish(o, name, grey, bevel)


def cyl(name, r, depth, loc, grey, rot=(0, 0, 0), verts=24, r2=None, parent=None):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, vertices=verts,
                                            rotation=[math.radians(a) for a in rot])
    else:
        bpy.ops.mesh.primitive_cone_add(radius1=r, radius2=r2, depth=depth, location=loc, vertices=verts,
                                        rotation=[math.radians(a) for a in rot])
    o = bpy.context.object
    if parent:
        o.parent = parent
    return finish(o, name, grey, 0)


def sphere(name, r, loc, grey, parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=24, ring_count=12)
    o = bpy.context.object
    if parent:
        o.parent = parent
    return finish(o, name, grey, 0)


def empty(name, loc, parent=None):
    e = bpy.data.objects.new(name, None)
    sc.collection.objects.link(e)
    e.location = loc
    if parent:
        e.parent = parent
    return e


# ---------------------------------------------------------------- the smithy: open front (-y), walls x = +-3, back y = 2.6
box("ground", (40, 40, 0.1), (0, 0, -0.05), 0.86, 0)
box("floor_boards", (6, 5.2, 0.04), (0, 0.0, 0.02), 0.70, 0)
for i, x in enumerate([-2.6, -1.7, -0.8, 0.1, 1.0, 1.9, 2.75]):  # back wall planks with gaps
    box(f"back_plank_{i}", (0.82, 0.08, 3.4), (x, 2.6, 1.7), 0.66 + 0.04 * (i % 2))
for side in (-1, 1):
    box(f"side_wall_{side}", (0.1, 5.2, 3.4), (3.0 * side, 0.0, 1.7), 0.64)
    box(f"front_post_{side}", (0.22, 0.22, 3.4), (2.9 * side, -2.5, 1.7), 0.50)
box("front_beam", (6.0, 0.25, 0.3), (0, -2.5, 3.35), 0.50)
for i, y in enumerate([-1.6, -0.4, 0.8, 2.0]):  # roof beams
    box(f"roof_beam_{i}", (6.0, 0.18, 0.22), (0, y, 3.3), 0.48)
box("roof", (6.4, 5.6, 0.08), (0, 0.0, 3.5), 0.55, 0)

# forge, behind and to his left (x < 0 is his right once he faces -y; the forge sits at camera-left of the start view)
box("forge_hearth", (1.4, 1.1, 0.9), (-1.8, 1.6, 0.45), 0.42)
box("forge_fire", (0.8, 0.6, 0.12), (-1.8, 1.6, 0.95), 0.97, 0.01)         # hot coals: brightest object
cyl("forge_hood", 0.9, 0.9, (-1.8, 1.6, 1.9), 0.38, verts=4, r2=0.3, rot=(0, 0, 45))
box("chimney", (0.45, 0.45, 1.3), (-1.8, 1.6, 2.9), 0.36)
box("bellows", (0.7, 0.35, 0.22), (-2.7, 1.0, 0.75), 0.33, rot=(0, -12, 0))
cyl("quench_barrel", 0.32, 0.75, (-0.6, 2.1, 0.375), 0.45)
box("coal_bin", (0.6, 0.5, 0.45), (-2.6, 0.2, 0.225), 0.28)

# anvil on its stump, in front of him
cyl("stump", 0.3, 0.5, (0, -0.75, 0.25), 0.44)
box("anvil_foot", (0.42, 0.26, 0.12), (0, -0.75, 0.56), 0.30)
box("anvil_waist", (0.24, 0.16, 0.18), (0, -0.75, 0.71), 0.30)
box("anvil_face", (0.55, 0.2, 0.13), (0.03, -0.75, 0.865), 0.32)
cyl("anvil_horn", 0.1, 0.32, (-0.40, -0.75, 0.865), 0.32, rot=(0, 90, 0), r2=0.01)

# tool wall and bench on his left (x > 0)
box("tool_board", (1.6, 0.05, 1.0), (1.9, 2.52, 1.6), 0.58)
for i in range(6):
    box(f"tongs_{i}", (0.04, 0.03, 0.55 + 0.05 * (i % 3)), (1.35 + 0.22 * i, 2.47, 1.45), 0.25, 0)
box("bench", (0.8, 1.6, 0.85), (2.5, 0.9, 0.425), 0.50)
for i in range(4):
    box(f"shoe_{i}", (0.14, 0.14, 0.03), (2.4 + 0.05 * i, 0.5 + 0.25 * i, 0.87), 0.30, 0)

# the street outside, seen when the camera swings to the front
box("street", (40, 6, 0.02), (0, -6.0, 0.01), 0.80, 0)
box("hitching_rail", (2.4, 0.08, 0.08), (-1.0, -3.6, 0.95), 0.40)
for x in (-2.1, 0.1):
    box(f"rail_post_{x}", (0.1, 0.1, 1.0), (x, -3.6, 0.5), 0.40)
for i, (x, w, h) in enumerate([(-6.5, 4, 5), (-1.5, 5, 6.5), (4.0, 4.5, 4.5)]):  # buildings across the street
    box(f"building_{i}", (w, 3.5, h), (x, -11.0, h / 2), 0.68 + 0.05 * (i % 2))
    box(f"building_{i}_door", (0.9, 0.05, 2.0), (x, -9.24, 1.0), 0.35, 0)

# ---------------------------------------------------------------- the blacksmith: stout block figure with two jointed arms
smith = empty("smith", (0, 0, 0))
torso = cyl("torso", 0.36, 0.75, (0, 0, 1.15), 0.56, parent=smith)
sphere("belly", 0.37, (0, -0.04, 0.95), 0.56, parent=smith)
box("apron", (0.62, 0.06, 0.9), (0, -0.37, 0.95), 0.40, parent=smith)
for side in (-1, 1):
    cyl(f"leg_{side}", 0.13, 0.75, (0.16 * side, 0, 0.375), 0.46, parent=smith)
    box(f"boot_{side}", (0.17, 0.3, 0.12), (0.16 * side, -0.06, 0.06), 0.30, parent=smith)
sphere("head", 0.19, (0, 0, 1.78), 0.60, parent=smith)
cyl("neck", 0.12, 0.15, (0, 0, 1.58), 0.60, parent=smith)

# arms hang from shoulder pivots; rotating a pivot about x swings the arm forward (negative) or back.
r_sh = empty("shoulder_R", (-0.42, 0, 1.45), parent=smith)   # his right (hammer) arm, at -x when facing -y
l_sh = empty("shoulder_L", (0.42, 0, 1.45), parent=smith)    # his left (tongs) arm
for sh, side in ((r_sh, "R"), (l_sh, "L")):
    sphere(f"shoulder_ball_{side}", 0.13, (0, 0, 0), 0.56, parent=sh)
    cyl(f"arm_{side}", 0.1, 0.62, (0, 0, -0.31), 0.60, parent=sh)
    sphere(f"fist_{side}", 0.11, (0, 0, -0.66), 0.60, parent=sh)
cyl("hammer_handle", 0.03, 0.45, (0, 0, -0.85), 0.35, parent=r_sh)
box("hammer_head", (0.22, 0.1, 0.1), (0, 0, -1.08), 0.25, 0.01, parent=r_sh)
cyl("tongs_jaw", 0.025, 0.5, (0, 0, -0.95), 0.25, parent=l_sh)
box("hot_iron", (0.05, 0.05, 0.32), (0, 0, -1.25), 0.98, 0.005, parent=l_sh)   # glowing bar, later the horseshoe


def key(obj, frame, rot=None, loc=None):
    if rot is not None:
        obj.rotation_euler = [math.radians(a) for a in rot]
        obj.keyframe_insert("rotation_euler", frame=frame)
    if loc is not None:
        obj.location = loc
        obj.keyframe_insert("location", frame=frame)


# 0-1.5 s faces the forge pulling the bar; 1.5-3 s turns to the anvil.
key(smith, f(0), rot=(0, 0, -130))
key(smith, f(1.5), rot=(0, 0, -130))
key(smith, f(3.0), rot=(0, 0, 0))
key(l_sh, f(0), rot=(-55, 0, 0))
key(l_sh, f(1.2), rot=(-75, 0, 0))
key(l_sh, f(3.0), rot=(-48, 0, 0))     # bar laid on the anvil face
key(l_sh, f(12.8), rot=(-48, 0, 0))
key(l_sh, f(14.0), rot=(-105, 0, 0))   # lifts the finished shoe to his eye line
key(r_sh, f(0), rot=(-20, 0, 0))
key(r_sh, f(3.3), rot=(-30, 0, 0))
t, strike = 3.6, 0.7                   # hammer strikes, one every 0.7 s
while t + strike <= 12.6:
    key(r_sh, f(t), rot=(-165, 0, 0))            # raised
    key(r_sh, f(t + strike * 0.55), rot=(-62, 0, 0))   # hits the iron
    t += strike
key(r_sh, f(13.2), rot=(-25, 0, 0))
key(r_sh, f(15), rot=(-25, 0, 0))

# ---------------------------------------------------------------- camera: one continuous orbit, aimed at a moving target
cam_data = bpy.data.cameras.new("cam")
cam_data.lens = 24
cam = bpy.data.objects.new("cam", cam_data)
sc.collection.objects.link(cam)
sc.camera = cam
target = empty("cam_target", (0, 0, 1.2))
c = cam.constraints.new("TRACK_TO")
c.target, c.track_axis, c.up_axis = target, "TRACK_NEGATIVE_Z", "UP_Y"

PATH = [  # (sec, camera location, target location)
    (0.0, (1.6, -1.4, 0.9), (-1.2, 1.3, 1.0)),     # low over his shoulder, past him to the forge fire
    (3.0, (1.2, 1.9, 1.3), (0, -0.6, 1.0)),        # behind him as he turns to the anvil
    (4.6, (-1.6, 0.2, 1.0), (0, -0.4, 1.1)),       # round his right side, between forge and anvil
    (6.4, (-1.9, -1.8, 0.45), (0, -0.2, 1.3)),     # low hero angle, front-right
    (8.6, (-0.3, -1.2, 2.9), (0, -0.75, 0.85)),    # straight down on the anvil
    (11.0, (1.9, -2.0, 1.1), (0, -0.4, 1.1)),      # swoop down round his left
    (14.2, (0.0, -2.4, 1.5), (0, 0, 1.5)),         # front-on, chest height
    (15.0, (0.0, -2.4, 1.5), (0, 0, 1.5)),         # held
]
for sec, cl, tl in PATH:
    key(cam, f(sec), loc=cl)
    key(target, f(sec), loc=tl)
for o in (cam, target):
    for fc in o.animation_data.action.fcurves:
        for k in fc.keyframe_points:
            k.interpolation = "BEZIER"
            k.handle_left_type = k.handle_right_type = "AUTO_CLAMPED"
for fc in cam.animation_data.action.fcurves:  # hold the last 0.8 s dead still
    fc.keyframe_points[-1].co.y = fc.keyframe_points[-2].co.y
    fc.keyframe_points[-1].handle_left_type = "VECTOR"

# ---------------------------------------------------------------- render: Workbench greys, sun from high front-left
sc.render.engine = "BLENDER_WORKBENCH"
sh = sc.display.shading
sh.light, sh.color_type = "STUDIO", "OBJECT"
sh.show_shadows, sh.show_cavity = True, True
sh.cavity_type = "BOTH"
sh.shadow_intensity = 0.45
sc.display.light_direction = (0.5, -0.45, 0.74)
sc.world = bpy.data.worlds.new("w")
sc.world.color = (0.82, 0.82, 0.82)
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 720, 1280, 100
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, END

if FRAMES and FRAMES_DIR:
    sc.render.image_settings.file_format = "PNG"
    for fr in FRAMES:
        sc.frame_set(fr)
        sc.render.filepath = f"{FRAMES_DIR}/frame_{fr:04d}.png"
        bpy.ops.render.render(write_still=True)
sc.render.image_settings.file_format = "FFMPEG"
ff = sc.render.ffmpeg
ff.format, ff.codec, ff.constant_rate_factor = "MPEG4", "H264", "HIGH"
sc.render.filepath = OUT
bpy.ops.render.render(animation=True)
print("blockout written:", OUT)
