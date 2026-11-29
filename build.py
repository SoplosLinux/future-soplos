#!/usr/bin/env python3
"""Builds the Future Soplos cursor theme from src/ into the folder given
(build/Future-cursors by default). The folder
keeps the name Future-cursors, which the settings of Soplos Linux use; the
theme shows as Future Soplos.

The theme carries the two formats:
  cursors_scalable/  SVG with a metadata.json per cursor, which GNOME Shell 51
                     and Plasma read (see src/st/st-cursor.c of GNOME Shell).
  cursors/           the XCursor files every other program reads.

Needs rsvg-convert and xcursorgen.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SVG = os.path.join(HERE, "src", "svg")
CONFIG = os.path.join(HERE, "src", "config")

# The sizes of the XCursor files: nominal size -> pixels of the image, taken
# from the folder each line of src/config names.
PIXELS = {"x1": 32, "x1_25": 40, "x1_5": 48, "x2": 64}

INDEX = """[Icon Theme]
Name=Future Soplos
Comment=Future cursors in the Soplos colors
"""

# The names GNOME Shell asks for (clutter_cursor_type_to_name of mutter 51)
# that are not the name of a drawing: name -> drawing.
GNOME = {
    "move": "dnd-move",
    "grab": "openhand",
    "grabbing": "dnd-move",
    "dnd-ask": "dnd-move",
    "all-resize": "fleur",
    "e-resize": "size_hor",
    "w-resize": "size_hor",
    "ew-resize": "size_hor",
    "n-resize": "size_ver",
    "s-resize": "size_ver",
    "ns-resize": "size_ver",
    "ne-resize": "top_right_corner",
    "nw-resize": "top_left_corner",
    "se-resize": "bottom_right_corner",
    "sw-resize": "bottom_left_corner",
    "nesw-resize": "size_bdiag",
    "nwse-resize": "size_fdiag",
}


def read_config(path):
    """The lines of a .cursor file: (nominal, hot_x, hot_y, folder, name, delay)."""
    frames = []
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            parts = line.split()
            if not parts:
                continue
            folder, image = parts[3].split("/")
            delay = int(parts[4]) if len(parts) > 4 else 0
            frames.append((int(parts[0]), int(parts[1]), int(parts[2]), folder, image[:-4], delay))
    return frames


def aliases(cursors):
    """Every other name -> drawing, from src/aliases.list and GNOME."""
    table = dict(GNOME)
    with open(os.path.join(HERE, "src", "aliases.list"), encoding="utf-8") as handle:
        for line in handle:
            parts = line.split()
            if len(parts) == 2:
                table.setdefault(parts[0], parts[1])
    resolved = {}
    for name in table:
        target, seen = name, set()
        while target not in cursors:
            if target in seen or target not in table:
                raise SystemExit(f"alias {name}: no drawing behind {target}")
            seen.add(target)
            target = table[target]
        if name not in cursors:
            resolved[name] = target
    return resolved


def main():
    out = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "build", "Future-cursors"))
    if os.path.exists(out):
        shutil.rmtree(out)
    xcursor = os.path.join(out, "cursors")
    scalable = os.path.join(out, "cursors_scalable")
    os.makedirs(xcursor)
    os.makedirs(scalable)

    cursors = {f[:-7]: read_config(os.path.join(CONFIG, f)) for f in sorted(os.listdir(CONFIG)) if f.endswith(".cursor")}

    with tempfile.TemporaryDirectory() as work:
        rendered = set()
        for name, frames in cursors.items():
            lines = []
            for nominal, hot_x, hot_y, folder, image, delay in frames:
                png = os.path.join(work, folder, image + ".png")
                if png not in rendered:
                    os.makedirs(os.path.dirname(png), exist_ok=True)
                    size = str(PIXELS[folder])
                    subprocess.run(["rsvg-convert", "-w", size, "-h", size, "-o", png,
                                    os.path.join(SVG, image + ".svg")], check=True)
                    rendered.add(png)
                line = f"{nominal} {hot_x} {hot_y} {folder}/{image}.png"
                lines.append(f"{line} {delay}" if delay else line)
            config = os.path.join(work, name + ".cursor")
            with open(config, "w", encoding="utf-8") as handle:
                handle.write("\n".join(lines) + "\n")
            subprocess.run(["xcursorgen", "-p", work, config, os.path.join(xcursor, name)], check=True)

            # The scalable cursor: the frames of the base size. The hot spot of
            # that size is given in the units of the 32 px drawing.
            folder_out = os.path.join(scalable, name)
            os.makedirs(folder_out)
            metadata = []
            for nominal, hot_x, hot_y, folder, image, delay in frames:
                if folder != "x1":
                    continue
                shutil.copyfile(os.path.join(SVG, image + ".svg"), os.path.join(folder_out, image + ".svg"))
                entry = {"filename": image + ".svg", "hotspot_x": hot_x, "hotspot_y": hot_y, "nominal_size": nominal}
                if delay:
                    entry["delay"] = delay
                metadata.append(entry)
            if not metadata:
                raise SystemExit(f"{name}: no base size in its config")
            with open(os.path.join(folder_out, "metadata.json"), "w", encoding="utf-8") as handle:
                json.dump(metadata, handle, indent=2)
                handle.write("\n")

    for name, target in sorted(aliases(cursors).items()):
        os.symlink(target, os.path.join(xcursor, name))
        os.symlink(target, os.path.join(scalable, name))

    with open(os.path.join(out, "index.theme"), "w", encoding="utf-8") as handle:
        handle.write(INDEX)
    print(f"{out}: {len(cursors)} cursors, {len(os.listdir(xcursor)) - len(cursors)} aliases")


if __name__ == "__main__":
    main()
