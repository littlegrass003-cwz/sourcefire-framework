"""Batch-render named cameras from a prepared Blender scene."""
import argparse
import json
from pathlib import Path
import re
import sys

import bpy


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--camera", required=True, action="append")
    parser.add_argument("--scale", type=int, choices=range(1, 101), metavar="1–100")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])

    scene = bpy.context.scene
    out = args.out.expanduser().resolve()
    manifest = out / "manifest.json"
    views = {}
    if manifest.exists():
        parser.error(f"Output already contains {manifest.name}")
    for name in args.camera:
        camera = scene.objects.get(name)
        if camera is None or camera.type != "CAMERA":
            parser.error(f"Camera missing from the active scene: {name}")
        basename = re.sub(r"[^\w.-]+", "-", name).strip(".-")
        if not basename:
            parser.error(f"Camera name has no usable filename: {name!r}")
        output = out / f"{basename}.png"
        key = output.name.casefold()
        if key in views or output.exists():
            parser.error(f"Output filename collision: {output}")
        views[key] = (camera, output)

    out.mkdir(parents=True, exist_ok=True)
    scene.render.image_settings.file_format = "PNG"
    if args.scale is not None:
        scene.render.resolution_percentage = args.scale
    entries = []
    for camera, output in views.values():
        scene.camera = camera
        scene.render.filepath = str(output)
        result = bpy.ops.render.render(write_still=True)
        if "FINISHED" not in result or not output.is_file() or not output.stat().st_size:
            raise RuntimeError(f"Render failed: {camera.name}")
        entries.append({"camera": camera.name, "file": output.name})
    manifest.write_text(json.dumps(entries, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
