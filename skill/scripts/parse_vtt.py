#!/usr/bin/env python3
"""Flatten a YouTube VTT file into [{start_seconds, text}, ...] for LLM consumption.

Adapted from https://github.com/tga-cheetung/yt-digest (MIT).
Copyright (c) 2026 The GTM Architects

Strips WEBVTT headers, cue numbers, styling tags, and de-duplicates the rolling-caption
artifacts auto-captions produce. Outputs JSON to stdout.
"""

import json
import re
import sys
from pathlib import Path

TIMESTAMP_RE = re.compile(
    r"(\d{2}):(\d{2}):(\d{2})\.(\d{3})\s+-->\s+(\d{2}):(\d{2}):(\d{2})\.(\d{3})"
)
TAG_RE = re.compile(r"<[^>]+>")


def to_seconds(h: str, m: str, s: str, ms: str) -> int:
    return int(h) * 3600 + int(m) * 60 + int(s) + (1 if int(ms) >= 500 else 0)


def parse(path: Path) -> list[dict]:
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    cues: list[dict] = []
    i = 0
    while i < len(lines):
        match = TIMESTAMP_RE.search(lines[i])
        if not match:
            i += 1
            continue
        start = to_seconds(*match.group(1, 2, 3, 4))
        end = to_seconds(*match.group(5, 6, 7, 8))
        i += 1
        text_lines: list[str] = []
        while i < len(lines) and lines[i].strip() and not TIMESTAMP_RE.search(lines[i]):
            text_lines.append(TAG_RE.sub("", lines[i]).strip())
            i += 1
        text = " ".join(part for part in text_lines if part)
        if text and (not cues or cues[-1]["text"] != text):
            cues.append({"start_seconds": start, "end_seconds": end, "text": text})
    merged = _dedupe_rolling(cues)
    return _split_for_timestamps(merged)


_SENTENCE_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z&])")


def _split_for_timestamps(cues: list[dict]) -> list[dict]:
    """Split merged-rolling cues into sentence-sized chunks with interpolated timestamps."""
    out: list[dict] = []
    for cue in cues:
        sentences = [sentence.strip() for sentence in _SENTENCE_RE.split(cue["text"]) if sentence.strip()]
        if not sentences:
            continue
        start = cue["start_seconds"]
        end = cue.get("end_seconds", start)
        span = max(end - start, len(sentences))
        total_words = sum(len(sentence.split()) for sentence in sentences) or 1
        running_words = 0
        for sentence in sentences:
            timestamp = start + int(span * running_words / total_words)
            out.append({"start_seconds": timestamp, "text": sentence})
            running_words += len(sentence.split())
    return out


def _dedupe_rolling(cues: list[dict]) -> list[dict]:
    """YouTube auto-captions roll: each cue extends the previous one."""
    out: list[dict] = []
    if not cues:
        return out

    cur_start = cues[0]["start_seconds"]
    cur_end = cues[0].get("end_seconds", cur_start)
    cur_text = cues[0]["text"]

    for nxt in cues[1:]:
        merged = _merge_rolling(cur_text, nxt["text"])
        if merged is not None:
            cur_text = merged
            cur_end = nxt.get("end_seconds", nxt["start_seconds"])
        else:
            out.append({"start_seconds": cur_start, "end_seconds": cur_end, "text": cur_text})
            cur_start = nxt["start_seconds"]
            cur_end = nxt.get("end_seconds", cur_start)
            cur_text = nxt["text"]
    out.append({"start_seconds": cur_start, "end_seconds": cur_end, "text": cur_text})
    return _final_pass(out)


def _merge_rolling(prev: str, nxt: str) -> str | None:
    """Return merged text if nxt is a rolling extension of prev, else None."""
    if nxt == prev:
        return prev
    if nxt.startswith(prev):
        return nxt
    if prev.startswith(nxt):
        return prev
    max_overlap = min(len(prev), len(nxt))
    for size in range(max_overlap, 11, -1):
        if prev.endswith(nxt[:size]):
            return prev + nxt[size:]
    return None


def _final_pass(cues: list[dict]) -> list[dict]:
    """Drop trivially-short cues and exact duplicates that survived merging."""
    seen: set[str] = set()
    out: list[dict] = []
    for cue in cues:
        text = cue["text"].strip()
        if len(text) < 3:
            continue
        key = text.lower()
        if key in seen:
            continue
        seen.add(key)
        out.append({
            "start_seconds": cue["start_seconds"],
            "end_seconds": cue.get("end_seconds", cue["start_seconds"]),
            "text": text,
        })
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.stderr.write("usage: parse_vtt.py <path-to.vtt>\n")
        sys.exit(2)
    print(json.dumps(parse(Path(sys.argv[1])), ensure_ascii=False))
