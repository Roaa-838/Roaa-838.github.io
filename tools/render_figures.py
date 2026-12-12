"""Regenerate high-resolution crops from their recorded PDF-space rectangles."""
from pathlib import Path
import json

from PIL import Image
import pymupdf


ROOT = Path(__file__).resolve().parents[1]


def render():
    manifest = ROOT / "assets/research-figures/curated/manifest.json"
    for figure in json.loads(manifest.read_text(encoding="utf8")):
        settings = figure.get("render")
        if not settings:
            continue
        with pymupdf.open(ROOT / "assets" / figure["source_pdf"]) as original:
            page = original[figure["page"] - 1]
            scale = settings["scale"]
            pix = page.get_pixmap(matrix=pymupdf.Matrix(scale, scale),
                                  clip=pymupdf.Rect(settings["clip_points"]), alpha=False)
            image = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            if image.size != (settings["width"], settings["height"]):
                raise ValueError(f"Unexpected figure size: {figure['path']}")
            image.save(ROOT / figure["path"], "WEBP", lossless=True, method=6)


if __name__ == "__main__":
    render()
