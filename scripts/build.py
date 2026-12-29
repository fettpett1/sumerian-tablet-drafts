#!/usr/bin/env python3
"""Build the static tablet site.

Reads content/translations.md and content/tablets/<P-number>/ and writes a
plain HTML folder to dist/. Links are relative unless a base path is set, so
the same folder works at a GitHub Pages project URL.

  python3 scripts/build.py
  BASE_PATH=/repo-name python3 scripts/build.py
"""

from __future__ import annotations

import html
import json
import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
TABLETS = CONTENT / "tablets"
ASSETS = ROOT / "assets"
CONFIG_PATH = ROOT / "site.config.json"
DIST = ROOT / "dist"

# Fixed category list, in display order. A tablet with no Categories line,
# or with only unknown names, is filed under Other.
CATEGORIES = [
    "Receipts & Transactions",
    "Accounts & Inventories",
    "Labor Records",
    "School Work",
    "Scholarly/Lexical Texts",
    "Religion & Mythology",
    "History & Royal Inscriptions",
    "Letters",
    "Legal Texts",
    "Royal & Votive Inscriptions",
    "Literary",
    "Offerings & Cult",
    "Livestock",
    "Textiles",
    "Metals",
    "Tools & Equipment",
    "Cereals & Foodstuffs",
    "Agriculture",
    "Agriculture (orchards)",
    "Agriculture (irrigation)",
    "Fish & Fishing (?)",
    "Letters & Orders",
    "Labor & Personnel",
    "Household Goods & Furniture",
    "Food & Provisions",
    "Lexical & School Texts",
    "Accounts",
    "Accounts & Balances",
    "Agriculture & Irrigation",
    "Agriculture (grain transport)",
    "Agriculture (land allotment)",
    "Agriculture (plow teams)",
    "Boats",
    "Building",
    "Building & Dedication",
    "Deliveries",
    "Deliveries (mu-kux)",
    "Expenditures",
    "Food & Provisions (barley)",
    "Grain & Flour",
    "Labor",
    "Labor & Wages",
    "Leather",
    "Legal Texts (sale)",
    "Legal/Administrative procedure",
    "Livestock (equids)",
    "Livestock (wild animals)",
    "Oaths",
    "Prosopography",
    "Rations & Allotments",
    "Rations (barley)",
    "Raw Materials",
    "Religion & Cult",
    "Religion & Cult (festivals)",
    "Religion & Cult (royal ancestor cult)",
    "Religion & Cult (temple household)",
    "Royal Household",
    "Royal Inscriptions",
    "Royal Inscriptions / Votive",
    "School & Scribal Life",
    "Seals",
    "Seals (envelope)",
    "Silver",
    "Slavery",
    "Temple administration",
    "Textiles (wool)",
    "Trade & Merchants",
    "Transport (boats)",
    "Travel",
    "Wild animals",
    "Wisdom & Proverbs",
    "Women's household (e2-munus)",
    "Administrative & Economic",
    "Animals",
    "Grain & Rations",
    "Incantation",
    "Labor & Work Orders",
    "Lexical",
    "Lexical (drawn from the literary pool)",
    "Lexical, Sumerian-Akkadian (drawn from the literary pool)",
    "Literary (catalogue)",
    "Literary catalogue or liturgical list",
    "Literary letter",
    "Literary letters",
    "Literature & School Texts",
    "Loans & Legal",
    "Metal & Objects",
    "Royal inscription",
    "Royal/Votive Inscriptions",
    "administrative-style copy",
    "Other",
]

FIELD_ORDER = [
    "CDLI",
    "Period",
    "Provenience",
    "Genre",
    "Language",
    "Museum no.",
    "Dimensions",
    "Date",
    "Date (CDLI)",
    "Publications",
    "Confidence",
    "Categories",
]

# Local file pointers, not catalog text. The photographs are shown in the gallery.
SKIP_FIELDS = {"Images", "One-line description", "Description"}

HEADING = re.compile(r"^##\s+(P\d+)\s+[—–-]\s+(.+?)\s*$")
FIELD = re.compile(r"^-\s+([^:]+):\s*(.*)$")
FENCE = re.compile(r"^```([A-Za-z0-9_-]*)\s*$")

