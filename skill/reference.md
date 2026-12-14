# Reference digest and page

Read both files before writing. They are the format. Copy their structure. Replace the talk. Do not invent a second layout, and do not put YAML back in front of the title.

- Digest: `/Users/nicolasmarchand/Documents/NicolasVaultOnMac/Github Conf 26/17 agents, one SDLC How Levi Strauss reimagined development on GitHub.digest.md`
- Page: `/Users/nicolasmarchand/Documents/NicolasVaultOnMac/Github Conf 26/17 agents, one SDLC How Levi Strauss reimagined development on GitHub.html`

For a new talk, copy the page's `<head>`, `<style>`, and the script at the bottom. Change the video id, the copy, the figures, the rail, and the passages. Keep the class names.

## Markdown

The file starts with `# Français`. No YAML. No wrapping title above that H1. No Obsidian wikilink.

Then the full French digest, then `# English`, then the same digest in English. Do not interleave the two languages inside a section. A quote is verbatim, in the language of the talk, repeated in both halves, not translated.

Each half, in this order:

1. Masthead: short title in bold, subtitle in bold, one byline, one link row. The link row is YouTube, duration, the date written out, and `[Transcript](<clipper.md>)`. The date is `8 novembre 2026` in French and `8 November 2026` in English.
2. Opening section, before En bref. Use the talk's own opening, not a story pasted from the reference. Heading plus a deep link. Two to four paragraphs, one verbatim quote, then the lede. When the opening walks across several slides (a question card, then a chart, then a second card), each finished slide gets its own figure here.
3. `## En bref` / `## In brief`. Five standalone sentences.
4. `## Points clés` / `## Key points`. Numbered `###` headings. Each point is two to four sentences, the slide if one was kept, and a short quote when the speaker said the line. One image per point. The same picture is embedded on the first point only. A later state of that deck, with a new panel, is a new point and a new picture. If the slide and the sentence give different numbers, say both. Do not call a figure spoken-only, or slide-only, without having seen the frame.
5. `## Questions ouvertes` / `## Open questions`. One to three questions the talk raises and does not answer. Omit the section when there is nothing concrete.

Image path, angle brackets because of spaces:

```markdown
![Légende de ce qui est à l'écran](<stem.frames/frame-MM-SS.jpg>)
```

The caption names what is on the screen. French caption in the French half, English caption in the English half. Deep link: `[0:21](https://www.youtube.com/watch?v=<id>&t=21s)`.

The HTML page carries the transcript. Do not paste the cues again at the bottom of the markdown.

## Page

Self-contained. `html lang="fr" data-lang="fr"`. Fraunces and Figtree. Paper `#f4f0e8`, ink `#1c1915`, copper `#8d3d16`. One language shows at a time.

- Head script sets `lang` and `data-lang` before paint. A click on the toggle is remembered in `localStorage` key `digest-lang-choice`. Without that choice, the language is the first `fr` or `en` in `navigator.languages`.
- Toggle is a fixed pill, top right. Buttons `data-lang="fr"` and `data-lang="en"`, `aria-pressed`. Clicking writes `digest-lang-choice` and sets `document.documentElement.lang`. Do not write that key on load.
- French is the unmarked text plus `.fr`. English paragraphs are `.en`. English headings are an `.en-title` span inside the French heading. The heading's font size goes to 0 in English so only `.en-title` shows. Do not wrap every French word in a span.
- `html[data-lang="en"] main p:not(.en):not(.num):not(.spoken)` hides French body paragraphs. `.spoken` stays visible in both languages, because the talk is not translated.
- Hero: the first content slide is a block image, then the title on paper. A talk that opens on a question card uses that card, not the first chart. Do not put the title on top of the photograph. `.hero { background: var(--paper); }`. When the French title differs from the English one, `html[data-lang="en"] .hero h1` goes to font-size 0 and `.hero h1 .en-title` carries the English title at the h1 size.
- Image `src` is percent-encoded (spaces and the comma).
- Sticky rail, reading progress, stats, figures, image lightbox. Section times in `.num` stay copper links to YouTube. `aria-current` is set by adding the attribute and removed by deleting it. Never set `aria-current="false"`.
- Footer "voir la vidéo" / "watch the talk" navigates to YouTube. Only `a.watch` opens the popup.

### Passage

Every section, including the opening and the points, ends with one `<details class="passage" name="passage">`. `name="passage"` keeps a single disclosure open.

Collapsed summary is only "Ses mots" and the matching English label: "His words", "Her words", or "Their words". The Levi page says "Her words" because that speaker is a woman. No time range on the summary.

When open:

- One `.range` line. Clocks are `<span class="stamp">`, zero-padded (`00:03`, `16:27`), ink, weight 400. Not links, not copper.
- One `<a class="watch">` to YouTube at the first cue of that passage. Label "Voir à 00:03" / "Watch at 00:03".
- The cues joined into `<p class="spoken">`. Spaces between cues. No timestamp on a line. A new paragraph starts only when the gap to the next cue is at least 12 seconds and the current paragraph already has at least 40 words.
- Slice the cues by the section's start time, inclusive, up to the next section's start. The story starts at the first cue, including the welcome, so nothing is left out. Every cue belongs to exactly one passage.

### Player

`<dialog class="player" id="player">` with an iframe. A click on `a.watch` calls `preventDefault`, reads `t` with `parseInt` (`789s` becomes 789), sets the iframe, then `showModal()`.

```text
https://www.youtube.com/embed/<id>?start=<seconds>&autoplay=1&rel=0&hl=<fr|en>
```

`hl` follows the page language. It sets the player chrome and the caption language. It does not select YouTube's dubbed audio track. Do not describe it as switching the voice.

Fermer / Close, Escape (`cancel`, then `preventDefault`), and a click outside the dialog all close it and set `frame.src = ""` so the sound stops. The `href` stays, so a middle-click still opens YouTube. Changing language while the dialog is open reloads the same start with the new `hl`.

The image lightbox is a separate overlay. Escape on the lightbox is a window `keydown`. The dialog uses `cancel`. Do not merge them.
