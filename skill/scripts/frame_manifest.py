#!/usr/bin/env python3
"""Score extracted frames so near-duplicate slides and blank frames are obvious.

Prints JSON: file, mean_luma, near_black, duplicate_of.
"""

import json
import subprocess
import sys
from pathlib import Path


def average_hash(path: Path) -> tuple[int, float] | None:
    raw = subprocess.check_output(
        [
            "ffmpeg", "-hide_banner", "-loglevel", "error",
            "-i", str(path),
            "-vf", "scale=8:8,format=gray",
            "-f", "rawvideo", "-frames:v", "1", "pipe:1",
        ]
    )
    pixels = list(raw[:64])
    if len(pixels) < 64:
        return None
    average = sum(pixels) / 64
    bits = 0
    for index, pixel in enumerate(pixels):
        if pixel >= average:
            bits |= 1 << index
    return bits, average


def main() -> None:
    if len(sys.argv) != 2:
        sys.stderr.write("usage: frame_manifest.py <frames-dir>\n")
        sys.exit(2)
    folder = Path(sys.argv[1])
    frames = sorted(folder.glob("frame-*.jpg")) + sorted(folder.glob("frame-*.png"))
    scored: list[dict] = []
    for path in frames:
        hashed = average_hash(path)
        if hashed is None:
            continue
        bits, average = hashed
        scored.append({"file": path.name, "mean_luma": round(average, 1), "bits": bits})

    groups: list[list[dict]] = []
    for row in scored:
        placed = False
        for group in groups:
            if (row["bits"] ^ group[0]["bits"]).bit_count() <= 4:
                group.append(row)
                placed = True
                break
        if not placed:
            groups.append([row])

    manifest = []
    for group in groups:
        keeper = group[0]["file"]
        for row in group:
            manifest.append({
                "file": row["file"],
                "mean_luma": row["mean_luma"],
                "near_black": row["mean_luma"] < 18,
                "duplicate_of": None if row["file"] == keeper else keeper,
            })
    json.dump(manifest, sys.stdout, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