SITEWIDE = (
    "Every English translation on this site is an unreviewed, machine-assisted "
    "draft. It has not been checked by a specialist."
)


def slugify(name: str) -> str:
    text = name.lower().replace("&", " and ").replace("/", " ")
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text or "category"


def load_config() -> dict:
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    override = os.environ.get("BASE_PATH")
    if override is not None:
        config["basePath"] = override
    base = (config.get("basePath") or "").strip()
    if base in ("", ".", "./"):
        base = ""
    elif not base.startswith("/") and not base.startswith("http"):
        base = "/" + base
    config["basePath"] = base.rstrip("/")
    return config


def esc(text: str) -> str:
    return html.escape(text or "", quote=True)


def inline_md(text: str) -> str:
    """Escape text, then restore a small inline subset: **bold**, *em*, `code`, [label](url)."""
    escaped = esc(text)
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"(?<!\*)\*(.+?)\*(?!\*)", r"<em>\1</em>", escaped)
    escaped = re.sub(r"`(.+?)`", r"<code>\1</code>", escaped)

    def link(match: re.Match) -> str:
        label, url = match.group(1), match.group(2)
        if url.startswith(("http://", "https://", "mailto:")) or url.startswith(("#", "/")):
            return f'<a href="{url}">{label}</a>'
        return match.group(0)

    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, escaped)


def render_markdown(source: str) -> str:
    blocks: list[str] = []
    paragraph: list[str] = []
    items: list[str] = []

    def flush_paragraph() -> None:
        if paragraph:
            blocks.append("<p>" + " ".join(inline_md(part) for part in paragraph) + "</p>")
            paragraph.clear()

    def flush_items() -> None:
        if items:
            lis = "".join(f"<li>{inline_md(item)}</li>" for item in items)
            blocks.append(f"<ul>{lis}</ul>")
            items.clear()

    for raw in source.splitlines():
        line = raw.rstrip()
        if not line.strip():
            flush_paragraph()
            flush_items()
            continue
        if line.startswith("### "):
            flush_paragraph()
            flush_items()
            blocks.append(f"<h3>{inline_md(line[4:])}</h3>")
        elif line.startswith("## "):
            flush_paragraph()
            flush_items()
            blocks.append(f"<h2>{inline_md(line[3:])}</h2>")
        elif line.startswith("# "):
            flush_paragraph()
            flush_items()
            blocks.append(f"<h1>{inline_md(line[2:])}</h1>")
        elif line.startswith("- "):
            flush_paragraph()
            items.append(line[2:].strip())
        else:
            flush_items()
            paragraph.append(line.strip())
    flush_paragraph()
    flush_items()
    return "\n".join(blocks)


def tablet_description(tablet: dict) -> str:
    fields = tablet["fields"]
    return fields.get("One-line description") or fields.get("Description") or tablet["designation"]


def first_url(value: str) -> str:
    match = re.search(r"https://[^\s)]+", value or "")
    return match.group(0) if match else ""


def link_urls(value: str) -> str:
    parts: list[str] = []
    last = 0
    for match in re.finditer(r"https://[^\s)]+", value or ""):
        parts.append(esc(value[last:match.start()]))
        url = match.group(0)
        parts.append(f'<a href="{esc(url)}">{esc(url)}</a>')
        last = match.end()
    parts.append(esc((value or "")[last:]))
    return "".join(parts)


