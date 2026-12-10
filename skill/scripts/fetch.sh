#!/usr/bin/env bash
# Pull YouTube metadata and a video-only file for frame grabs.
# Adapted from https://github.com/tga-cheetung/yt-digest (MIT).
# Copyright (c) 2026 The GTM Architects
#
# Usage: fetch.sh <youtube-url> <work-dir> [--no-video] [--no-subs]
# Prints one JSON object on stdout. Progress stays on stderr.

set -euo pipefail

URL="${1:?youtube url required}"
WORK_DIR="${2:?work dir required}"
shift 2

NO_VIDEO=0
NO_SUBS=0
for arg in "$@"; do
  case "$arg" in
    --no-video) NO_VIDEO=1 ;;
    --no-subs) NO_SUBS=1 ;;
    *) echo "unknown flag: $arg" >&2; exit 2 ;;
  esac
done

mkdir -p "$WORK_DIR"

# Homebrew yt-dlp falls behind YouTube's player every few weeks and then
# returns only storyboards. Point YTDLP_BIN at a current release when that happens.
YTDLP_BIN="${YTDLP_BIN:-yt-dlp}"
YTDLP=(env -u http_proxy -u https_proxy -u HTTP_PROXY -u HTTPS_PROXY -u ALL_PROXY -u all_proxy
  "$YTDLP_BIN" --no-warnings --js-runtimes deno)
COOKIE_FILE="${YTDLP_COOKIES:-$HOME/Documents/Videos/DJSet/private/cookies.txt}"
if [[ -f "$COOKIE_FILE" ]]; then
  YTDLP+=(--cookies "$COOKIE_FILE")
fi

"${YTDLP[@]}" --skip-download -j "$URL" > "$WORK_DIR/meta.json"

if [[ "$NO_SUBS" -eq 0 ]]; then
  "${YTDLP[@]}" --write-subs --write-auto-subs \
    --sub-langs "fr,fr-orig,fr-FR,en,en-orig,en-US,en-GB" \
    --skip-download --sub-format vtt \
    --output "$WORK_DIR/%(id)s" "$URL" >&2 || true
fi

VIDEO_PATH=""
if [[ "$NO_VIDEO" -eq 0 ]]; then
  "${YTDLP[@]}" \
    -f "bv*[height<=720][fps<=30][vcodec^=avc1][ext=mp4]/bv*[height<=720][vcodec^=avc1][ext=mp4]/bv*[height<=720][ext=mp4]/best[height<=720]" \
    --output "$WORK_DIR/video.%(ext)s" "$URL" >&2
  VIDEO_PATH="$(find "$WORK_DIR" -maxdepth 1 -type f -name 'video.*' | head -1 || true)"
fi

python3 - "$WORK_DIR" "$VIDEO_PATH" "$URL" <<'PY'
import json
import sys
from pathlib import Path

work, video, url = sys.argv[1:]
meta = json.loads(Path(work, "meta.json").read_text(encoding="utf-8"))
video_id = meta.get("id") or ""
title = meta.get("title") or video_id
slug_chars = []
for char in title.lower():
    slug_chars.append(char if char.isalnum() else "-")
slug = "".join(slug_chars)
while "--" in slug:
    slug = slug.replace("--", "-")
slug = slug.strip("-")[:60] or video_id

prefer = [
    f"{video_id}.fr.vtt",
    f"{video_id}.fr-FR.vtt",
    f"{video_id}.fr-orig.vtt",
    f"{video_id}.en.vtt",
    f"{video_id}.en-US.vtt",
    f"{video_id}.en-GB.vtt",
    f"{video_id}.en-orig.vtt",
]
names = {path.name: path for path in Path(work).glob("*.vtt")}
transcript = ""
for name in prefer:
    if name in names:
        transcript = str(names[name])
        break
if not transcript and names:
    transcript = str(next(iter(names.values())))

upload = str(meta.get("upload_date") or "")
upload_iso = f"{upload[:4]}-{upload[4:6]}-{upload[6:]}" if len(upload) == 8 and upload.isdigit() else upload
print(json.dumps({
    "id": video_id,
    "title": title,
    "channel": meta.get("channel") or meta.get("uploader") or "",
    "duration_seconds": int(meta.get("duration") or 0),
    "upload_date": upload_iso,
    "slug": slug,
    "transcript_path": transcript,
    "video_path": video,
    "url": meta.get("webpage_url") or url,
}, ensure_ascii=False))
PY
