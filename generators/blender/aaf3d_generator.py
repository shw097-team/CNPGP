"""Deterministic original low-poly GLB generator for CNPGP AAF-CN v1.

Run with:
  blender --factory-startup --background --python generators/blender/aaf3d_generator.py -- \
    --recipe generators/recipes/windforge-aaf3d-v1.json --out games/windforge-expedition/assets/models

This generator uses only Blender built-ins and recipe parameters.  It intentionally
does not read external meshes, images, network resources or random state.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import pathlib
import struct
import sys

import bpy


def parse_args() -> argparse.Namespace:
    argv = sys.argv
    argv = argv[argv.index("--") + 1 :] if "--" in argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--recipe", required=True)
    parser.add_argument("--out", required=True)
    return parser.parse_args(argv)


def reset() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = 24
    scene.render.fps = 24


def material(name: str, rgba: list[float]) -> bpy.types.Material:
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    mat.diffuse_color = tuple(rgba)
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf is not None:
        bsdf.inputs["Base Color"].default_value = tuple(rgba)
        bsdf.inputs["Roughness"].default_value = 0.72
        bsdf.inputs["Metallic"].default_value = 0.08
    return mat


def add_mesh(op: str, mat: bpy.types.Material, **kwargs) -> bpy.types.Object:
    getattr(bpy.ops.mesh, op)(**kwargs)
    obj = bpy.context.object
    obj.data.materials.append(mat)
    return obj


def add_cube(mat, loc, scale) -> None:
    add_mesh("primitive_cube_add", mat, size=1.0, location=loc)
    obj = bpy.context.object
    obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)


def add_uv_sphere(mat, loc, scale, segments=12, rings=6) -> None:
    add_mesh("primitive_uv_sphere_add", mat, segments=max(segments, 18), ring_count=max(rings, 9), radius=1.0, location=loc)
    obj = bpy.context.object
    obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)


def add_cone(mat, loc, radius1, radius2, depth, vertices=8, rotation=(0, 0, 0)) -> None:
    add_mesh(
        "primitive_cone_add",
        mat,
        vertices=max(vertices, 14),
        radius1=radius1,
        radius2=radius2,
        depth=depth,
        location=loc,
        rotation=rotation,
    )
    obj = bpy.context.object
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)


def add_cylinder(mat, loc, radius, depth, vertices=10, rotation=(0, 0, 0)) -> None:
    add_mesh(
        "primitive_cylinder_add",
        mat,
        vertices=max(vertices, 14),
        radius=radius,
        depth=depth,
        location=loc,
        rotation=rotation,
    )
    obj = bpy.context.object
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)


def build_scout(primary, secondary) -> None:
    add_cone(primary, (0, 0, 0.72), 0.34, 0.24, 1.05, vertices=8)
    add_uv_sphere(secondary, (0, 0, 1.38), (0.23, 0.23, 0.24), segments=10, rings=5)
    add_cone(secondary, (0, 0, 1.62), 0.34, 0.04, 0.22, vertices=8)
    add_cube(primary, (-0.38, 0, 0.88), (0.13, 0.16, 0.72))
    add_cube(primary, (0.38, 0, 0.88), (0.13, 0.16, 0.72))
    add_cube(secondary, (0, 0.16, 1.04), (0.48, 0.05, 0.16))
    add_cube(primary, (-0.18, 0, 0.16), (0.17, 0.22, 0.32))
    add_cube(primary, (0.18, 0, 0.16), (0.17, 0.22, 0.32))
    add_uv_sphere(secondary, (-0.44, 0, 1.12), (0.20, 0.24, 0.17), segments=12, rings=6)
    add_uv_sphere(secondary, (0.44, 0, 1.12), (0.20, 0.24, 0.17), segments=12, rings=6)
    add_cone(secondary, (0, 0.25, 1.15), 0.55, 0.03, 0.16, vertices=10, rotation=(math.radians(78), 0, 0))
    add_cylinder(primary, (0, 0, 0.88), 0.36, 0.12, vertices=14)


def build_hound(primary, secondary) -> None:
    add_uv_sphere(primary, (0, 0, 0.54), (0.42, 0.62, 0.36), segments=10, rings=5)
    add_uv_sphere(primary, (0, -0.58, 0.62), (0.30, 0.34, 0.29), segments=10, rings=5)
    add_cone(primary, (0, -0.68, 0.90), 0.16, 0.02, 0.28, vertices=6)
    add_cone(secondary, (0, -0.88, 0.97), 0.09, 0.02, 0.25, vertices=6)
    for x in (-0.28, 0.28):
        for y in (-0.38, 0.40):
            add_cube(secondary, (x, y, 0.22), (0.13, 0.16, 0.44))
    add_cone(secondary, (0, 0.66, 0.72), 0.12, 0.02, 0.45, vertices=6, rotation=(math.radians(65), 0, 0))
    for idx, y in enumerate((-0.30, 0.0, 0.30)):
        add_cone(secondary, (0, y, 0.88), 0.11, 0.02, 0.28, vertices=8)
    add_uv_sphere(secondary, (-0.20, -0.62, 0.78), (0.06, 0.08, 0.06), segments=10, rings=5)
    add_uv_sphere(secondary, (0.20, -0.62, 0.78), (0.06, 0.08, 0.06), segments=10, rings=5)


def build_sentry(primary, secondary) -> None:
    add_cylinder(primary, (0, 0, 0.88), 0.36, 0.72, vertices=8)
    add_uv_sphere(secondary, (0, 0, 1.36), (0.28, 0.28, 0.28), segments=10, rings=5)
    add_uv_sphere(secondary, (0, -0.28, 1.36), (0.10, 0.08, 0.10), segments=8, rings=4)
    add_cube(primary, (-0.48, 0, 0.92), (0.16, 0.24, 0.64))
    add_cube(primary, (0.48, 0, 0.92), (0.16, 0.24, 0.64))
    add_cone(primary, (0, 0, 0.35), 0.30, 0.12, 0.25, vertices=8)
    add_cube(secondary, (0.0, -0.42, 0.95), (0.62, 0.10, 0.72))
    add_cone(secondary, (-0.30, 0.0, 1.68), 0.10, 0.02, 0.36, vertices=10, rotation=(0, math.radians(-28), 0))
    add_cone(secondary, (0.30, 0.0, 1.68), 0.10, 0.02, 0.36, vertices=10, rotation=(0, math.radians(28), 0))


def build_colossus(primary, secondary) -> None:
    add_uv_sphere(primary, (0, 0, 1.25), (0.78, 0.68, 0.92), segments=12, rings=6)
    add_uv_sphere(primary, (0, -0.56, 2.05), (0.42, 0.44, 0.42), segments=10, rings=5)
    add_cone(secondary, (0, -0.72, 2.38), 0.27, 0.04, 0.48, vertices=8)
    add_cube(primary, (-0.95, 0, 1.32), (0.33, 0.38, 1.08))
    add_cube(primary, (0.95, 0, 1.32), (0.33, 0.38, 1.08))
    add_cube(secondary, (-0.91, -0.10, 0.35), (0.38, 0.45, 0.68))
    add_cube(secondary, (0.91, -0.10, 0.35), (0.38, 0.45, 0.68))
    add_uv_sphere(secondary, (0, -0.92, 1.42), (0.26, 0.20, 0.34), segments=8, rings=4)
    add_cone(secondary, (-0.62, -0.12, 2.55), 0.20, 0.03, 0.72, vertices=12, rotation=(0, math.radians(-32), 0))
    add_cone(secondary, (0.62, -0.12, 2.55), 0.20, 0.03, 0.72, vertices=12, rotation=(0, math.radians(32), 0))
    add_uv_sphere(secondary, (0, -0.42, 1.38), (0.28, 0.16, 0.30), segments=14, rings=7)
    add_cone(primary, (0, 0.0, 2.78), 0.38, 0.04, 0.72, vertices=12)


def build_crystal(primary, secondary) -> None:
    add_cone(primary, (0, 0, 0.48), 0.42, 0.03, 0.96, vertices=6)
    add_cone(secondary, (0, 0, 0.92), 0.24, 0.03, 0.52, vertices=6)
    add_cylinder(secondary, (0, 0, 0.08), 0.22, 0.16, vertices=6)
    add_cone(primary, (0.22, 0.10, 0.34), 0.18, 0.02, 0.62, vertices=10, rotation=(0, math.radians(24), 0))
    add_cone(secondary, (-0.20, -0.08, 0.30), 0.14, 0.02, 0.48, vertices=10, rotation=(0, math.radians(-22), 0))


def build_gate(primary, secondary) -> None:
    add_cube(primary, (-1.30, 0, 1.30), (0.45, 0.55, 2.60))
    add_cube(primary, (1.30, 0, 1.30), (0.45, 0.55, 2.60))
    add_cube(secondary, (0, 0, 2.48), (3.05, 0.55, 0.36))
    for x in (-0.72, 0.0, 0.72):
        add_cone(secondary, (x, -0.30, 1.52), 0.14, 0.04, 0.54, vertices=6)
    add_cone(secondary, (-1.30, 0, 2.86), 0.18, 0.03, 0.58, vertices=10)
    add_cone(secondary, (1.30, 0, 2.86), 0.18, 0.03, 0.58, vertices=10)
    add_cylinder(primary, (0, 0, 2.48), 0.12, 2.70, vertices=14, rotation=(0, math.radians(90), 0))


BUILDERS = {
    "windforge_scout": build_scout,
    "cinder_hound": build_hound,
    "slag_sentry": build_sentry,
    "mire_colossus": build_colossus,
    "aether_crystal": build_crystal,
    "forge_gate": build_gate,
}


def join_meshes() -> bpy.types.Object:
    meshes = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]
    meshes.sort(key=lambda obj: obj.name)
    bpy.ops.object.select_all(action="DESELECT")
    for obj in meshes:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = meshes[0]
    bpy.ops.object.join()
    obj = bpy.context.object
    obj.name = "MeshRoot"
    # Origin at ground center, real bounds remain in mesh coordinates.
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.normals_make_consistent(inside=False)
    bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.02)
    bpy.ops.object.mode_set(mode="OBJECT")
    return obj


def add_rig_and_clips(mesh_obj: bpy.types.Object, asset: dict) -> None:
    arm_data = bpy.data.armatures.new(f"{asset['id']}_Armature")
    arm_obj = bpy.data.objects.new(f"{asset['id']}_Rig", arm_data)
    bpy.context.scene.collection.objects.link(arm_obj)
    bpy.context.view_layer.objects.active = arm_obj
    bpy.ops.object.select_all(action="DESELECT")
    arm_obj.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    root = arm_data.edit_bones.new("Root")
    root.head = (0, 0, 0)
    root.tail = (0, 0, 0.55)
    spine = arm_data.edit_bones.new("Spine")
    spine.head = (0, 0, 0.55)
    spine.tail = (0, 0, 1.20)
    spine.parent = root
    bpy.ops.object.mode_set(mode="OBJECT")

    root_group = mesh_obj.vertex_groups.new(name="Root")
    spine_group = mesh_obj.vertex_groups.new(name="Spine")
    for vertex in mesh_obj.data.vertices:
        target = spine_group if vertex.co.z >= 0.55 else root_group
        target.add([vertex.index], 1.0, "REPLACE")
    mod = mesh_obj.modifiers.new("Armature", "ARMATURE")
    mod.object = arm_obj
    mesh_obj.parent = arm_obj

    arm_obj.animation_data_create()
    for clip_name in asset.get("animations", []):
        action = bpy.data.actions.new(clip_name)
        arm_obj.animation_data.action = action
        bpy.context.view_layer.objects.active = arm_obj
        bpy.ops.object.mode_set(mode="POSE")
        pose_bone = arm_obj.pose.bones["Spine"]
        pose_bone.rotation_mode = "XYZ"
        if clip_name == "Attack":
            keys = [(1, 0.0), (6, 0.42), (12, -0.25), (24, 0.0)]
        elif clip_name == "Walk":
            keys = [(1, 0.0), (6, 0.18), (12, -0.18), (18, 0.18), (24, 0.0)]
        elif clip_name == "Death":
            keys = [(1, 0.0), (12, 1.05), (24, 1.35)]
        else:
            keys = [(1, 0.0), (12, 0.10), (24, 0.0)]
        for frame, angle in keys:
            if frame > 1 and clip_name != "Idle":
                prev = keys[keys.index((frame, angle)) - 1][1]
            pose_bone.rotation_euler = (angle, 0.0, 0.0)
            pose_bone.keyframe_insert(data_path="rotation_euler", frame=frame)
        bpy.ops.object.mode_set(mode="OBJECT")


def decimate(mesh_obj: bpy.types.Object, ratio: float) -> None:
    bpy.context.view_layer.objects.active = mesh_obj
    bpy.ops.object.select_all(action="DESELECT")
    mesh_obj.select_set(True)
    mod = mesh_obj.modifiers.new("LOD1_Decimate", "DECIMATE")
    mod.ratio = ratio
    mod.use_collapse_triangulate = True
    bpy.ops.object.modifier_apply(modifier=mod.name)


def export_glb(path: pathlib.Path, rigged: bool) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.export_scene.gltf(
        filepath=str(path),
        export_format="GLB",
        use_selection=False,
        export_apply=not rigged,
        export_yup=True,
        export_texcoords=True,
        export_normals=True,
        export_materials="EXPORT",
        export_skins=rigged,
        export_animations=rigged,
        export_cameras=False,
        export_lights=False,
    )


def mesh_stats() -> dict:
    depsgraph = bpy.context.evaluated_depsgraph_get()
    meshes = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]
    tri_count = 0
    vert_count = 0
    points: list[tuple[float, float, float]] = []
    for obj in meshes:
        evaluated = obj.evaluated_get(depsgraph)
        mesh = evaluated.to_mesh()
        mesh.calc_loop_triangles()
        tri_count += len(mesh.loop_triangles)
        vert_count += len(mesh.vertices)
        for vertex in mesh.vertices:
            world = evaluated.matrix_world @ vertex.co
            points.append((float(world.x), float(world.y), float(world.z)))
        evaluated.to_mesh_clear()
    mins = [min(p[i] for p in points) for i in range(3)]
    maxs = [max(p[i] for p in points) for i in range(3)]
    return {
        "triangles": tri_count,
        "vertices": vert_count,
        "bounds_blender_z_up": {"min": mins, "max": maxs},
    }


def main() -> int:
    args = parse_args()
    recipe_path = pathlib.Path(args.recipe).resolve()
    recipe = json.loads(recipe_path.read_text(encoding="utf-8"))
    out_dir = pathlib.Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for asset in recipe["assets"]:
        asset_id = asset["id"]
        builder = BUILDERS.get(asset_id)
        if builder is None:
            raise SystemExit(f"no deterministic procedural builder for {asset_id}")
        for lod in asset["lod_levels"]:
            reset()
            primary = material("Primary", asset["palette"]["primary"])
            secondary = material("Secondary", asset["palette"]["secondary"])
            builder(primary, secondary)
            mesh_obj = join_meshes()
            if lod > 0:
                decimate(mesh_obj, max(0.34, 0.62 - 0.10 * (lod - 1)))
            if asset.get("rig"):
                add_rig_and_clips(mesh_obj, asset)
            path = out_dir / f"{asset_id}.lod{lod}.glb"
            if path.exists():
                path.unlink()
            export_glb(path, bool(asset.get("rig")))
            stats = mesh_stats()
            data = path.read_bytes()
            rows.append(
                {
                    "asset_id": asset_id,
                    "lod": lod,
                    "path": path.name,
                    "bytes": len(data),
                    "sha256": hashlib.sha256(data).hexdigest(),
                    "rig": bool(asset.get("rig")),
                    "animations": asset.get("animations", []),
                    **stats,
                }
            )
            print(
                "AAF3D_ROW "
                + json.dumps(
                    {"asset_id": asset_id, "lod": lod, "sha256": rows[-1]["sha256"], "triangles": stats["triangles"]},
                    sort_keys=True,
                )
            )
    print("AAF3D_DONE " + json.dumps(rows, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
