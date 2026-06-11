#!/usr/bin/env python3
"""Crop a product collage into per-product images."""

import argparse
import json
from pathlib import Path

from PIL import Image


def parse_args():
    parser = argparse.ArgumentParser(description="Crop product panels from a collage image.")
    parser.add_argument("--image", required=True, help="Source collage image.")
    parser.add_argument("--output-dir", required=True, help="Directory for product crops.")
    parser.add_argument("--rows", type=int, default=2, help="Grid rows when --boxes is not supplied.")
    parser.add_argument("--cols", type=int, default=5, help="Grid columns when --boxes is not supplied.")
    parser.add_argument("--top", type=int, default=0, help="Grid top crop boundary.")
    parser.add_argument("--left", type=int, default=0, help="Grid left crop boundary.")
    parser.add_argument("--right", type=int, default=0, help="Grid right boundary; defaults to image width.")
    parser.add_argument("--bottom", type=int, default=0, help="Grid bottom boundary; defaults to image height.")
    parser.add_argument("--boxes", help="JSON file containing [[left, top, right, bottom], ...].")
    parser.add_argument("--prefix", default="product", help="Output filename prefix.")
    return parser.parse_args()


def grid_boxes(width, height, rows, cols, left, top, right, bottom):
    right = right or width
    bottom = bottom or height
    cell_w = (right - left) / cols
    cell_h = (bottom - top) / rows
    boxes = []
    for r in range(rows):
        for c in range(cols):
            x1 = round(left + c * cell_w)
            y1 = round(top + r * cell_h)
            x2 = round(left + (c + 1) * cell_w)
            y2 = round(top + (r + 1) * cell_h)
            boxes.append((x1, y1, x2, y2))
    return boxes


def main():
    args = parse_args()
    image_path = Path(args.image)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    image = Image.open(image_path)
    if args.boxes:
        boxes = json.loads(Path(args.boxes).read_text(encoding="utf-8"))
    else:
        boxes = grid_boxes(
            image.width,
            image.height,
            args.rows,
            args.cols,
            args.left,
            args.top,
            args.right,
            args.bottom,
        )

    manifest = []
    for index, box in enumerate(boxes, 1):
        crop = image.crop(tuple(box))
        out = output_dir / f"{args.prefix}_{index:02d}.jpg"
        crop.save(out, quality=95)
        manifest.append({"index": index, "image": str(out), "box": list(box)})

    manifest_path = output_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(manifest_path)


if __name__ == "__main__":
    main()
