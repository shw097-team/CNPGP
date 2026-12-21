"""Headless Cycles CPU preview renders for the original Windforge 3D assets.

Usage:
  blender --factory-startup --background --python generators/blender/render_previews.py -- \
    --models games/windforge-expedition/assets/models --out evidence/windforge/renders

This opens no UI window; it writes PNG evidence for local QA/review.
"""

from __future__ import annotations

import argparse
import math
import pathlib
import sys

import bpy
from mathutils import Vector


def parse_args() -> argparse.Namespace:
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--models", required=True)
    p.add_argument("--out", required=True)
    return p.parse_args(argv)


def reset(engine: str, res_x: int, res_y: int, samples: int) -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = engine
    scene.cycles.device = "CPU"
    scene.cycles.samples = samples
    scene.render.resolution_x = res_x
    scene.render.resolution_y = res_y
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.film_transparent = False
    scene.render.image_settings.color_mode = "RGBA"
    world = bpy.data.worlds.new("PreviewWorld")
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.025, 0.04, 0.065, 1.0)
    bg.inputs["Strength"].default_value = 0.55
    scene.world = world


def add_light(kind: str, loc: tuple[float, float, float], energy: float, color=(1, 1, 1)) -> None:
    data = bpy.data.lights.new(name=f"{kind}_Light", type=kind)
    data.energy = energy
    data.color = color
    if kind == "AREA":
        data.shape = "DISK"
        data.size = 5.0
    obj = bpy.data.objects.new(f"{kind}_Light", data)
    bpy.context.scene.collection.objects.link(obj)
    obj.location = loc


def add_ground(size: float = 30.0) -> None:
    bpy.ops.mesh.primitive_plane_add(size=size, location=(0, 0, 0))
    mat = bpy.data.materials.new("GroundMat")
    mat.diffuse_color = (0.10, 0.095, 0.09, 1.0)
    bpy.context.object.data.materials.append(mat)


def add_camera(loc: tuple[float, float, float], target: tuple[float, float, float], lens: float = 48.0) -> None:
    cam_data = bpy.data.cameras.new("PreviewCamera")
    cam_data.lens = lens
    cam = bpy.data.objects.new("PreviewCamera", cam_data)
    bpy.context.scene.collection.objects.link(cam)
    cam.location = loc
    cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.camera = cam


def import_model(path: pathlib.Path, name: str, location: tuple[float, float, float], scale: float = 1.0) -> None:
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(path))
    added = [obj for obj in bpy.data.objects if obj not in before]
    root = bpy.data.objects.new(f"{name}_Root", None)
    bpy.context.scene.collection.objects.link(root)
    for obj in added:
        if obj.parent is None:
            obj.parent = root
    root.location = location
    root.scale = (scale, scale, scale)


def main() -> int:
    args = parse_args()
    models = pathlib.Path(args.models).resolve()
    out = pathlib.Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)

    # 1. Asset lineup contact sheet.
    reset("CYCLES", 1500, 560, 20)
    add_ground()
    add_light("AREA", (-4, -5, 9), 850, (1.0, 0.78, 0.55))
    add_light("AREA", (6, 2, 7), 550, (0.45, 0.72, 1.0))
    add_camera((0, -15.5, 5.4), (0, 0, 0.85), lens=55)
    lineup = [
        ("windforge_scout", -5.6, 1.35),
        ("cinder_hound", -3.35, 1.45),
        ("slag_sentry", -1.15, 1.35),
        ("mire_colossus", 1.45, 1.0),
        ("aether_crystal", 4.35, 1.55),
        ("forge_gate", 7.15, 0.72),
    ]
    for name, x, scale in lineup:
        import_model(models / f"{name}.lod0.glb", name, (x, 0.0, 0.0), scale)
    bpy.context.scene.render.filepath = str(out / "asset-lineup.png")
    bpy.ops.render.render(write_still=True)
    print("RENDERED", out / "asset-lineup.png")

    # 2. Headless 3D scene preview using the same original GLBs and arena props.
    reset("CYCLES", 1280, 720, 28)
    add_ground(24.0)
    add_light("SUN", (0, 0, 12), 2.2, (1.0, 0.82, 0.62))
    add_light("AREA", (-5, 3, 7), 500, (1.0, 0.5, 0.25))
    add_light("AREA", (5, -2, 8), 420, (0.4, 0.7, 1.0))
    add_camera((0, -13.5, 7.2), (0, 0, 1.2), lens=42)
    import_model(models / "windforge_scout.lod0.glb", "scout", (0.0, 3.0, 0.0), 1.25)
    import_model(models / "cinder_hound.lod0.glb", "hound", (-3.1, 0.6, 0.0), 1.2)
    import_model(models / "slag_sentry.lod0.glb", "sentry", (3.1, 0.6, 0.0), 1.2)
    import_model(models / "mire_colossus.lod0.glb", "boss", (0.0, -4.4, 0.0), 1.3)
    import_model(models / "forge_gate.lod0.glb", "gate", (0.0, -8.2, 0.0), 1.15)
    for idx, x in enumerate([-8.0, -5.5, 5.5, 8.0, -10.0, 10.0]):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(x, -2.5 - idx % 3, 0.65))
        bpy.context.object.scale = (1.2, 1.5, 1.3 + 0.25 * (idx % 2))
        mat = bpy.data.materials.new(f"RockMat{idx}")
        mat.diffuse_color = (0.22, 0.17, 0.14, 1.0)
        bpy.context.object.data.materials.append(mat)
    for x in (-1.8, 1.8):
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.32, depth=0.6, location=(x, 1.6, 0.3))
        mat = bpy.data.materials.new(f"CrystalMat{x}")
        mat.diffuse_color = (0.16, 0.68, 0.78, 1.0)
        bpy.context.object.data.materials.append(mat)
    bpy.context.scene.render.filepath = str(out / "arena-scene-preview.png")
    bpy.ops.render.render(write_still=True)
    print("RENDERED", out / "arena-scene-preview.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