def parse_translations(path: Path) -> tuple[str, list[dict]]:
    lines = path.read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n").split("\n")
    intro: list[str] = []
    tablets: list[dict] = []
    current: dict | None = None
    mode = "intro"  # intro | fields | body | fence | notes
    section = ""
    fence_lang = ""
    fence_buf: list[str] = []
    notes_buf: list[str] = []
    revision_buf: list[str] = []

    def finish() -> None:
        nonlocal current
        if current is None:
            return
        current["notes"] = "\n".join(notes_buf).strip()
        current["revision"] = "\n".join(revision_buf).strip()
        current["categories"] = normalize_categories(
            current["fields"].get("Categories") or current["fields"].get("Category") or ""
        )
        tablets.append(current)
        current = None

    for line in lines:
        heading = HEADING.match(line)
        if heading and mode != "fence":
            finish()
            notes_buf = []
            section = ""
            current = {
                "p": heading.group(1),
                "designation": heading.group(2).strip(),
                "fields": {},
                "atf": "",
                "translation": "",
                "plain": "",
                "notes": "",
                "notes_heading": "Notes",
                "atf_heading": "Transliteration",
                "translation_heading": "Tentative translation",
                "revision": "",
                "revision_heading": "",
                "categories": [],
            }
            mode = "fields"
            revision_buf = []
            continue
        if current is None:
            intro.append(line)
            continue
        if mode == "fence":
            if line.startswith("```"):
                text = "\n".join(fence_buf).strip("\n")
                kind = section
                if fence_lang in ("atf", "transliteration"):
                    kind = "atf"
                elif fence_lang in ("translation", "english"):
                    kind = "translation"
                elif fence_lang == "plain" or section == "plain":
                    kind = "plain"
                if kind not in ("atf", "translation", "plain"):
                    kind = "translation" if current["atf"] else "atf"
                current[kind] = text
                fence_buf = []
                mode = "body"
            else:
                fence_buf.append(line)
            continue
        if line.startswith("### "):
            title = line[4:].strip()
            low = title.casefold()
            if low.startswith("plain"):
                section = "plain"
                mode = "body"
            elif low.startswith("revised"):
                section = "revision"
                current["revision_heading"] = title
                mode = "revision"
            elif "note" in low:
                section = "notes"
                current["notes_heading"] = title
                mode = "notes"
            elif "transliterat" in low:
                section = "atf"
                current["atf_heading"] = title
                mode = "body"
            elif "translat" in low:
                section = "translation"
                current["translation_heading"] = title
                mode = "body"
            else:
                mode = "notes"
                notes_buf.append(line)
            continue
        fence = FENCE.match(line)
        if fence and mode == "notes" and not current["atf"] and "#atf:" in "\n".join(notes_buf):
            # A closing fence whose opening marker was missing. The buffer is the transliteration.
            current["atf"] = "\n".join(notes_buf).strip("\n")
            notes_buf = []
            mode = "body"
            continue
        if fence and mode in ("fields", "body", "notes", "revision"):
            mode = "fence"
            fence_lang = (fence.group(1) or "").lower()
            fence_buf = []
            continue
        if mode == "fields":
            raw = line.strip()
            if raw.startswith("- "):
                body = raw[2:].replace("**", "").strip()
                if ":" in body:
                    key, value = body.split(":", 1)
                    current["fields"][key.strip()] = value.strip()
                    continue
            if raw:
                mode = "notes"
                notes_buf.append(line)
            continue
        if mode == "revision":
            revision_buf.append(line)
            continue
        if mode == "notes":
            notes_buf.append(line)

    if mode == "fence":
        raise SystemExit("translations.md ends inside a fenced block")
    finish()
    return "\n".join(intro).strip(), tablets


def normalize_categories(raw: str) -> list[str]:
    if not raw.strip():
        return ["Other"]
    known = {name.casefold(): name for name in CATEGORIES}
    found: list[str] = []
    for part in re.split(r"[;]", raw):
        name = part.strip()
        if not name:
            continue
        canonical = known.get(name.casefold())
        if canonical is None:
            print(f"warning: unknown category {name!r}; filing the tablet under Other as well", file=sys.stderr)
            canonical = "Other"
        if canonical not in found:
            found.append(canonical)
    return found or ["Other"]


def confidence_level(value: str) -> str:
    text = (value or "").strip().casefold()
    if text.startswith("medium-high"):
        return "medium-high"
    if text.startswith("low-medium"):
        return "low-medium"
    if text.startswith("high"):
        return "high"
    if text.startswith("medium"):
        return "medium"
    if text.startswith("low"):
        return "low"
    return "unknown"


