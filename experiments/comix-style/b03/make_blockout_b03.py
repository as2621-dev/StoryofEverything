"""Grey Workbench blockout for shot B03: the master shows the scared apprentice how to strike, 9:16 H.264 MP4.

  blender -b --factory-startup -P make_blockout_b03.py -- <out.mp4> [--frames 1,72,...] [--frames-dir <dir>]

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
FPS, SECS = 24, 13.0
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

# ---------------------------------------------------------------- two people: the stout master and the thin apprentice
def person(name, pos, rot_z, s, girth, grey, moustache=False):
    root = empty(name, pos)
    root.rotation_euler = (0, 0, math.radians(rot_z))
    root.scale = (s, s, s)
    cyl(f"{name}_torso", 0.36 * girth, 0.75, (0, 0, 1.15), grey, parent=root)
    sphere(f"{name}_belly", 0.37 * girth, (0, -0.04, 0.95), grey, parent=root)
    box(f"{name}_apron", (0.62 * girth, 0.06, 0.9), (0, -0.37 * girth, 0.95), grey - 0.16, parent=root)
    for side in (-1, 1):
        cyl(f"{name}_leg_{side}", 0.12, 0.75, (0.15 * side, 0, 0.375), grey - 0.1, parent=root)
        box(f"{name}_boot_{side}", (0.16, 0.3, 0.12), (0.15 * side, -0.06, 0.06), 0.30, parent=root)
    cyl(f"{name}_neck", 0.11, 0.15, (0, 0, 1.58), grey + 0.04, parent=root)
    sphere(f"{name}_head", 0.19, (0, 0, 1.78), grey + 0.04, parent=root)
    sphere(f"{name}_nose", 0.05, (0, -0.19, 1.78), grey + 0.04, parent=root)
    for ex in (-0.07, 0.07):
        sphere(f"{name}_eye_{ex}", 0.035, (ex, -0.165, 1.84), 0.95, parent=root)
    if moustache:
        box(f"{name}_moustache", (0.34, 0.06, 0.06), (0, -0.19, 1.71), 0.28, 0.02, parent=root)
    arms = []
    for side, x in (("R", -0.42 * girth), ("L", 0.42 * girth)):
        sh = empty(f"{name}_shoulder_{side}", (x, 0, 1.45), parent=root)
        sphere(f"{name}_shoulder_ball_{side}", 0.12, (0, 0, 0), grey, parent=sh)
        cyl(f"{name}_arm_{side}", 0.09, 0.62, (0, 0, -0.31), grey + 0.04, parent=sh)
        sphere(f"{name}_fist_{side}", 0.1, (0, 0, -0.66), grey + 0.04, parent=sh)
        arms.append(sh)
    return root, arms[0], arms[1]


def hammer(name, sh):
    cyl(f"{name}_handle", 0.03, 0.45, (0, 0, -0.85), 0.35, parent=sh)
    box(f"{name}_head", (0.22, 0.1, 0.1), (0, 0, -1.08), 0.25, 0.01, parent=sh)


def key(obj, sec, rot=None, loc=None):
    if rot is not None:
        obj.rotation_euler = [math.radians(a) for a in rot]
        obj.keyframe_insert("rotation_euler", frame=f(sec))
    if loc is not None:
        obj.location = loc
        obj.keyframe_insert("location", frame=f(sec))


box("ingot", (0.28, 0.1, 0.06), (0.03, -0.75, 0.96), 0.99, 0.005)   # the glowing ingot on the anvil face

# Apprentice: at the anvil, hammer up and trembling; flinches and backs away to the side.
app, app_r, app_l = person("apprentice", (0, 0, 0), 0, 0.9, 0.8, 0.70)
hammer("app_hammer", app_r)
key(app, 0, loc=(0, 0, 0), rot=(0, 0, 0))
key(app, 3.0, loc=(0, 0, 0), rot=(0, 0, 0))
key(app, 3.6, loc=(0.05, 0.15, 0), rot=(-8, 0, 0))          # leans back, away from the heat
key(app, 4.6, loc=(-0.7, -0.1, 0), rot=(0, 0, 60))
key(app, 5.6, loc=(-0.9, -1.6, -0.25), rot=(-10, 0, 133))   # backs round to the front of the anvil and cowers
key(app, 6.2, loc=(-0.9, -1.6, -0.25), rot=(-10, 0, 133))
key(app, 7.2, loc=(-0.9, -1.6, 0), rot=(0, 0, 133))
key(app, 7.9, loc=(-0.9, -1.6, 0), rot=(0, 0, 133))
key(app, 8.35, loc=(-0.9, -1.6, -0.1), rot=(8, 0, 133))   # knocked onto the floor by the blast
key(app, 15, loc=(-0.9, -1.6, -0.1), rot=(8, 0, 133))
t = 0.0
while t < 3.0:                                              # hammer raised, wobbling with nerves
    key(app_r, t, rot=(-140 + (8 if int(t * 4) % 2 else -8), 0, 0))
    t += 0.25
key(app_r, 3.6, rot=(-35, 0, 0))                            # drops the hammer to his side
key(app_r, 6.2, rot=(-35, 0, 0))
key(app_r, 6.5, rot=(-85, 0, 0))                           # holds the hammer out to the master
key(app_r, 6.9, rot=(-85, 0, 0))
key(app_r, 7.3, rot=(-30, 0, 0))
key(app_r, 15, rot=(-25, 0, 0))
key(app_l, 0, rot=(-48, 0, 0))
key(app_l, 3.4, rot=(-48, 0, 0))
key(app_l, 4.2, rot=(-80, 0, 30))                           # hand up to his chest
key(app_l, 15, rot=(-80, 0, 30))

# Master: watches from the side, twirls his moustache, strides in, raises the hammer high, slams it down at 8.25 s.
mas, mas_r, mas_l = person("master", (1.4, -0.2, 0), -82, 1.05, 1.15, 0.58, moustache=True)
hammer("mas_hammer", mas_r)
key(mas, 0, loc=(1.4, -0.2, 0), rot=(0, 0, -82))
key(mas, 6.0, loc=(1.4, -0.2, 0), rot=(0, 0, -82))
key(mas, 6.5, loc=(-0.3, -1.05, 0), rot=(0, 0, -48))      # walks to the apprentice and takes the hammer
key(mas, 6.9, loc=(-0.3, -1.05, 0), rot=(0, 0, -48))
key(mas, 7.15, loc=(-0.8, -0.35, 0), rot=(0, 0, -20))     # round the horn of the anvil
key(mas, 7.45, loc=(0, 0.05, 0), rot=(0, 0, 0))              # strides in to the anvil
key(mas, 15, loc=(0, 0.05, 0), rot=(0, 0, 0))
key(mas_l, 0, rot=(-15, 0, 0))
key(mas_l, 3.3, rot=(-15, 0, 0))
key(mas_l, 3.9, rot=(-150, 0, -38))                         # hand to the moustache tip
key(mas_l, 4.6, rot=(-150, 0, -38))
key(mas_l, 5.4, rot=(-40, 0, 0))
key(mas_l, 12.2, rot=(-40, 0, 0))
key(mas_l, 12.8, rot=(-150, 0, -38))                        # twirls it again, smiling
key(mas_l, 15, rot=(-150, 0, -38))
key(mas_r, 0, rot=(-15, 0, 0))
key(mas_r, 6.4, rot=(-15, 0, 0))
key(mas_r, 6.7, rot=(-70, 0, 0))                           # takes the hammer
key(mas_r, 7.45, rot=(-30, 0, 0))
key(mas_r, 7.9, rot=(-178, 0, 0))                           # hammer high over his head
key(mas_r, 8.0, rot=(-178, 0, 0))
key(mas_r, 8.25, rot=(-62, 0, 0))                           # BAM
key(mas_r, 11.8, rot=(-62, 0, 0))                           # stands in the clearing smoke
key(mas_r, 12.5, rot=(-150, 0, 20))                         # then rests the hammer on his shoulder                         # rests the hammer on his shoulder
key(mas_r, 15, rot=(-150, 0, 20))

# Sparks: bright chips fly out of the anvil at the strike and are gone by 9.2 s.
import random
random.seed(7)
for i in range(36):
    a, e = random.uniform(0, 2 * math.pi), random.uniform(0.1, 1.2)
    d = random.uniform(0.6, 1.6)
    chip = box(f"spark_{i}", (0.03, 0.03, 0.03), (0.03, -0.75, 0.97), 0.99, 0)
    chip.scale = (0, 0, 0)
    chip.keyframe_insert("scale", frame=f(8.2))
    chip.scale = (1, 1, 1)
    chip.keyframe_insert("scale", frame=f(8.25))
    chip.keyframe_insert("location", frame=f(8.25))
    chip.location = (0.03 + d * math.cos(a) * math.cos(e), -0.75 + d * math.sin(a) * math.cos(e), 0.97 + d * math.sin(e))
    chip.keyframe_insert("location", frame=f(9.0))
    chip.scale = (0, 0, 0)
    chip.keyframe_insert("scale", frame=f(9.2))


# POV shots: hide the body the camera is looking out of.
def hide(prefixes, start, end=None):
    for o in sc.objects:
        if o.name.startswith(prefixes) and o.type == "MESH":
            for sec, h in ((start - 0.05, False), (start, True)) + (((end, True), (end + 0.05, False)) if end else ()):
                o.hide_render = h
                o.keyframe_insert("hide_render", frame=f(sec))

hide(("master_head", "master_nose", "master_moustache", "master_eye"), 4.95, 6.05)
hide(("apprentice_head", "apprentice_nose", "apprentice_eye", "apprentice_neck"), 9.6)
hide(("app_hammer",), 6.75)                 # handed over: from here it is the master's hammer
hide(("mas_hammer",), 0, 6.75)

# ---------------------------------------------------------------- camera: dynamic, always on the face that matters
cam_data = bpy.data.cameras.new("cam")
cam_data.lens = 24
for sec, mm in ((0, 24), (7.75, 24), (8.0, 35), (8.45, 35), (8.6, 40), (9.3, 110), (9.55, 110), (9.6, 30), (13, 30)):
    cam_data.lens = mm
    cam_data.keyframe_insert("lens", frame=f(sec))
cam = bpy.data.objects.new("cam", cam_data)
sc.collection.objects.link(cam)
sc.camera = cam
target = empty("cam_target", (0, 0, 1.2))
c = cam.constraints.new("TRACK_TO")
c.target, c.track_axis, c.up_axis = target, "TRACK_NEGATIVE_Z", "UP_Y"

PATH = [  # (sec, camera, target). Heads: apprentice z 1.6, master z 1.87.
    (0.0, (2.4, 2.2, 1.6), (0, 0, 1.4)),            # past the master's shoulder: the apprentice, hammer up
    (1.2, (2.4, -1.8, 1.5), (0, 0, 1.55)),          # orbit wide round the master, then push in
    (3.0, (-0.2, -0.62, 1.62), (0, 0, 1.6)),        # TIGHT on the apprentice's face: anxiety, trembling
    (3.3, (-0.2, -0.66, 1.62), (0, 0, 1.6)),
    (4.1, (0.68, 0.06, 1.86), (1.4, -0.2, 1.86)),   # whip to a close-up of the master twirling his moustache
    (4.6, (0.66, 0.02, 1.86), (1.4, -0.2, 1.86)),
    (5.1, (1.12, -0.16, 1.86), (-0.8, -1.0, 1.3)),  # MASTER POV: from his eyes, looking down at the boy
    (5.9, (1.12, -0.16, 1.84), (-0.9, -1.6, 1.3)),
    (6.3, (2.2, -1.4, 1.2), (0.6, -0.7, 1.5)),      # step out of his head as he sets off
    (6.9, (1.2, -2.3, 0.55), (-0.6, -1.3, 1.35)),   # low and wide: the apprentice hands over the hammer
    (7.3, (1.3, -2.0, 0.42), (-0.3, -0.2, 1.6)),    # low hero angle: he steps to the anvil, hammer going up
    (7.5, (-0.5, -1.2, 1.5), (-0.9, -1.6, 1.55)),   # suspense: the apprentice's face, wincing
    (7.7, (-0.5, -1.22, 1.5), (-0.9, -1.6, 1.55)),
    (8.0, (0.75, -1.45, 1.05), (0.03, -0.75, 0.98)),  # tight on the anvil: the hammer comes down
    (8.25, (0.78, -1.48, 1.02), (0.03, -0.75, 0.96)), # BAM on the ingot, sparks
    (8.4, (0.75, -1.45, 1.05), (0.03, -0.75, 0.98)),
    (8.6, (-0.3, -1.0, 1.6), (-0.8, -1.5, 1.56)),     # whip to the apprentice's face
    (9.3, (-0.53, -1.26, 1.58), (-0.79, -1.5, 1.56)), # hyper zoom into his eye: the blast reflected in it
    (9.55, (-0.54, -1.27, 1.58), (-0.79, -1.5, 1.56)),
    (9.6, (-0.85, -1.5, 1.5), (0, 0.05, 1.8)),        # APPRENTICE POV: through his eyes at the smoke
    (11.0, (-0.8, -1.44, 1.5), (0, 0.05, 1.8)),       # smoke clears
    (12.2, (-0.74, -1.38, 1.5), (0, 0.05, 1.82)),     # the master emerges unharmed, grinning, moustache
    (13.0, (-0.74, -1.38, 1.5), (0, 0.05, 1.82)),     # held
]

cam_data.dof.use_dof = True
cam_data.dof.focus_object = target
for sec, fstop in ((0, 8), (2.4, 2.8), (4.6, 2.8), (5.0, 1.2), (6.0, 1.2), (6.8, 5.6), (7.3, 2.8), (8.0, 4.0), (8.6, 2.8), (9.6, 2.8), (13, 2.8)):
    cam_data.dof.aperture_fstop = fstop
    cam_data.dof.keyframe_insert("aperture_fstop", frame=f(sec))
for sec, cl, tl in PATH:
    key(cam, sec, loc=cl)
    key(target, sec, loc=tl)
for o in (cam, target):
    for fc in o.animation_data.action.fcurves:
        for k in fc.keyframe_points:
            k.interpolation = "BEZIER"
            k.handle_left_type = k.handle_right_type = "AUTO_CLAMPED"

# Hyper zoom: aim exactly at the apprentice's eye as it is at those frames (he flinches, so compute it).
eye = sc.objects["apprentice_eye_0.07"]
for sec, dist in ((9.3, 0.3), (9.55, 0.28)):
    sc.frame_set(f(sec))
    e = eye.matrix_world.translation.copy()
    fwd = (app.matrix_world.to_3x3() @ Vector((0, -1, 0))).normalized()
    cam.location = e + fwd * dist
    target.location = e
    cam.keyframe_insert("location", frame=f(sec))
    target.keyframe_insert("location", frame=f(sec))
sc.frame_set(1)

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
