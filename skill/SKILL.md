---
name: yt-digest
description: >-
  Turn a YouTube URL or an Obsidian Web Clipper transcript into a bilingual
  French-then-English research digest and a matching HTML page, with the key
  slides beside the points. Use when the user pastes a YouTube link, points at
  a clipper markdown of a talk, or asks for a summary with screenshots,
  captures, key scenes, or slide pictures. Writes a sibling .digest.md and
  .html (or Clippings/YouTube for a bare URL) from the Levi Strauss reference
  files, and deletes the downloaded video after the frames are taken. Then
  publishes the page, the slides, and the transcript to the yt-digests GitHub
  Pages catalog. Adapted from tga-cheetung/yt-digest.
---

# yt-digest

Adapted from [yt-digest](https://github.com/tga-cheetung/yt-digest) (MIT, copyright The GTM Architects). Same job: a note you can read instead of rewatching. The input may already be an Obsidian Web Clipper markdown. The digest is written twice, under an H1 `Français` and an H1 `English`, and a sibling HTML page shows one language at a time, with the slides, the transcript of each section, and the video in a popup.

The format is the Levi Strauss pair. Read [reference.md](reference.md), then read both files it names, before writing. Copy that structure. Do not redesign the page, and do not put YAML back above the title.

Scripts live in `scripts/` beside this file (`~/.cursor/skills/yt-digest/scripts/`). Run them from that directory. `yt-dlp` and `ffmpeg` calls need a full-permission shell: the sandbox cannot reach YouTube and cannot read the cookie file.

## Output

| Input | Digest and page | Frames |
|---|---|---|
| Clipper `.md` | same folder, `<stem>.digest.md` and `<stem>.html` | same folder, `<stem>.frames/` |
| YouTube URL only | `~/Documents/NicolasVaultOnMac/Clippings/YouTube/<slug>.md` and `<slug>.html` | `<slug>.frames/` next to them |

Do not overwrite an existing digest or page. If either file is already there, stop and give its path unless the user asked to regenerate it. Do not regenerate the Levi Strauss reference files unless the user points at those files.

Staging (`/tmp/yt-digest/<id>/`) holds the video and is deleted at the end. The vault keeps the digest, the page, and the JPEGs. The same files are copied into the catalog repo and pushed, so the reading copy is https://nmarchand73.github.io/yt-digests/.

## Workflow

### 1. Resolve the source

**Clipper file** (frontmatter `source:` plus `**m:ss** ·` cues):

```bash
python3 ~/.cursor/skills/yt-digest/scripts/parse_clipper.py "$CLIPPER"
```

Use `url`, `title`, `channel`, `published`, `chapters`, `visual_cues`. The markdown is the transcript. Do not download captions. Pass `--no-subs` to fetch.

**URL only:**

```bash
mkdir -p /tmp/yt-digest
META=$(~/.cursor/skills/yt-digest/scripts/fetch.sh "$URL" "/tmp/yt-digest/$ID")
```

Then flatten captions:

```bash
python3 ~/.cursor/skills/yt-digest/scripts/parse_vtt.py "$TRANSCRIPT_PATH"
```

If `transcript_path` is empty and there is no clipper, stop. Say that YouTube has no captions. Do not invent a transcript.

Fetch prints one JSON object: `id`, `title`, `channel`, `duration_seconds`, `upload_date`, `slug`, `transcript_path`, `video_path`, `url`.

### 2. Download

Clipper path (video only):

```bash
META=$(~/.cursor/skills/yt-digest/scripts/fetch.sh "$URL" "/tmp/yt-digest/$ID" --no-subs)
```

URL path already downloaded the video in step 1. If `video_path` is empty, stop and report the yt-dlp error.

### 3. Survey the deck, then choose the frames

The capture time comes from what is on screen. A regular interval is not a choice, and `visual_cues` is not the inventory. That list only catches a few phrases (`you can see`, `this slide`). A conference deck often keeps one title up for minutes while the panel beside it changes. Each finished panel is its own slide.

After the video is on disk, make contact sheets and open every sheet before picking timestamps:

```bash
mkdir -p "/tmp/yt-digest/$ID/sheets"
ffmpeg -y -i "$VIDEO_PATH" \
  -vf "fps=1/6,scale=280:-1,tile=8x5" \
  -frames:v 8 "/tmp/yt-digest/$ID/sheets/sheet-%02d.jpg"
```

Eight columns, five rows, one cell every 6 seconds. Cell n (0-based, left to right, then top to bottom) on sheet s is at `t = ((s - 1) * 40 + n) * 6` seconds.

Mark a cell when the slide content changes: a new title, a new chart, a new card, a new sentence, a highlighted stage. The same title with a different panel is a new slide. Skip the sponsor slate, the speaker's name card, applause, and a wide shot of the room, unless that wide shot is the only view of a slide (a QR on the physical screen). Check a few seconds earlier before keeping the wide shot.

Then pick one timestamp per distinct finished panel, a second or two after it has finished drawing, and read the transcript around that second. The words say which panel the point is about. The sheet says when that panel is actually up.

- Talking-head with a few visuals: 4–8, and only where the screen carries information the words do not.
- A slide deck: usually 8–14. Keep a distinct finished panel even when that goes past 14. Do not drop one to land inside the range.

Do not write that a number is only spoken, or only printed, until the sheets show which it is. When the slide and the sentence differ, the digest says both.

A spoken principle with no panel on the sheets stays text-only.

### 4. Extract, then look

```bash
~/.cursor/skills/yt-digest/scripts/extract_frames.sh "$VIDEO_PATH" "$FRAMES_DIR" 96 117 334
python3 ~/.cursor/skills/yt-digest/scripts/frame_manifest.py "$FRAMES_DIR"
```

Timestamps may be seconds (`96`) or clock time (`1:36`). Files are `frame-MM-SS.jpg`.

Open every full JPEG, not only the contact sheet. The manifest flags `near_black` and `duplicate_of`.

- Drop blank frames, transitions, and duplicates. Keep one picture per finished panel.
- `duplicate_of` is only a hint. White title slides often share a hash even when the content differs. Open the file.
- If the frame is the speaker, or the previous panel, extract again a few seconds earlier and a few seconds later. One retry. If it is still the wrong picture, omit the image and keep the point.
- An animated panel is kept when that state has finished appearing, not on the first card. A later state of the same titled deck is a different picture.
- Caption the image from what is **on the screen**, not only from the sentence that cued it.

### 5. Write the digest and the page

Read [reference.md](reference.md) and both files it names. The new digest follows the markdown file. The new page copies the HTML file's head, style, and script, then replaces the talk.

Both languages are complete and sequential. `# Français` first, `# English` second. Quotes stay verbatim. The page shows one language at a time, keeps each section's transcript behind "Ses mots" and "His words", "Her words", or "Their words" — match the speaker. The Levi page says "Her words" because that speaker is a woman. "Voir à …" opens in the popup at that moment. The hero is the first content slide. When the talk opens on a question card, that card is the hero, and the chart that follows stays a figure in the opening.

Assembly rules that are easy to miss:

- The markdown file starts at `# Français`. No YAML, no second title, no wikilink.
- Image path in the markdown is relative and wrapped in angle brackets. On the page, the same path is percent-encoded.
- The opening section comes before En bref. It is the talk's own opening, not a story pasted from the reference.
- Every cue goes in exactly one passage. The body of a passage is flowing prose, not a timestamped list. The range and the single video link appear only when the passage is open.
- A point with no slide is still a point, and still has a passage.
- Write both files only after step 4. A broken image link is a failed run.

### 6. Delete the video

```bash
python3 -c "import shutil, sys; shutil.rmtree(sys.argv[1], ignore_errors=True)" "/tmp/yt-digest/$ID"
```

That removes the staging directory only. It must not touch the digest, the page, or the frames folder.

### 7. Publish

Run this after the digest and the page exist and every image link resolves. It needs a full-permission shell: the push leaves the sandbox.

```bash
python3 ~/.cursor/skills/yt-digest/scripts/publish.py "$PAGE"
```

`$PAGE` is the new `.html`. The script reads the French masthead (title, subtitle, byline, duration, date), copies the page, the digest, the frames folder, and the transcript the page already links to, then rebuilds `catalog.json` and `index.html`. A session code in the filename becomes the card label (`BRK318`). A keynote becomes `Keynote`. Anything else takes the last word of the event slug. Pass `--kicker LAB681` when that guess is wrong.

The event is the last ` · ` segment of the byline. Known events stay in their folders (`ignite-2026`, `build-2026`, `github-universe-2026`, `reinvent-2026`). A new event gets a new folder and a new section.

The script commits and pushes `main`. Do not force-push. If the push fails, leave the vault files in place and report the git error. The site updates when GitHub Pages finishes the build.

### 8. Report

Last lines:

```
DIGEST: <absolute path>
PAGE: <absolute path>
SITE: <public url printed by publish.py>
```

Name how many distinct slides were kept, and any moment where a frame was dropped after the retry.

## This machine

`fetch.sh` clears proxy variables, passes `--js-runtimes deno`, and uses `~/Documents/Videos/DJSet/private/cookies.txt` when that file exists (override with `YTDLP_COOKIES`). Video-only, 720p30 when YouTube offers it. No audio.

If yt-dlp says only images or storyboards are available, the installed build is behind YouTube's player. Download the current macOS release from the yt-dlp GitHub releases and rerun with `YTDLP_BIN` set to that binary. Do not use storyboard thumbnails as the slides.

The catalog repo is the directory that contains this skill (`~/Documents/Dev/Projects/yt-digests`). `publish.py` finds it from its own path. Override with `YT_DIGEST_SITE`.

## Failure modes

- **No captions and no clipper:** stop. Do not ship an empty digest.
- **yt-dlp 403 or bot check:** print the yt-dlp error. Do not improvise a second cookie path.
- **Only storyboards:** the yt-dlp build lost the YouTube n-challenge. Rerun with `YTDLP_BIN` pointing at a current release. Do not ship a digest of tiny storyboard tiles.
- **ffmpeg misses one timestamp:** keep the other frames. Omit the broken image. Do not leave an image link to a missing file.
- **Digest or page already exists:** stop, unless the user asked to regenerate. Do not publish a page you did not just write.
- **Push rejected:** report the git error. Do not force-push. The vault copy is still the digest.
- **Frames chosen only from `visual_cues`:** the deck was not surveyed. Make the contact sheets and open them before writing. A missing panel is a failed run.