def image_files(folder: Path, p_number: str) -> dict[str, list[Path]]:
    photos, lineart, details = [], [], []
    if not folder.is_dir():
        return {"photos": photos, "lineart": lineart, "details": details}
    for path in sorted(folder.iterdir()):
        if path.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp"):
            continue
        if path.name.lower() in ("thumb.jpg", "thumb.jpeg", "thumb.png", "thumb.webp"):
            continue
        stem = path.stem.lower()
        if stem.endswith("_l") or stem.endswith("-lineart"):
            lineart.append(path)
        elif stem.endswith("_d") or stem.endswith("-detail"):
            details.append(path)
        else:
            photos.append(path)
    photos.sort(key=lambda path: (path.name != f"{p_number}.jpg", path.name))
    return {"photos": photos, "lineart": lineart, "details": details}


def thumb_source(folder: Path, images: dict[str, list[Path]]) -> Path | None:
    for name in ("thumb.jpg", "thumb.jpeg", "thumb.png", "thumb.webp"):
        path = folder / name
        if path.is_file():
            return path
    if images["photos"]:
        return images["photos"][0]
    return None


class Site:
    def __init__(self, config: dict):
        self.config = config
        self.base = config["basePath"]

    def url(self, depth: int, path: str) -> str:
        path = path.lstrip("/")
        if not self.base:
            prefix = "../" * depth
            return prefix + path if path else (prefix or "./")
        return f"{self.base}/{path}" if path else f"{self.base}/"

    def page(self, *, title: str, description: str, depth: int, body: str, current: str, tablet: dict | None = None) -> str:
        home = self.url(depth, "index.html")
        about = self.url(depth, "about/index.html")
        css = self.url(depth, "assets/site.css")
        js = self.url(depth, "assets/site.js")
        icon = self.url(depth, "assets/favicon.svg")
        cats = tablet["categories"] if tablet else []
        cat_links = []
        # Category nav is filled by the caller via self._category_nav
        nav_cats = getattr(self, "category_nav", [])
        items = []
        for name, count, href in nav_cats:
            items.append(
                f'<li><a href="{esc(href)}">{esc(name)} <span class="count">{count}</span></a></li>'
            )
        cat_menu = (
            '<details class="cat-menu"><summary>Categories</summary><ul>'
            + "".join(items)
            + "</ul></details>"
        )
        tablets_current = ' aria-current="page"' if current == "tablets" else ""
        about_current = ' aria-current="page"' if current == "about" else ""
        footer_extra = ""
        if tablet:
            artifact = tablet["cdli"]
            footer_extra = (
                f'<p>This page’s photograph and transliteration: '
                f'<a href="{esc(artifact)}">{esc(tablet["p"])} on CDLI</a>.</p>'
            )
        return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="icon" href="{esc(icon)}">
<link rel="stylesheet" href="{esc(css)}">
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<header class="site-header">
  <div class="wrap header-row">
    <a class="brand" href="{esc(home)}">
      <span class="brand-kicker">Unreviewed drafts</span>
      <span class="brand-name">{esc(self.config["title"])}</span>
    </a>
    <nav class="nav" aria-label="Site">
      <a href="{esc(home)}"{tablets_current}>Tablets</a>
      <a href="{esc(about)}"{about_current}>About</a>
      {cat_menu}
    </nav>
  </div>
  <p class="sitewide-note"><span class="wrap">{esc(SITEWIDE)}</span></p>
</header>
<main id="content">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <p>Photographs and ATF transliterations are from the <a href="https://cdli.earth/">Cuneiform Digital Library Initiative (CDLI)</a>. The English on this site was not written or reviewed by CDLI.</p>
    {footer_extra}
    <p>{esc(self.config["title"])}. {esc(SITEWIDE)}</p>
  </div>
