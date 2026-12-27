"""Render numeric samples as a compact terminal histogram."""

from __future__ import annotations

import argparse
import json
import math
import re
import sys


def parse_values(text: str) -> list[float]:
    tokens = [token for token in re.split(r"[\s,]+", text.strip()) if token]
    if not tokens:
        raise ValueError("provide at least one numeric value")
    try:
        values = [float(token) for token in tokens]
    except ValueError as exc:
        raise ValueError("input contains a non-numeric value") from exc
    if not all(math.isfinite(value) for value in values):
        raise ValueError("all values must be finite")
    return values


def histogram(values: list[float], bins: int = 5, width: int = 30) -> list[dict]:
    if not values:
        raise ValueError("provide at least one numeric value")
    if bins < 1 or bins > 100:
        raise ValueError("bins must be between 1 and 100")
    if width < 1 or width > 200:
        raise ValueError("width must be between 1 and 200")
    minimum, maximum = min(values), max(values)
    counts = [0] * bins
    if minimum == maximum:
        counts[0] = len(values)
        edges = [(minimum, maximum)] * bins
    else:
        scale = 0.5 if not math.isfinite(maximum - minimum) else 1.0
        scaled_minimum = minimum * scale
        scaled_maximum = maximum * scale
        span = scaled_maximum - scaled_minimum
        for value in values:
            index = min(int((value * scale - scaled_minimum) / span * bins), bins - 1)
            counts[index] += 1
        step = span / bins
        edges = [
            (minimum if i == 0 else (scaled_minimum + i * step) / scale,
             maximum if i == bins - 1 else (scaled_minimum + (i + 1) * step) / scale)
            for i in range(bins)
        ]
    scale = max(counts) or 1
    return [
        {"low": round(low, 6), "high": round(high, 6), "count": count,
         "bar": "#" * (round(count / scale * width) if count else 0)}
        for (low, high), count in zip(edges, counts)
    ]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Plot a small numeric histogram using plain text bars.")
    parser.add_argument("values", help="comma/space-separated numbers, or - to read standard input")
    parser.add_argument("--bins", type=int, default=5, help="number of equal-width bins (1-100)")
    parser.add_argument("--width", type=int, default=30, help="maximum bar width (1-200)")
    args = parser.parse_args(argv)
    try:
        raw = sys.stdin.read() if args.values == "-" else args.values
        values = parse_values(raw)
        rows = histogram(values, args.bins, args.width)
    except ValueError as exc:
        print(json.dumps({"ok": False, "error": str(exc)}))
        return 2
    for row in rows:
        print(f"{row['low']:>10g} - {row['high']:<10g} | {row['bar']} ({row['count']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
