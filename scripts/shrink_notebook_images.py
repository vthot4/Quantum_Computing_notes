#!/usr/bin/env python3
"""Shrink the PNG outputs embedded in notebooks.

Matplotlib and Qiskit figures are saved as truecolor PNGs; reducing them to a
256-colour palette is visually indistinguishable and roughly halves the size,
which keeps the repository and the published site small. A PNG is only
replaced when the result is smaller. Running it twice changes nothing.

Usage: python scripts/shrink_notebook_images.py [notebook.ipynb ...]
"""
import base64
import io
import sys
from pathlib import Path

import nbformat
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent


def shrink_png(b64):
    raw = base64.b64decode(b64)
    image = Image.open(io.BytesIO(raw))
    if image.mode == "P":  # already palette based
        return b64
    if image.mode == "RGBA" and image.getchannel("A").getextrema() == (255, 255):
        image = image.convert("RGB")
    method = Image.Quantize.FASTOCTREE if image.mode == "RGBA" else Image.Quantize.MEDIANCUT
    out = io.BytesIO()
    image.quantize(256, method=method).save(out, "PNG", optimize=True)
    if len(out.getvalue()) >= len(raw):
        return b64
    return base64.b64encode(out.getvalue()).decode("ascii")


def shrink_notebook(path):
    nb = nbformat.read(path, as_version=4)
    before = path.stat().st_size
    for cell in nb.cells:
        for output in cell.get("outputs", []):
            data = output.get("data", {})
            if "image/png" in data:
                data["image/png"] = shrink_png(data["image/png"])
    nbformat.write(nb, path)
    return before, path.stat().st_size


def main():
    paths = [Path(p) for p in sys.argv[1:]] or sorted((ROOT / "notebooks").glob("*.ipynb"))
    for path in paths:
        before, after = shrink_notebook(path)
        print(f"{path.name:28} {before // 1024:5} KB -> {after // 1024:5} KB")


if __name__ == "__main__":
    main()