</footer>
<script src="{esc(js)}"></script>
</body>
</html>
"""


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def copy_images(tablet: dict, images: dict[str, list[Path]], thumb: Path | None) -> dict[str, list[str]]:
    dest_dir = DIST / "images" / tablet["p"]
    dest_dir.mkdir(parents=True, exist_ok=True)
    copied = {"photos": [], "lineart": [], "details": []}
    for kind in ("photos", "lineart", "details"):
        for source in images[kind]:
            target = dest_dir / source.name
            shutil.copy2(source, target)
            copied[kind].append(f"images/{tablet['p']}/{source.name}")
    if thumb is not None:
        shutil.copy2(thumb, dest_dir / "thumb.jpg")
        tablet["thumb"] = f"images/{tablet['p']}/thumb.jpg"
    else:
        tablet["thumb"] = ""
    return copied


def tablet_body(site: Site, tablet: dict, copied: dict[str, list[str]], depth: int) -> str:
    level = confidence_level(tablet["fields"].get("Confidence", ""))
    label = tablet["fields"].get("Confidence", "Unspecified") or "Unspecified"
    cats = []
    for name in tablet["categories"]:
        href = site.url(depth, f"categories/{slugify(name)}/index.html")
        cats.append(f'<a class="tag" href="{esc(href)}">{esc(name)}</a>')
    figures = []
    captions = [("photos", "Photograph"), ("lineart", "Line drawing"), ("details", "Detail")]
    for kind, caption in captions:
        for rel in copied[kind]:
            src = site.url(depth, rel)
            figures.append(
                "<figure>"
                f'<img src="{esc(src)}" alt="{esc(caption + " of " + tablet["designation"] + " (" + tablet["p"] + ")")}">'
                f"<figcaption><span>{esc(caption)}</span> <a href=\"{esc(src)}\">Full size</a></figcaption>"
                "</figure>"
            )
    gallery_class = "gallery multi" if len(figures) > 1 else "gallery"
    gallery = f'<div class="{gallery_class}">{"".join(figures)}</div>' if figures else (
        '<p class="empty">No photograph in this tablet’s folder.</p>'
    )
    rows = []
    seen = set()
    fields = tablet["fields"]
    for key in FIELD_ORDER:
        if key not in fields:
            continue
        seen.add(key)
        value = fields[key]
        if key in ("Categories", "Category"):
            rendered = " ".join(cats) if cats else esc(value)
        elif key == "CDLI":
            rendered = link_urls(value)
        elif key == "Confidence":
            rendered = f'<span class="badge {level}">{esc(label)}</span>'
        else:
            rendered = esc(value)
        rows.append(f"<dt>{esc(key)}</dt><dd>{rendered}</dd>")
    for key, value in fields.items():
        if key in seen or key in SKIP_FIELDS:
            continue
        rendered = link_urls(value) if key in ("CDLI", "Parallel source") else esc(value)
        rows.append(f"<dt>{esc(key)}</dt><dd>{rendered}</dd>")
    description = tablet_description(tablet)
    notes = render_markdown(tablet["notes"]) if tablet["notes"] else "<p>No notes.</p>"
    artifact = tablet["cdli"]
    parallel = fields.get("Parallel source", "").strip()
    parallel_html = ""
    parallel_credit = ""
    if parallel:
        parallel_html = (
            '<aside class="parallel-notice" role="note">'
            "<strong>Published English already exists for this composition.</strong> "
            "CDLI has no translation of this copy. The draft below used a published parallel, "
            'which should be credited alongside the <a href="https://cdli.earth/">Cuneiform Digital Library Initiative (CDLI)</a>: '
            f"{link_urls(parallel)}. "
            'That parallel is from the <a href="https://etcsl.orinst.ox.ac.uk/">Electronic Text Corpus of Sumerian Literature (ETCSL)</a>.'
            "</aside>"
        )
        parallel_credit = (
            f' Parallel translation: {link_urls(parallel)}, '
            'from the <a href="https://etcsl.orinst.ox.ac.uk/">Electronic Text Corpus of Sumerian Literature (ETCSL)</a>.'
        )
    plain_html = ""
    if tablet.get("plain", "").strip():
        plain_html = (
            '<section class="plain-english">'
            "<h2>Plain English</h2>"
            '<p class="plain-kicker">Unreviewed draft. The same translation, in everyday sentences.</p>'
            f'<div class="prose">{render_markdown(tablet["plain"])}</div>'
            "</section>"
        )
    revision_html = ""
    if tablet.get("revision"):
        revision_html = (
            '<aside class="revision-box">'
            f'<h2>{esc(tablet.get("revision_heading") or "Revised after review")}</h2>'
            f'<div class="prose">{render_markdown(tablet["revision"])}</div>'
            "</aside>"
        )
    return f"""
