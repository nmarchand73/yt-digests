#!/usr/bin/env bash
# Pull one JPEG at each requested timestamp.
# Adapted from https://github.com/tga-cheetung/yt-digest (MIT).
# Copyright (c) 2026 The GTM Architects
#
# Usage: extract_frames.sh <video-path> <out-dir> <ts> [<ts> ...]
# Timestamps: seconds (96, 96.5) or clock (1:36, 1:02:03).
# Writes frame-MM-SS.jpg. Seek is accurate within the GOP, not stuck on the previous keyframe.

set -euo pipefail

VIDEO="${1:?video path required}"
OUT_DIR="${2:?out dir required}"
shift 2

if [[ "$#" -lt 1 ]]; then
  echo "at least one timestamp required" >&2
  exit 2
fi

mkdir -p "$OUT_DIR"

python3 - "$VIDEO" "$OUT_DIR" "$@" <<'PY'
import subprocess
import sys
from pathlib import Path

video, out_dir, *tokens = sys.argv[1:]
out = Path(out_dir)


def to_seconds(token: str) -> float:
    token = token.strip()
    if ":" not in token:
        return float(token)
    parts = [float(part) for part in token.split(":")]
    if len(parts) == 2:
        return parts[0] * 60 + parts[1]
    if len(parts) == 3:
        return parts[0] * 3600 + parts[1] * 60 + parts[2]
    raise SystemExit(f"bad timestamp: {token}")


for token in tokens:
    timestamp = max(0.0, to_seconds(token))
    whole = int(timestamp)
    name = f"frame-{whole // 60:02d}-{whole % 60:02d}.jpg"
    dest = out / name
    pre = max(0.0, timestamp - 3.0)
    fine = timestamp - pre
    subprocess.run(
        [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-ss", f"{pre:.3f}",
            "-i", video,
            "-ss", f"{fine:.3f}",
            "-frames:v", "1",
            "-q:v", "2",
            str(dest),
        ],
        check=True,
    )
    print(name)
PY
