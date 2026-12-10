#!/usr/bin/env python3
"""Read an Obsidian Web Clipper YouTube markdown.

Prints one JSON object: url, id, title, channel, published, chapters, visual_cues.
The clipper file stays the transcript. This script only indexes it.
"""

import json
import re
import sys
from pathlib import Path

FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.S)
URL_RE = re.compile(
    r"https?://(?:www\.)?(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/shorts/)([\w-]{11})"
)
CUE_RE = re.compile(r"^\*\*(\d{1,2}:\d{2}(?::\d{2})?)\*\*\s*[·•|\-]\s*(.+?)\s*$")
CHAPTER_RE = re.compile(r"^(\d{1,2}:\d{2}(?::\d{2})?)\s+(.{3,90})$")
HEADING_RE = re.compile(r"^###\s+(.+?)\s*$")
VISUAL_RE = re.compile(
    r"("
    r"you can see|as you can see|on the (left|right)|this slide|this chart|"
    r"this diagram|on screen|let me show|going to show|going to see|show you|"
    r"looking at this|what you see|here is what|here's what|the numbers|"
    r"on this (page|screen|slide)|four shelves|architecture diagram|"
    r"vous voyez|à l'écran|a l'écran|ce slide|ce schéma|ce schema|"
    r"à gauche|a gauche|à droite|a droite|cette diapo"
    r")",
    re.I,
)


def to_seconds(token: str) -> int:
    parts = [int(part) for part in token.split(":")]
    if len(parts) == 2:
        return parts[0] * 60 + parts[1]
    if len(parts) == 3:
        return parts[0] * 3600 + parts[1] * 60 + parts[2]
    raise ValueError(token)


def yaml_scalar(block: str, key: str) -> str:
    match = re.search(rf"^{re.escape(key)}:\s*(.+)$", block, re.M)
    if not match:
        return ""
    raw = match.group(1).strip()
    if raw.startswith(("[", "|", ">")):
        return ""
    return raw.strip().strip('"').strip("'")


def parse(text: str) -> dict:
    frontmatter = ""
    body = text
    wrapped = FRONTMATTER_RE.match(text)
    if wrapped:
        frontmatter = wrapped.group(1)
        body = text[wrapped.end() :]

    source = yaml_scalar(frontmatter, "source")
    found = URL_RE.search(source) or URL_RE.search(text)
    video_id = found.group(1) if found else ""
    url = f"https://www.youtube.com/watch?v={video_id}" if video_id else ""

    channel = ""
    if re.search(r"^author:", frontmatter, re.M):
        linked = re.search(r"\[\[(.+?)\]\]", frontmatter)
        channel = linked.group(1) if linked else yaml_scalar(frontmatter, "author")

    pre, marker, transcript = body.partition("## Transcript")
    chapters: list[dict] = []
    seen: set[int] = set()
    for line in pre.splitlines():
        match = CHAPTER_RE.match(line.strip())
        if not match:
            continue
        label = match.group(2).strip()
        if "http" in label:
            continue
        seconds = to_seconds(match.group(1))
        if seconds in seen:
            continue
        seen.add(seconds)
        chapters.append({"start_seconds": seconds, "title": label})

    transcript_body = transcript if marker else body
    cues: list[dict] = []
    pending_heading = None
    for line in transcript_body.splitlines():
        stripped = line.strip()
        heading = HEADING_RE.match(stripped)
        if heading:
            pending_heading = heading.group(1).strip()
            continue
        cue = CUE_RE.match(stripped)
        if not cue:
            continue
        seconds = to_seconds(cue.group(1))
        cues.append({"start_seconds": seconds, "text": cue.group(2).strip()})
        if pending_heading and not chapters:
            chapters.append({"start_seconds": seconds, "title": pending_heading})
            pending_heading = None

    visual: list[dict] = []
    last_kept = -999
    for cue in cues:
        if not VISUAL_RE.search(cue["text"]):
            continue
        if cue["start_seconds"] - last_kept < 8:
            continue
        last_kept = cue["start_seconds"]
        visual.append({
            "start_seconds": cue["start_seconds"],
            "text": cue["text"],
            "kind": "cue",
        })
    for chapter in chapters:
        visual.append({
            "start_seconds": chapter["start_seconds"] + 4,
            "text": chapter["title"],
            "kind": "chapter",
        })
    visual.sort(key=lambda item: (item["start_seconds"], item["kind"] != "cue"))

    return {
        "url": url,
        "id": video_id,
        "title": yaml_scalar(frontmatter, "title"),
        "channel": channel,
        "published": yaml_scalar(frontmatter, "published"),
        "chapters": chapters,
        "visual_cues": visual,
        "cue_count": len(cues),
        "duration_hint_seconds": cues[-1]["start_seconds"] if cues else 0,
    }


def main() -> None:
    if len(sys.argv) != 2:
        sys.stderr.write("usage: parse_clipper.py <clipper.md>\n")
        sys.exit(2)
    payload = parse(Path(sys.argv[1]).read_text(encoding="utf-8"))
    json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
