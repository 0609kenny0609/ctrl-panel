import json
import math
import sys
from pathlib import Path

import bpy


def parse_args() -> tuple[Path, Path]:
    args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    if len(args) != 2:
        raise SystemExit("usage: blender --background --python smoke_test.py -- PARAMS REPO_ROOT")
    return Path(args[0]).resolve(), Path(args[1]).resolve()


def reset_scene() -> None:
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)


def add_box(name: str, size: tuple[float, float, float], location: tuple[float, float, float]):
    bpy.ops.mesh.primitive_cube_add(location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return obj


def add_rounded_prism(name: str, width: float, height: float, depth: float, radius: float, z0: float):
    radius = min(max(radius, 0.0), width / 2, height / 2)
    segments = 8
    centers = (
        (width / 2 - radius, height / 2 - radius, 0.0),
        (-width / 2 + radius, height / 2 - radius, 90.0),
        (-width / 2 + radius, -height / 2 + radius, 180.0),
        (width / 2 - radius, -height / 2 + radius, 270.0),
    )
    outline = []
    for cx, cy, start_degrees in centers:
        for index in range(segments + 1):
            angle = math.radians(start_degrees + index * 90.0 / segments)
            outline.append((cx + radius * math.cos(angle), cy + radius * math.sin(angle)))

    count = len(outline)
    vertices = [(x, y, z0) for x, y in outline] + [(x, y, z0 + depth) for x, y in outline]
    faces = [tuple(reversed(range(count))), tuple(range(count, count * 2))]
    faces.extend((i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count))

    mesh = bpy.data.meshes.new(f"{name}_MESH")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def make_tray(p: dict):
    width = float(p["width"])
    height = float(p["height"])
    depth = float(p["depth"])
    wall = float(p["wall"])
    floor = float(p["floor"])
    radius = float(p["corner_radius"])

    if min(width, height, depth, wall, floor) <= 0:
        raise ValueError("all dimensions must be positive")
    if width <= wall * 2 or height <= wall * 2 or depth <= floor:
        raise ValueError("wall/floor dimensions leave no interior volume")

    outer = add_rounded_prism("BODY", width, height, depth, radius, 0.0)

    inner_height = depth - floor + radius + 1.0
    inner = add_rounded_prism(
        "CUT_INTERIOR",
        width - wall * 2,
        height - wall * 2,
        inner_height,
        max(0.2, radius - wall),
        floor,
    )

    boolean = outer.modifiers.new("HOLLOW", "BOOLEAN")
    boolean.operation = "DIFFERENCE"
    boolean.solver = "EXACT"
    boolean.object = inner
    bpy.context.view_layer.objects.active = outer
    bpy.ops.object.modifier_apply(modifier=boolean.name)
    bpy.data.objects.remove(inner, do_unlink=True)
    return outer


def configure_scene(body, p: dict) -> None:
    material = bpy.data.materials.new("CTRL_PANEL_IVORY")
    material.diffuse_color = (0.72, 0.68, 0.56, 1.0)
    body.data.materials.append(material)

    width = float(p["width"])
    height = float(p["height"])
    depth = float(p["depth"])
    extent = max(width, height, depth)

    bpy.ops.object.camera_add(location=(extent * 1.25, -extent * 1.35, extent * 1.0))
    camera = bpy.context.object
    bpy.context.scene.camera = camera

    direction = body.location - camera.location
    camera.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    camera.data.lens = 55

    scene = bpy.context.scene
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.display.shading.light = "STUDIO"
    scene.display.shading.color_type = "MATERIAL"
    scene.display.shading.show_shadows = True
    scene.display.shading.show_cavity = True
    scene.display.shading.cavity_type = "WORLD"
    scene.display.shading.curvature_ridge_factor = 1.5
    scene.display.shading.curvature_valley_factor = 1.2
    scene.display.shading.background_type = "VIEWPORT"
    scene.display.shading.background_color = (0.035, 0.035, 0.035)
    scene.render.resolution_x = 900
    scene.render.resolution_y = 700
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"


def main() -> None:
    params_path, repo_root = parse_args()
    params = json.loads(params_path.read_text(encoding="utf-8"))
    if params.get("units") != "mm":
        raise ValueError("only millimeter parameter files are supported")

    generated = repo_root / "cad" / "generated"
    renders = repo_root / "cad" / "renders"
    generated.mkdir(parents=True, exist_ok=True)
    renders.mkdir(parents=True, exist_ok=True)

    reset_scene()
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.length_unit = "MILLIMETERS"
    scene.unit_settings.scale_length = 0.001

    body = make_tray(params)
    configure_scene(body, params)

    body.select_set(True)
    bpy.context.view_layer.objects.active = body
    for obj in bpy.context.selected_objects:
        if obj != body:
            obj.select_set(False)

    stl_path = generated / "smoke-test-body.stl"
    bpy.ops.wm.stl_export(
        filepath=str(stl_path),
        export_selected_objects=True,
        global_scale=1.0,
        apply_modifiers=True,
    )

    render_path = renders / "smoke-test.png"
    scene.render.filepath = str(render_path)
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(generated / "smoke-test.blend"))

    dimensions = tuple(round(v, 4) for v in body.dimensions)
    print(f"CAD_SMOKE_TEST_OK dimensions={dimensions} stl={stl_path} render={render_path}")


if __name__ == "__main__":
    main()