<div class="wrap">
  <aside class="draft-banner" role="note">
    <strong>Unreviewed draft.</strong>
    This English translation is machine-assisted and has not been checked by a specialist. Do not cite it as a scholarly edition.
  </aside>
  {revision_html}
  {parallel_html}
  <p class="page-kicker">{esc(tablet["p"])}</p>
  <div class="tablet-head">
    <h1>{esc(tablet["designation"])}</h1>
    <span class="badge {level}" aria-label="Confidence {esc(label)}">{esc(label)}</span>
  </div>
  <p class="lede">{esc(description)}</p>
  <p class="tags">{"".join(cats)}</p>
  {gallery}
  {plain_html}
  <p class="credit">Photograph and transliteration: <a href="{esc(artifact)}">CDLI artifact {esc(tablet["p"])}</a>, from the <a href="https://cdli.earth/">Cuneiform Digital Library Initiative</a>.{parallel_credit}</p>
  <dl class="meta">{"".join(rows)}</dl>
  <h2>{esc(tablet.get("atf_heading") or "Transliteration")}</h2>
  <pre class="translit">{esc(tablet["atf"]) or "No transliteration in translations.md."}</pre>
  <h2>{esc(tablet.get("translation_heading") or "Tentative translation")}</h2>
  <pre class="translation">{esc(tablet["translation"]) or "No translation in translations.md."}</pre>
  <h2>{esc(tablet.get("notes_heading") or "Notes")}</h2>
  <div class="prose">{notes}</div>
</div>
"""


def index_body(site: Site, tablets: list[dict], depth: int) -> str:
    counts = {name: 0 for name in CATEGORIES}
    for tablet in tablets:
        for name in tablet["categories"]:
            counts[name] = counts.get(name, 0) + 1
    buttons = ['<button type="button" data-filter="all" aria-pressed="true">All <span class="n">' + str(len(tablets)) + "</span></button>"]
    for name in CATEGORIES:
        buttons.append(
            f'<button type="button" data-filter="{esc(name)}" aria-pressed="false">{esc(name)} <span class="n">{counts.get(name, 0)}</span></button>'
        )
    cards = []
    for tablet in tablets:
        href = site.url(depth, f"tablets/{tablet['p']}/index.html")
        level = confidence_level(tablet["fields"].get("Confidence", ""))
        label = tablet["fields"].get("Confidence", "")
        if tablet.get("thumb"):
            thumb = f'<img class="thumb" src="{esc(site.url(depth, tablet["thumb"]))}" alt="">'
        else:
            thumb = '<span class="thumb-fallback">No photo</span>'
        tags = "".join(f'<span class="tag">{esc(name)}</span>' for name in tablet["categories"])
        meta = " · ".join(
            part
            for part in (
                tablet["fields"].get("Period", ""),
                tablet["fields"].get("Provenience", ""),
            )
            if part
        )
        cards.append(
            f"""<article class="card" data-categories="{esc("|".join(tablet["categories"]))}">
  <a class="card-link" href="{esc(href)}">
    {thumb}
    <div>
      <p class="card-kicker">{esc(tablet["p"])} · {esc(tablet["designation"])}</p>
      <h2>{esc(tablet_description(tablet))}</h2>
      <p class="card-meta">{esc(meta)}</p>
      <p class="tags">{tags} <span class="badge {level}">{esc(label)}</span></p>
    </div>
  </a>
</article>"""
        )
    return f"""
