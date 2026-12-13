#!/usr/bin/env python3
"""Measure a controlled brush sheet. Pixel differences do not prove stylus provenance."""
import argparse
import json
from pathlib import Path
from statistics import mean

from PIL import Image


def optical_density(gray, box):
    x0, y0, x1, y1 = box
    if not (0 <= x0 < x1 <= gray.width and 0 <= y0 < y1 <= gray.height):
        raise ValueError(f"ROI outside image: {box}")
    return mean(255 - v for v in gray.crop(box).getdata())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("png", type=Path)
    parser.add_argument("--ratio", type=float, default=1.35,
                        help="minimum optical-density ratio for this test (default: 1.35)")
    for name in ("low", "high", "ramp-start", "ramp-end"):
        parser.add_argument("--" + name, type=int, nargs=4,
                            metavar=("X0", "Y0", "X1", "Y1"), required=True)
    args = parser.parse_args()
    if not (1 < args.ratio < float("inf")):
        parser.error("--ratio must be finite and greater than 1")
    with Image.open(args.png) as source:
        if source.format != "PNG":
            parser.error("Use a lossless PNG, not a rescaled preview")
        rgba = source.convert("RGBA")
    gray = Image.alpha_composite(Image.new("RGBA", rgba.size, "white"), rgba).convert("L")
    boxes = dict(low=args.low, high=args.high,
                 ramp_start=args.ramp_start, ramp_end=args.ramp_end)
    for a, b in ((args.low, args.high), (args.ramp_start, args.ramp_end)):
        if (a[2]-a[0], a[3]-a[1]) != (b[2]-b[0], b[3]-b[1]):
            parser.error("Every pair must use equally sized ROIs")
    try:
        score = {k: optical_density(gray, box) for k, box in boxes.items()}
    except ValueError as exc:
        parser.error(str(exc))
    low, high, start, end = (score[k] for k in boxes)
    ratios = {"high_over_low": high / low if low > 0 else None,
              "end_over_start": end / start if start > 0 else None}
    passed = all(v is not None and v >= args.ratio for v in ratios.values())
    print(json.dumps({"passed": passed, "roi": boxes, "mean_darkness": score,
                      "ratios": ratios, "minimum_ratio": args.ratio,
                      "provenance": "not established by pixel measurements"}, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
