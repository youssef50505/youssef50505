"""Build, render and export the Index Seal for The Cairo Index.

Run with Blender 5.x:

    blender -b -P art/blender/seal.py -- --out art/renders/seal-transparent.png \
        --stl assets/index-seal.stl --res 1600 --samples 96

The object is three stacked square frames rotated 0 / 45 / 0 degrees (an
eight-pointed khatam footprint) with a mint Y fin rising through the centre.
Everything is generated from code so the render, the STL and the preview stay
in sync.
"""

from __future__ import annotations

import argparse
import math
import os
import sys

import bpy
from mathutils import Vector


# ---------------------------------------------------------------------------
# Colour helpers
# ---------------------------------------------------------------------------

def srgb_to_linear(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def hex_linear(value: str):
    value = value.lstrip("#")
    r, g, b = (int(value[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
    return (srgb_to_linear(r), srgb_to_linear(g), srgb_to_linear(b), 1.0)


def make_material(name: str, hex_colour: str, metallic: float, roughness: float,
                  coat: float = 0.0, emission: float = 0.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = hex_linear(hex_colour)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = coat
    if "Coat Roughness" in bsdf.inputs:
        bsdf.inputs["Coat Roughness"].default_value = 0.12
    if emission and "Emission Strength" in bsdf.inputs:
        bsdf.inputs["Emission Strength"].default_value = emission
        if "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = hex_linear(hex_colour)
    return mat


# ---------------------------------------------------------------------------
# Geometry helpers
# ---------------------------------------------------------------------------

def make_frame(name: str, outer: float, inner: float, thickness: float,
               z: float, material, rot_z: float = 0.0):
    """A closed square annular prism (outer size, square hole, thickness)."""
    o = outer / 2.0
    i = inner / 2.0
    t = thickness / 2.0
    xy_outer = [(-o, -o), (o, -o), (o, o), (-o, o)]
    xy_inner = [(-i, -i), (i, -i), (i, i), (-i, i)]

    verts = []
    # top outer 0-3, top inner 4-7, bottom outer 8-11, bottom inner 12-15
    for zz in (t, -t):
        for x, y in xy_outer:
            verts.append((x, y, zz))
        for x, y in xy_inner:
            verts.append((x, y, zz))

    faces = []
    # Top and bottom rings (counter-clockwise seen from above).
    for k in range(4):
        n = (k + 1) % 4
        faces.append((k, n, 4 + n, 4 + k))              # top
        faces.append((8 + k, 12 + k, 12 + n, 8 + n))    # bottom
    # Outer sides.
    for k in range(4):
        n = (k + 1) % 4
        faces.append((k, 8 + k, 8 + n, n))
    # Inner sides.
    for k in range(4):
        n = (k + 1) % 4
        faces.append((4 + k, 4 + n, 12 + n, 12 + k))

    mesh = bpy.data.meshes.new(name + "Mesh")
    mesh.from_pydata(verts, [], faces)
    mesh.update()

    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = (0, 0, z)
    obj.rotation_euler = (0, 0, math.radians(rot_z))
    obj.data.materials.append(material)

    # Make normals consistent and bevel every edge for soft highlights.
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.normals_make_consistent(inside=False)
    bpy.ops.object.mode_set(mode="OBJECT")
    obj.select_set(False)

    bevel = obj.modifiers.new("Soft edges", "BEVEL")
    bevel.width = 0.045
    bevel.segments = 3
    bevel.limit_method = "ANGLE"
    bevel.angle_limit = math.radians(28)
    bevel.harden_normals = True
    return obj


def make_y_fin(name: str, material, z_base: float, thickness: float = 0.22,
               rot_z: float = 0.0):
    """A single watertight Y-shaped prism standing in the XZ plane."""
    outline = [
        (-0.14, 0.00), (0.14, 0.00), (0.14, 0.78),
        (0.56, 1.20), (0.56, 1.56), (0.00, 1.02),
        (-0.56, 1.56), (-0.56, 1.20), (-0.14, 0.78),
    ]
    half = thickness / 2.0
    n = len(outline)
    verts = []
    for y in (-half, half):
        for x, z in outline:
            verts.append((x, y, z + z_base))
    faces = []
    faces.append(tuple(range(n)))                    # front (-Y)
    faces.append(tuple(range(2 * n - 1, n - 1, -1)))  # back (+Y)
    for k in range(n):
        k2 = (k + 1) % n
        faces.append((k, k2, n + k2, n + k))

    mesh = bpy.data.meshes.new(name + "Mesh")
    mesh.from_pydata(verts, [], faces)
    mesh.update()

    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(material)
    obj.rotation_euler = (0, 0, math.radians(rot_z))

    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.normals_make_consistent(inside=False)
    bpy.ops.object.mode_set(mode="OBJECT")
    obj.select_set(False)

    bevel = obj.modifiers.new("Soft edges", "BEVEL")
    bevel.width = 0.04
    bevel.segments = 3
    bevel.limit_method = "ANGLE"
    bevel.angle_limit = math.radians(24)
    bevel.harden_normals = True
    return obj


def make_cylinder(name: str, radius: float, depth: float, z: float, material,
                  vertices: int = 48):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth,
                                        location=(0, 0, z))
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(material)
    bevel = obj.modifiers.new("Soft edge", "BEVEL")
    bevel.width = 0.025
    bevel.segments = 2
    bevel.limit_method = "ANGLE"
    return obj


def aim(obj, target):
    direction = Vector(target) - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


# ---------------------------------------------------------------------------
# Scene
# ---------------------------------------------------------------------------

def build_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene

    cobalt = make_material("Cobalt anodised", "#2447FF", metallic=0.72, roughness=0.26, coat=0.25)
    vermilion = make_material("Vermilion lacquer", "#FF5A2E", metallic=0.18, roughness=0.30, coat=0.45)
    ivory = make_material("Ivory ceramic", "#EDE6D6", metallic=0.0, roughness=0.36, coat=0.22)
    mint = make_material("Mint anodised", "#9FE8C8", metallic=0.78, roughness=0.20, coat=0.3)
    graphite = make_material("Graphite", "#1B2028", metallic=0.5, roughness=0.35)

    objects = []
    # Three frames: 0 / 45 / 0 degrees gives the eight-point khatam silhouette.
    objects.append(make_frame("Frame 01 - Cobalt", 4.20, 2.52, 0.30, 0.16, cobalt, 0.0))
    objects.append(make_frame("Frame 02 - Vermilion", 3.34, 1.86, 0.28, 0.63, vermilion, 45.0))
    objects.append(make_frame("Frame 03 - Ivory", 2.46, 1.16, 0.26, 1.06, ivory, 0.0))

    # A slim central pin is visible through the holes and ties the layers together.
    objects.append(make_cylinder("Axis pin", 0.075, 1.42, 0.72, mint))
    # The Y monogram rises from the top frame, turned to face the camera.
    objects.append(make_y_fin("Y monogram", mint, 1.12, 0.22, rot_z=45.0))
    # A small graphite base under the pin grounds the composition in the STL.
    objects.append(make_cylinder("Base cap", 0.19, 0.06, 1.21, graphite, vertices=48))

    # Camera: orthographic three-quarter view for the technical index look.
    cam_data = bpy.data.cameras.new("Camera")
    cam = bpy.data.objects.new("Camera", cam_data)
    bpy.context.collection.objects.link(cam)
    cam.location = (8.6, -8.6, 8.8)
    aim(cam, (0.0, 0.0, 1.10))
    cam_data.type = "ORTHO"
    cam_data.ortho_scale = 6.5
    cam_data.lens = 70
    scene.camera = cam

    # Studio lighting: warm key, cool fill, crisp rim.
    def area_light(name, location, target, energy, size, colour):
        data = bpy.data.lights.new(name, type="AREA")
        data.energy = energy
        data.shape = "DISK"
        data.size = size
        data.color = colour
        obj = bpy.data.objects.new(name, data)
        bpy.context.collection.objects.link(obj)
        obj.location = location
        aim(obj, target)
        return obj

    area_light("Key", (4.5, -5.5, 8.0), (0, 0, 1.1), 950, 5.0, (1.0, 0.94, 0.86))
    area_light("Fill", (-6.0, -3.0, 4.2), (0, 0, 1.2), 380, 4.5, (0.80, 0.89, 1.0))
    area_light("Rim", (2.5, 6.5, 6.0), (0, 0, 1.5), 800, 3.5, (1.0, 0.98, 0.95))
    area_light("Front kick", (0.0, -7.0, 1.5), (0, 0, 1.4), 160, 3.0, (0.92, 0.96, 1.0))

    # World: dark neutral, no HDRI dependency.
    world = bpy.data.worlds.new("World")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.012, 0.014, 0.018, 1.0)
    bg.inputs["Strength"].default_value = 0.35

    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 6
    scene.cycles.diffuse_bounces = 3
    scene.cycles.glossy_bounces = 3
    scene.cycles.transmission_bounces = 2
    scene.render.film_transparent = True
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.image_settings.compression = 60
    scene.view_settings.view_transform = "AgX"
    try:
        scene.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        pass
    scene.view_settings.exposure = 0.15

    return scene, objects


def parse_args(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="art/renders/seal-transparent.png")
    parser.add_argument("--stl", default="")
    parser.add_argument("--res", type=int, default=1600)
    parser.add_argument("--samples", type=int, default=96)
    parser.add_argument("--no-render", action="store_true")
    # Blender passes its own args; only parse what follows "--".
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    else:
        argv = []
    return parser.parse_args(argv)


def main():
    args = parse_args(sys.argv)
    scene, objects = build_scene()

    # Make paths relative to the repository root when possible.
    root = os.getcwd()
    out_path = args.out if os.path.isabs(args.out) else os.path.join(root, args.out)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)

    if not args.no_render:
        scene.render.resolution_x = args.res
        scene.render.resolution_y = args.res
        scene.render.resolution_percentage = 100
        scene.cycles.samples = args.samples
        scene.render.filepath = out_path
        bpy.ops.render.render(write_still=True)
        print("RENDERED", out_path)

    if args.stl:
        stl_path = args.stl if os.path.isabs(args.stl) else os.path.join(root, args.stl)
        os.makedirs(os.path.dirname(stl_path), exist_ok=True)
        bpy.ops.object.select_all(action="DESELECT")
        for obj in objects:
            obj.select_set(True)
        bpy.context.view_layer.objects.active = objects[0]
        bpy.ops.wm.stl_export(filepath=stl_path, export_selected_objects=True,
                              apply_modifiers=True, global_scale=1.0)
        print("EXPORTED", stl_path)


if __name__ == "__main__":
    main()