<div class="wrap">
  <p class="page-kicker">{len(tablets)} tablet{"s" if len(tablets) != 1 else ""}</p>
  <h1>Read a tablet beside its photograph</h1>
  <p class="lede">{esc(site.config["tagline"])} Filter the list, or open a category page from the menu. Empty categories are listed there too.</p>
  <div class="filters" role="group" aria-label="Filter tablets by category">{"".join(buttons)}</div>
  <div class="catalog">{"".join(cards)}</div>
  <p class="empty" id="filter-empty" hidden>No tablets in this category yet.</p>
</div>
"""


def category_body(site: Site, name: str, tablets: list[dict], depth: int) -> str:
    if not tablets:
        listing = '<p class="empty">No tablets yet.</p>'
    else:
        cards = []
        for tablet in tablets:
            href = site.url(depth, f"tablets/{tablet['p']}/index.html")
            cards.append(
                f'<article class="card"><a class="card-link" href="{esc(href)}">'
                + (
                    f'<img class="thumb" src="{esc(site.url(depth, tablet["thumb"]))}" alt="">'
                    if tablet.get("thumb")
                    else '<span class="thumb-fallback">No photo</span>'
                )
                + f'<div><p class="card-kicker">{esc(tablet["p"])} · {esc(tablet["designation"])}</p>'
                + f'<h2>{esc(tablet_description(tablet))}</h2></div></a></article>'
            )
        listing = f'<div class="catalog">{"".join(cards)}</div>'
    if tablets:
        lede = f'{len(tablets)} tablet{"s" if len(tablets) != 1 else ""} in this category. A tablet can appear in more than one.'
    else:
        lede = "Nothing is filed here yet. A tablet can belong to more than one category."
    return f"""
<div class="wrap">
  <p class="page-kicker">Category</p>
  <h1>{esc(name)}</h1>
  <p class="lede">{lede}</p>
  {listing}
</div>
"""


def categories_index_body(site: Site, grouped: dict[str, list[dict]], depth: int) -> str:
    items = []
    for name in CATEGORIES:
        count = len(grouped.get(name, []))
        href = site.url(depth, f"categories/{slugify(name)}/index.html")
        note = "No tablets yet." if count == 0 else f"{count} tablet{'s' if count != 1 else ''}."
        items.append(f'<li><a href="{esc(href)}">{esc(name)}</a> — {note}</li>')
    return f"""
<div class="wrap prose">
  <p class="page-kicker">Browse</p>
  <h1>Categories</h1>
  <p>Every category is listed, including those with no tablet yet.</p>
  <ul>{"".join(items)}</ul>
