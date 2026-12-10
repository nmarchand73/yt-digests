#!/usr/bin/env python3
"""Copy one yt-digest into the GitHub Pages catalog and push it.

The site repo is the directory that contains this skill (skill/scripts/publish.py).
Override with YT_DIGEST_SITE. The catalog is catalog.json beside index.html.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote, unquote, urlparse

SITE_URL = "https://nmarchand73.github.io/yt-digests/"
ORGS = {"microsoft", "amazon web services", "amazon", "aws", "google"}
KNOWN_EVENTS = {
    "build 2026": ("build-2026", "Microsoft Build 2026", "microsoft", "Microsoft"),
    "ignite 2026": ("ignite-2026", "Microsoft Ignite 2026", "microsoft", "Microsoft"),
    "github universe 2026": ("github-universe-2026", "GitHub Universe 2026", "github", "GitHub"),
    "aws re:invent 2026": ("reinvent-2026", "AWS re:Invent 2026", "aws", "AWS"),
    "re:invent 2026": ("reinvent-2026", "AWS re:Invent 2026", "aws", "AWS"),
}
MONTH_FR = ["", "janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]
MONTH_EN = ["", "Jan", "Feb", "Mar", "Apr", "May", "June", "July", "Aug", "Sept", "Oct", "Nov", "Dec"]
TOOLS = {
    "github-universe-2026": [
        {
            "href": "atelier/",
            "kicker_fr": "Outil",
            "kicker_en": "Tool",
            "title_fr": "Atelier agentique",
            "title_en": "Agentic workshop",
            "note_fr": "Cinq phases pour repenser un processus, à partir du récit Levi Strauss.",
            "note_en": "Five phases to rethink a process, from the Levi Strauss talk.",
            "go_fr": "Ouvrir l'atelier",
            "go_en": "Open the workshop",
        }
    ]
}
PLAYLISTS = {
    "build-2026": "https://www.youtube.com/playlist?list=PLlrxD0HtieHicIn65R7Oi_1nFXQr4SbtU",
    "ignite-2026": "https://www.youtube.com/playlist?list=PLVlY3vQ8ERwQ",
    "github-universe-2026": "https://www.youtube.com/playlist?list=PLENrlACZ7mnU",
    "reinvent-2026": "https://www.youtube.com/playlist?list=PLPMQlYqqfdc0",
}
EVENT_SPAN = {
    "reinvent-2026": ("2026-11-30", "2026-12-04"),
}
DEFAULT_NOTES = {
    "build-2026": (
        "Keynote d'ouverture, le 2 juin 2026.",
        "Opening keynote, 2 June 2026.",
    ),
    "github-universe-2026": (
        "Jenny Patchen, Levi Strauss & Co., le 8 novembre 2026.",
        "Jenny Patchen, Levi Strauss & Co., 8 November 2026.",
    ),
    "ignite-2026": (
        "La keynote du 17 novembre, puis BRK318 le 20.",
        "The 17 November keynote, then BRK318 on the 20th.",
    ),
    "reinvent-2026": (
        "SNR303. Les images viennent des photos prises dans la salle.",
        "SNR303. The pictures are photographs taken in the room.",
    ),
}
MONTHS = {
    "janvier": 1, "january": 1,
    "février": 2, "fevrier": 2, "february": 2,
    "mars": 3, "march": 3,
    "avril": 4, "april": 4,
    "mai": 5, "may": 5,
    "juin": 6, "june": 6,
    "juillet": 7, "july": 7,
    "août": 8, "aout": 8, "august": 8,
    "septembre": 9, "september": 9,
    "octobre": 10, "october": 10,
    "novembre": 11, "november": 11,
    "décembre": 12, "decembre": 12, "december": 12,
}
CODE_RE = re.compile(r"\b([A-Z]{2,5}\d{3,5})\b")
CLOCK_RE = re.compile(r"(?<!\d)(\d{1,2}:\d{2}(?::\d{2})?)(?!\d)")
DATE_RE = re.compile(r"(\d{1,2}) ([A-Za-zÀ-ÿ]+) (\d{4})")
IMG_RE = re.compile(r"<img\b[^>]*>", re.I)
HREF_RE = re.compile(r'(?:src|href)="([^"]+)"')


def site_root() -> Path:
    override = os.environ.get("YT_DIGEST_SITE")
    if override:
        return Path(override).expanduser().resolve()
    return Path(__file__).resolve().parents[2]


def git(site: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=site,
        check=check,
        text=True,
        capture_output=True,
    )


def assert_site(site: Path) -> None:
    if not (site / ".git").is_dir():
        raise SystemExit(f"refusing to publish: {site} is not a git repo")
    remote = git(site, "remote", "get-url", "origin").stdout.strip()
    if not remote.endswith("yt-digests.git") and "yt-digests" not in remote:
        raise SystemExit(f"refusing to publish: origin is {remote}")


def masthead(section: str) -> tuple[list[str], str, str]:
    lines = [line.strip() for line in section.splitlines() if line.strip()]
    if lines and lines[0].startswith("# "):
        lines = lines[1:]
    bolds: list[str] = []
    rest: list[str] = []
    for line in lines:
        if line.startswith("## ") or line == "---":
            break
        if line.startswith("**") and line.endswith("**") and len(line) > 4:
            bolds.append(line[2:-2].strip())
        else:
            rest.append(line)
    byline = rest[0] if rest else ""
    link = next((line for line in rest if line.startswith("[")), "")
    return bolds, byline, link


def split_languages(text: str) -> tuple[str, str]:
    parts = re.split(r"\n# English\s*\n", text, maxsplit=1)
    french = parts[0]
    english = parts[1] if len(parts) > 1 else ""
    return french, english


def parse_date(line: str) -> str:
    match = DATE_RE.search(line)
    if not match:
        return ""
    day, month, year = match.groups()
    return f"{int(day)} {month} {year}"


def iso_date(written: str) -> str | None:
    match = DATE_RE.search(written)
    if not match:
        return None
    day, month, year = match.groups()
    number = MONTHS.get(month.lower())
    if not number:
        return None
    return f"{int(year):04d}-{number:02d}-{int(day):02d}"


def short_byline(byline: str) -> str:
    parts = [part.strip() for part in byline.split(" · ") if part.strip()]
    if len(parts) > 1:
        parts = parts[:-1]
    if parts and parts[-1].lower() in ORGS:
        parts = parts[:-1]
    names = [part.split(",", 1)[0].strip() for part in parts]
    return " · ".join(name for name in names if name)


def event_for(byline: str) -> tuple[str, str, str, str]:
    parts = [part.strip() for part in byline.split(" · ") if part.strip()]
    name = parts[-1] if parts else "Conference"
    known = KNOWN_EVENTS.get(name.lower())
    if known:
        return known
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "conference"
    publisher_id, publisher = infer_publisher(name)
    return slug, name, publisher_id, publisher


def infer_publisher(event_title: str) -> tuple[str, str]:
    lower = event_title.lower()
    if lower.startswith("microsoft") or "microsoft" in lower:
        return "microsoft", "Microsoft"
    if "github" in lower:
        return "github", "GitHub"
    if lower.startswith("aws") or "amazon" in lower or "re:invent" in lower:
        return "aws", "AWS"
    token = event_title.split()[0] if event_title.split() else "Autre"
    slug = re.sub(r"[^a-z0-9]+", "-", token.lower()).strip("-") or "autre"
    return slug, token


def derive_kicker(stem: str, title: str, event_id: str) -> str:
    code = CODE_RE.search(stem)
    if code:
        return code.group(1)
    if "keynote" in f"{stem} {title}".lower():
        return "Keynote"
    tokens = [token for token in event_id.split("-") if not token.isdigit()]
    if not tokens:
        return "Session"
    return tokens[-1].capitalize()


def first_image(page: Path) -> tuple[str, str]:
    text = page.read_text(encoding="utf-8")
    for tag in IMG_RE.findall(text):
        src = re.search(r'src="([^"]+)"', tag)
        if not src or src.group(1).startswith(("http", "data:")):
            continue
        alt = re.search(r'alt="([^"]*)"', tag)
        label = html.unescape(alt.group(1)) if alt else ""
        return unquote(src.group(1)), label
    return "", ""


def local_files(page: Path) -> list[Path]:
    text = page.read_text(encoding="utf-8")
    found: list[Path] = []
    seen: set[Path] = set()
    for raw in HREF_RE.findall(text):
        if raw.startswith(("http://", "https://", "mailto:", "#", "data:")):
            continue
        path = (page.parent / unquote(raw.split("?", 1)[0])).resolve()
        if path.is_file() and path not in seen:
            seen.add(path)
            found.append(path)
    return found


def read_talk(page: Path, kicker: str | None = None) -> dict:
    stem = page.name[: -len(".html")] if page.name.endswith(".html") else page.stem
    digest = page.with_name(stem + ".digest.md")
    if not digest.is_file():
        raise SystemExit(f"missing digest: {digest}")
    french, english = split_languages(digest.read_text(encoding="utf-8"))
    bolds, byline, link = masthead(french)
    _, _, english_link = masthead(english) if english else ([], "", "")
    title_fr = bolds[0] if bolds else stem
    title_en = bolds[1] if len(bolds) > 1 else title_fr
    event_id, event_title, publisher_id, publisher = event_for(byline)
    duration = ""
    clock = CLOCK_RE.search(link)
    if clock:
        duration = clock.group(1)
    date_fr = parse_date(link)
    date_en = parse_date(english_link) or date_fr
    has_video = "youtube" in link.lower()
    if duration and date_fr:
        meta_fr = f"{duration} · {date_fr}"
        meta_en = f"{duration} · {date_en}" if date_en else meta_fr
    elif date_fr:
        meta_fr = date_fr
        meta_en = date_en or date_fr
    elif not has_video:
        meta_fr = "Photos de la salle"
        meta_en = "Room photographs"
    else:
        meta_fr = duration
        meta_en = duration
    hero_rel, alt = first_image(page)
    return {
        "stem": stem,
        "kicker": kicker or derive_kicker(stem, title_fr, event_id),
        "title_fr": title_fr,
        "title_en": title_en,
        "byline": short_byline(byline),
        "meta_fr": meta_fr,
        "meta_en": meta_en,
        "hero": hero_rel,
        "alt": alt,
        "date": iso_date(date_fr) or iso_date(date_en),
        "event_id": event_id,
        "event_title": event_title,
        "publisher_id": publisher_id,
        "publisher": publisher,
        "page": page,
        "digest": digest,
    }


def load_catalog(site: Path) -> dict:
    path = site / "catalog.json"
    if not path.is_file():
        return {"events": []}
    return json.loads(path.read_text(encoding="utf-8"))


def save_catalog(site: Path, catalog: dict) -> None:
    path = site / "catalog.json"
    path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def upsert(catalog: dict, talk: dict, replace_kicker: bool) -> None:
    events = catalog.setdefault("events", [])
    event = next((item for item in events if item["id"] == talk["event_id"]), None)
    if event is None:
        note_fr, note_en = DEFAULT_NOTES.get(
            talk["event_id"],
            (talk["meta_fr"], talk["meta_en"]),
        )
        event = {
            "id": talk["event_id"],
            "title": talk["event_title"],
            "publisher_id": talk["publisher_id"],
            "publisher": talk["publisher"],
            "note_fr": note_fr,
            "note_en": note_en,
            "talks": [],
        }
        events.append(event)
    event["publisher_id"] = talk["publisher_id"]
    event["publisher"] = talk["publisher"]
    entry = {
        "stem": talk["stem"],
        "kicker": talk["kicker"],
        "title_fr": talk["title_fr"],
        "title_en": talk["title_en"],
        "byline": talk["byline"],
        "meta_fr": talk["meta_fr"],
        "meta_en": talk["meta_en"],
        "hero": talk["hero"],
        "alt": talk["alt"],
        "date": talk["date"],
    }
    existing = next((item for item in event["talks"] if item["stem"] == talk["stem"]), None)
    if existing and not replace_kicker:
        entry["kicker"] = existing["kicker"]
    if existing:
        existing.update(entry)
    else:
        event["talks"].append(entry)
    remember_event(event)
    event["talks"].sort(key=lambda item: (item.get("date") or "9999-99-99", item["stem"]))
    events.sort(
        key=lambda item: (
            min((talk.get("date") or "9999-99-99") for talk in item["talks"]),
            item["id"],
        )
    )


def q(path: str) -> str:
    return quote(path, safe="/")


def render_card(event_id: str, talk: dict) -> str:
    page = f"{event_id}/{talk['stem']}.html"
    digest = f"{event_id}/{talk['stem']}.digest.md"
    hero = f"{event_id}/{talk['hero']}" if talk.get("hero") else ""
    image = f'<img src="{q(hero)}" alt="{html.escape(talk.get("alt") or "")}" />' if hero else ""
    return f"""
        <article class="card">
          <a class="card-link" href="{q(page)}">
            {image}
            <div class="card-body">
              <p class="kicker">{html.escape(talk["kicker"])}</p>
              <h3>
                <span class="fr">{html.escape(talk["title_fr"])}</span>
                <span class="en">{html.escape(talk["title_en"])}</span>
              </h3>
              <p class="byline">{html.escape(talk["byline"])}</p>
              <p class="meta fr">{html.escape(talk["meta_fr"])}</p>
              <p class="meta en">{html.escape(talk["meta_en"])}</p>
              <p class="go"><span class="fr">Lire la page</span><span class="en">Read the page</span></p>
            </div>
          </a>
          <p class="files"><a href="{q(digest)}">Markdown</a></p>
        </article>"""


def short_event_name(title: str, publisher: str) -> str:
    name = title
    for prefix in (f"{publisher} ", "Microsoft ", "GitHub ", "AWS "):
        if name.startswith(prefix):
            name = name[len(prefix):]
            break
    return re.sub(r"\s+20\d{2}$", "", name).strip() or title


def remember_event(event: dict) -> None:
    playlist = PLAYLISTS.get(event["id"])
    if playlist and not event.get("youtube"):
        event["youtube"] = playlist
    span = EVENT_SPAN.get(event["id"])
    if span and not event.get("starts"):
        event["starts"], event["ends"] = span


def bound_dates(event: dict) -> list[str]:
    explicit = [event.get("starts"), event.get("ends")]
    explicit = [item for item in explicit if item]
    if explicit:
        return sorted(set(explicit))
    return sorted(talk["date"] for talk in event["talks"] if talk.get("date"))


def date_stamp(event: dict) -> dict[str, str] | None:
    dates = bound_dates(event)
    if not dates:
        year = re.search(r"20\d{2}", event.get("title") or "")
        if not year:
            return None
        return {"day": year.group(0), "month_fr": "", "month_en": "", "year": ""}
    first, last = dates[0], dates[-1]
    y1, m1, d1 = (int(part) for part in first.split("-"))
    y2, m2, d2 = (int(part) for part in last.split("-"))
    if first == last:
        day = str(d1)
        month_fr, month_en = MONTH_FR[m1], MONTH_EN[m1]
    elif m1 == m2 and y1 == y2:
        day = f"{d1}–{d2}"
        month_fr, month_en = MONTH_FR[m1], MONTH_EN[m1]
    else:
        day = f"{d1}–{d2}"
        month_fr = f"{MONTH_FR[m1]} – {MONTH_FR[m2]}"
        month_en = f"{MONTH_EN[m1]} – {MONTH_EN[m2]}"
    year = str(y1) if y1 == y2 else f"{y1}–{y2}"
    return {
        "day": day,
        "month_fr": month_fr,
        "month_en": month_en,
        "year": year,
    }


def playlist_link(event: dict) -> str:
    url = event.get("youtube") or PLAYLISTS.get(event["id"])
    if not url:
        return ""
    href = html.escape(url, quote=True)
    return f"""<p class="playlist"><a href="{href}"><span class="fr">Playlist YouTube</span><span class="en">YouTube playlist</span></a></p>"""


def render_tool(tool: dict) -> str:
    return f"""
          <a class="tool" href="{html.escape(tool["href"])}">
            <p class="kicker"><span class="fr">{html.escape(tool["kicker_fr"])}</span><span class="en">{html.escape(tool["kicker_en"])}</span></p>
            <h3>
              <span class="fr">{html.escape(tool["title_fr"])}</span>
              <span class="en">{html.escape(tool["title_en"])}</span>
            </h3>
            <p class="fr">{html.escape(tool["note_fr"])}</p>
            <p class="en">{html.escape(tool["note_en"])}</p>
            <p class="go"><span class="fr">{html.escape(tool["go_fr"])}</span><span class="en">{html.escape(tool["go_en"])}</span></p>
          </a>"""


def render_dated(event: dict) -> str:
    stamp = date_stamp(event)
    if stamp:
        day_class = "day range" if "–" in stamp["day"] else "day"
        parts = [f'<span class="{day_class}">{html.escape(stamp["day"])}</span>']
        if stamp["month_fr"]:
            span = " span" if "–" in stamp["month_fr"] else ""
            parts.append(f'<span class="month{span} fr">{html.escape(stamp["month_fr"])}</span>')
            parts.append(f'<span class="month{span} en">{html.escape(stamp["month_en"])}</span>')
        if stamp["year"]:
            parts.append(f'<span class="year">{html.escape(stamp["year"])}</span>')
        date_html = '<div class="datecol">' + "".join(parts) + "</div>"
    else:
        date_html = '<div class="datecol"><span class="day">—</span></div>'
    cols = " two" if len(event["talks"]) > 1 else ""
    cards = "\n".join(render_card(event["id"], talk) for talk in event["talks"])
    tools = "\n".join(render_tool(tool) for tool in TOOLS.get(event["id"], []))
    name = short_event_name(event["title"], event.get("publisher") or "")
    return f"""
      <div class="dated" id="{html.escape(event["id"])}">
        {date_html}
        <div>
          <h3 class="event-name">{html.escape(name)}</h3>
          <p class="event-note fr">{html.escape(event.get("note_fr") or "")}</p>
          <p class="event-note en">{html.escape(event.get("note_en") or "")}</p>
          {playlist_link(event)}
          <div class="talks{cols}">
            {cards}
          </div>
          {tools}
        </div>
      </div>"""


def publishers_of(catalog: dict) -> list[dict]:
    groups: dict[str, dict] = {}
    order: list[str] = []
    for event in catalog.get("events", []):
        pid = event.get("publisher_id") or "autre"
        if pid not in groups:
            groups[pid] = {
                "id": pid,
                "name": event.get("publisher") or pid,
                "events": [],
            }
            order.append(pid)
        groups[pid]["events"].append(event)
    grouped = [groups[pid] for pid in order]
    grouped.sort(key=lambda group: min((talk.get("date") or "9999-99-99") for event in group["events"] for talk in event["talks"]))
    return grouped


def jump_nav(catalog: dict) -> str:
    return "".join(
        f'<a href="#{html.escape(group["id"])}">{html.escape(group["name"])}</a>'
        for group in publishers_of(catalog)
    )


def render_events(catalog: dict) -> str:
    groups = publishers_of(catalog)
    jump = "\n".join(
        f'<a href="#{html.escape(group["id"])}">{html.escape(group["name"])}</a>'
        for group in groups
    )
    blocks = []
    for group in groups:
        count = len(group["events"])
        tally_fr = "1 conférence" if count == 1 else f"{count} conférences"
        tally_en = "1 conference" if count == 1 else f"{count} conferences"
        dated = "\n".join(render_dated(event) for event in group["events"])
        blocks.append(
            f"""
    <section class="publisher" id="{html.escape(group["id"])}">
      <header class="publisher-head">
        <p class="eyebrow"><span class="fr">Éditeur</span><span class="en">Publisher</span></p>
        <h2>{html.escape(group["name"])}</h2>
        <p class="tally"><span class="fr">{tally_fr}</span><span class="en">{tally_en}</span></p>
      </header>
      {dated}
    </section>"""
        )
    return "\n".join(blocks)


def counts(catalog: dict) -> tuple[str, str]:
    pages = sum(len(event["talks"]) for event in catalog.get("events", []))
    editors = len(publishers_of(catalog))
    years = sorted(
        {
            (talk.get("date") or "")[:4]
            for event in catalog.get("events", [])
            for talk in event["talks"]
            if talk.get("date")
        }
    )
    year = years[0] if len(years) == 1 else "–".join(years) if years else ""
    page_fr = "1 page" if pages == 1 else f"{pages} pages"
    editor_fr = "1 éditeur" if editors == 1 else f"{editors} éditeurs"
    page_en = "1 page" if pages == 1 else f"{pages} pages"
    editor_en = "1 publisher" if editors == 1 else f"{editors} publishers"
    suffix = f" · {year}" if year else ""
    return f"{page_fr} · {editor_fr}{suffix}", f"{page_en} · {editor_en}{suffix}"


def render_index(site: Path, catalog: dict) -> None:
    template = (Path(__file__).resolve().parent / "catalog_template.html").read_text(encoding="utf-8")
    count_fr, count_en = counts(catalog)
    page = (
        template.replace("@@COUNT_FR@@", html.escape(count_fr))
        .replace("@@COUNT_EN@@", html.escape(count_en))
        .replace("@@JUMP@@", jump_nav(catalog))
        .replace("@@EVENTS@@", render_events(catalog))
    )
    (site / "index.html").write_text(page, encoding="utf-8")


def render_readme(site: Path, catalog: dict) -> None:
    rows = []
    for event in catalog.get("events", []):
        titles = ", ".join(talk["title_fr"] for talk in event["talks"])
        publisher = event.get("publisher") or ""
        playlist = event.get("youtube") or PLAYLISTS.get(event["id"], "")
        link = f"[YouTube]({playlist})" if playlist else ""
        rows.append(f"| {publisher} | {event['title']} | {titles} | {link} |")
    table = "\n".join(rows)
    text = f"""# Digests