</div>
"""


def main() -> None:
    config = load_config()
    source = CONTENT / "translations.md"
    if not source.is_file():
        raise SystemExit(f"missing {source}")
    intro, tablets = parse_translations(source)
    if not tablets:
        raise SystemExit("no tablet sections found in translations.md")
    seen = set()
    for tablet in tablets:
        if tablet["p"] in seen:
            raise SystemExit(f"duplicate section for {tablet['p']}")
        seen.add(tablet["p"])
        cdli = first_url(tablet["fields"].get("CDLI", "")) or f"https://cdli.earth/{tablet['p']}"
        tablet["cdli"] = cdli
        folder = TABLETS / tablet["p"]
        meta_path = folder / "meta.json"
        if meta_path.is_file():
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
            meta_cats = meta.get("categories") or []
            if meta_cats and meta_cats != tablet["categories"]:
                print(
                    f"note: {tablet['p']} meta.json categories {meta_cats} differ from translations.md {tablet['categories']}; using translations.md",
                    file=sys.stderr,
                )

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    shutil.copytree(ASSETS, DIST / "assets")

    site = Site(config)
    grouped = {name: [] for name in CATEGORIES}
    prepared = []
    for tablet in tablets:
        folder = TABLETS / tablet["p"]
        images = image_files(folder, tablet["p"])
        thumb = thumb_source(folder, images)
        copied = copy_images(tablet, images, thumb)
        if not images["photos"]:
            print(f"warning: {tablet['p']} has no photograph", file=sys.stderr)
        tablet["copied"] = copied
        for name in tablet["categories"]:
            grouped.setdefault(name, []).append(tablet)
        prepared.append(tablet)

    def nav_for(depth: int):
        return [
            (name, len(grouped.get(name, [])), site.url(depth, f"categories/{slugify(name)}/index.html"))
            for name in CATEGORIES
        ]

    site.category_nav = nav_for(0)
    write(
        DIST / "index.html",
        site.page(
            title=config["title"],
            description=config["tagline"],
            depth=0,
            body=index_body(site, prepared, 0),
            current="tablets",
        ),
    )
    site.category_nav = nav_for(1)
    about_html = render_markdown(intro) if intro else "<p>No introduction in translations.md.</p>"
    write(
        DIST / "about" / "index.html",
        site.page(
            title=f"About · {config['title']}",
            description="How these tablets were chosen, and what the drafts are not.",
            depth=1,
            body=f'<div class="wrap prose"><p class="page-kicker">About</p>{about_html}</div>',
            current="about",
        ),
    )
    write(
        DIST / "categories" / "index.html",
        site.page(
            title=f"Categories · {config['title']}",
            description="Browse tablets by category.",
            depth=1,
            body=categories_index_body(site, grouped, 1),
            current="",
        ),
    )
    site.category_nav = nav_for(2)
    for name in CATEGORIES:
        write(
            DIST / "categories" / slugify(name) / "index.html",
            site.page(
                title=f"{name} · {config['title']}",
                description=f"Tablets filed under {name}.",
                depth=2,
                body=category_body(site, name, grouped.get(name, []), 2),
                current="",
            ),
        )
    for tablet in prepared:
        description = tablet_description(tablet)
        write(
            DIST / "tablets" / tablet["p"] / "index.html",
            site.page(
                title=f"{tablet['designation']} ({tablet['p']}) · {config['title']}",
                description=description,
                depth=2,
                body=tablet_body(site, tablet, tablet["copied"], 2),
                current="",
                tablet=tablet,
            ),
        )

    missing = []
    for tablet in prepared:
        if not tablet["atf"].strip():
            missing.append(f"{tablet['p']} transliteration")
        if not tablet["translation"].strip():
            missing.append(f"{tablet['p']} translation")
        if tablet.get("revision_heading") and not tablet.get("revision", "").strip():
            missing.append(f"{tablet['p']} revision note")
        if not tablet["copied"]["photos"]:
            missing.append(f"{tablet['p']} photograph")
        page = DIST / "tablets" / tablet["p"] / "index.html"
        text = page.read_text(encoding="utf-8")
        for needle in (
            "Unreviewed draft",
            "https://cdli.earth/",
            tablet["cdli"],
            tablet["p"],
            tablet_description(tablet),
            tablet["fields"].get("Confidence", ""),
            tablet["translation"].strip(),
        ):
            if needle and needle not in text and esc(needle) not in text:
                missing.append(f"{tablet['p']} page missing {needle[:80]!r}")
        if tablet.get("revision") and "Revised after review" not in text:
            missing.append(f"{tablet['p']} missing revision box")
        parallel = tablet["fields"].get("Parallel source", "").strip()
        if parallel:
            if "Electronic Text Corpus of Sumerian Literature" not in text:
                missing.append(f"{tablet['p']} missing ETCSL credit")
            if "etcsl.orinst.ox.ac.uk" not in text:
                missing.append(f"{tablet['p']} missing ETCSL link")
    about = (DIST / "about" / "index.html").read_text(encoding="utf-8")
    for needle in (
        "400 random artifact IDs",
        "not checked by a specialist",
        "Caveats",
        "Batch 2",
        "Sources used",
        "2.5.5.2",
        "2.5.4.11",
    ):
        if needle not in about:
            missing.append(f"about page missing {needle!r}")
    for name in CATEGORIES:
        page = (DIST / "categories" / slugify(name) / "index.html").read_text(encoding="utf-8")
        if not grouped.get(name) and "No tablets yet." not in page:
            missing.append(f"empty category {name}")
    if missing:
        raise SystemExit("build checks failed:\n- " + "\n- ".join(missing))
    print(f"wrote {DIST} ({len(prepared)} tablets, base {config['basePath'] or 'relative'})")


if __name__ == "__main__":
    main()