Ces conférences se lisent à la place de les revoir. Chaque page est bilingue, avec les slides à côté des points et le transcript parlé derrière « Ses mots ».

Le site : {SITE_URL}

| Éditeur | Conférence | Pages | Playlist |
|---|---|---|---|
{table}

L'atelier agentique, tiré de la session Levi Strauss, est à {SITE_URL}atelier/.

Chaque dossier garde la page HTML, le digest Markdown, le transcript source que le lien « Transcript » ouvre, et les images que la page affiche, sous leurs noms d'origine. Un fichier cité par la page n'est copié que s'il est déjà à côté d'elle. Le PDF Reimagine 2026 cité par SNR303 n'y était pas.

La skill qui écrit et publie ces pages est dans [`skill/`](skill/SKILL.md). Elle pousse `main`, et GitHub Pages sert le catalogue.
"""
    (site / "README.md").write_text(text, encoding="utf-8")


def copy_talk(talk: dict, site: Path) -> Path:
    dest = site / talk["event_id"]
    dest.mkdir(parents=True, exist_ok=True)
    page: Path = talk["page"]
    digest: Path = talk["digest"]
    stem = talk["stem"]
    for src in (page, digest):
        target = dest / src.name
        if src.resolve() != target.resolve():
            shutil.copy2(src, target)
    frames = page.with_name(stem + ".frames")
    if frames.is_dir():
        shutil.copytree(frames, dest / frames.name, dirs_exist_ok=True)
    for src in local_files(page):
        try:
            rel = src.resolve().relative_to(page.parent.resolve())
        except ValueError:
            continue
        target = dest / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        if src.resolve() != target.resolve():
            shutil.copy2(src, target)
    transcript = page.with_name(stem + ".md")
    if transcript.is_file():
        target = dest / transcript.name
        if transcript.resolve() != target.resolve():
            shutil.copy2(transcript, target)
    missing = []
    published = dest / page.name
    for raw in HREF_RE.findall(published.read_text(encoding="utf-8")):
        if raw.startswith(("http://", "https://", "mailto:", "#", "data:")):
            continue
        if urlparse(raw).scheme:
            continue
        path = dest / unquote(raw.split("?", 1)[0])
        if raw.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".gif")) and not path.is_file():
            missing.append(raw)
    if missing:
        raise SystemExit("missing images after copy:\n" + "\n".join(missing))
    return published


def adopt_existing(site: Path, catalog: dict) -> None:
    for digest in sorted(site.rglob("*.digest.md")):
        if "skill" in digest.parts:
            continue
        page = digest.with_name(digest.name[: -len(".digest.md")] + ".html")
        if not page.is_file():
            continue
        talk = read_talk(page)
        talk["page"] = page
        upsert(catalog, talk, replace_kicker=False)


def commit_and_push(site: Path, talk: dict | None, push: bool) -> None:
    git(site, "pull", "--ff-only")
    git(site, "add", "--", "catalog.json", "index.html", "README.md", "skill")
    for event in load_catalog(site).get("events", []):
        git(site, "add", "--", event["id"])
    status = git(site, "status", "--porcelain").stdout.strip()
    if not status:
        print("nothing to commit")
        return
    if talk:
        message = f"Publish {talk['title_fr']}.\n\n{talk['event_title']}."
    else:
        message = "Rebuild the digest catalog.\n\nThe index follows catalog.json."
    git(site, "commit", "-m", message)
    if push:
        git(site, "push", "origin", "HEAD")


def public_url(talk: dict) -> str:
    return SITE_URL + q(f"{talk['event_id']}/{talk['stem']}.html")


def main() -> None:
    parser = argparse.ArgumentParser(description="Publish a yt-digest page to GitHub Pages.")
    parser.add_argument("page", nargs="?", help="Path to the talk .html")
    parser.add_argument("--kicker", help="Catalog label, such as BRK318 or Keynote")
    parser.add_argument("--sync", action="store_true", help="Adopt digests already in the site")
    parser.add_argument("--dry-run", action="store_true", help="Print the catalog card and stop")
    parser.add_argument("--no-push", action="store_true", help="Write files but do not commit or push")
    args = parser.parse_args()
    if not args.page and not args.sync:
        parser.error("give a page path, or --sync")

    site = site_root()
    assert_site(site)
    catalog = load_catalog(site)
    talk = None
    if args.page:
        page = Path(args.page).expanduser().resolve()
        if page.suffix != ".html":
            page = page.with_suffix(".html")
        if not page.is_file():
            raise SystemExit(f"missing page: {page}")
        talk = read_talk(page, kicker=args.kicker)
        if args.dry_run:
            shown = {key: value for key, value in talk.items() if key not in {"page", "digest"}}
            print(json.dumps(shown, ensure_ascii=False, indent=2))
            print("SITE:", public_url(talk))
            return
        copy_talk(talk, site)
        upsert(catalog, talk, replace_kicker=bool(args.kicker))
    if args.sync:
        adopt_existing(site, catalog)
    save_catalog(site, catalog)
    render_index(site, catalog)
    render_readme(site, catalog)
    if args.no_push:
        print("SITE:", SITE_URL if talk is None else public_url(talk))
        return
    commit_and_push(site, talk, push=True)
    print("SITE:", SITE_URL if talk is None else public_url(talk))


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as exc:
        sys.stderr.write(exc.stderr or exc.stdout or str(exc))
        sys.stderr.write("\n")
        raise SystemExit(exc.returncode) from exc
