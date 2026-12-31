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

# Nine display topics, in order. Other is a fallback and is hidden when empty.
# Source Categories lines in translations.md are left unchanged; old names are
# mapped here so later batches that still use them file automatically.
TOPICS = [
    "Receipts & Deliveries",
    "Accounts & Inventories",
    "Labor & Rations",
    "Agriculture & Livestock",
    "Religion & Mythology",
    "Royal Inscriptions & History",
    "Literature & Letters",
    "School & Scholarly",
    "Legal",
]
CATEGORIES = TOPICS + ["Other"]

RECEIPTS = "Receipts & Deliveries"
ACCOUNTS = "Accounts & Inventories"
LABOR = "Labor & Rations"
FARM = "Agriculture & Livestock"
RELIGION = "Religion & Mythology"
ROYAL = "Royal Inscriptions & History"
LETTERS = "Literature & Letters"
SCHOOL = "School & Scholarly"
LEGAL = "Legal"

# Old category name -> topic. Keys are matched case-insensitively.
# Seals, Building, and a few mixed labels are decided in map_categories().
TOPIC_MAP = {
    "receipts & transactions": RECEIPTS,
    "deliveries": RECEIPTS,
    "deliveries (mu-kux)": RECEIPTS,
    "expenditures": RECEIPTS,
    "trade & merchants": RECEIPTS,
    "silver": RECEIPTS,
    "accounts": ACCOUNTS,
    "accounts & inventories": ACCOUNTS,
    "accounts & balances": ACCOUNTS,
    "administrative & economic": ACCOUNTS,
    "metals": ACCOUNTS,
    "metal & objects": ACCOUNTS,
    "textiles": ACCOUNTS,
    "textiles (wool)": ACCOUNTS,
    "leather": ACCOUNTS,
    "raw materials": ACCOUNTS,
    "tools & equipment": ACCOUNTS,
    "household goods & furniture": ACCOUNTS,
    "boats": ACCOUNTS,
    "transport (boats)": ACCOUNTS,
    "royal household": ACCOUNTS,
    "women's household (e2-munus)": ACCOUNTS,
    "prosopography": ACCOUNTS,
    "seals (envelope)": ACCOUNTS,
    "labor": LABOR,
    "labor records": LABOR,
    "labor & personnel": LABOR,
    "labor & wages": LABOR,
    "labor & work orders": LABOR,
    "rations & allotments": LABOR,
    "rations (barley)": LABOR,
    "grain & rations": LABOR,
    "food & provisions": LABOR,
    "food & provisions (barley)": LABOR,
    "cereals & foodstuffs": LABOR,
    "grain & flour": LABOR,
    "travel": LABOR,
    "agriculture": FARM,
    "agriculture (orchards)": FARM,
    "agriculture (irrigation)": FARM,
    "agriculture & irrigation": FARM,
    "agriculture (grain transport)": FARM,
    "agriculture (land allotment)": FARM,
    "agriculture (plow teams)": FARM,
    "livestock": FARM,
    "livestock (equids)": FARM,
    "livestock (wild animals)": FARM,
    "animals": FARM,
    "wild animals": FARM,
    "fish & fishing (?)": FARM,
    "religion & mythology": RELIGION,
    "religion & cult": RELIGION,
    "religion & cult (festivals)": RELIGION,
    "religion & cult (royal ancestor cult)": RELIGION,
    "religion & cult (temple household)": RELIGION,
    "offerings & cult": RELIGION,
    "temple administration": RELIGION,
    "incantation": RELIGION,
    "history & royal inscriptions": ROYAL,
    "royal inscription": ROYAL,
    "royal inscriptions": ROYAL,
    "royal/votive inscriptions": ROYAL,
    "royal & votive inscriptions": ROYAL,
    "royal inscriptions / votive": ROYAL,
    "building & dedication": ROYAL,
    "literary": LETTERS,
    "literary (catalogue)": LETTERS,
    "literary catalogue or liturgical list": LETTERS,
    "literary letter": LETTERS,
    "literary letters": LETTERS,
    "literature & school texts": LETTERS,
    "letters": LETTERS,
    "letters & orders": LETTERS,
    "wisdom & proverbs": LETTERS,
    "school work": SCHOOL,
    "scholarly/lexical texts": SCHOOL,
    "lexical & school texts": SCHOOL,
    "lexical": SCHOOL,
    "lexical (drawn from the literary pool)": SCHOOL,
    "lexical, sumerian-akkadian (drawn from the literary pool)": SCHOOL,
    "school & scribal life": SCHOOL,
    "legal texts": LEGAL,
    "legal texts (sale)": LEGAL,
    "loans & legal": LEGAL,
    "legal/administrative procedure": LEGAL,
    "oaths": LEGAL,
    "slavery": LEGAL,
    "other": "Other",
}

# Fragments that are not category names. Do not turn them into topics.
IGNORED_CATEGORY_PARTS = {
    "administrative-style copy",
}

# Old names whose topic depends on the rest of the tablet.
AMBIGUOUS_NAMES = {"seals", "building", "literature & school texts", "history & royal inscriptions"}

# Decisions for tablets whose source categories do not settle the topic.
# Each value replaces the automatic mapping.
TABLET_TOPIC_OVERRIDES = {
    # School lentils of Lipit-Eštar B. The notes say these are royal praise
    # poems copied as school exercises, not royal inscriptions.
    "P410979": [SCHOOL, LETTERS],
    "P410608": [SCHOOL, LETTERS],
    # Category says Literature & School Texts, but the transcribed lines are a
    # bilingual lexical list.
    "P228566": [SCHOOL],
    # Catalogued as a literary catalogue; the surviving lines are sheep,
    # deliveries, and wool. "administrative-style copy" is not a category.
    "P256996": [ACCOUNTS],
    # Labor account dated by Urukagina's year. The second label is the date,
    # not a royal inscription.
    "P221384": [LABOR],
}

LANGUAGES = [
    ("sumerian", "Sumerian"),
    ("akkadian", "Akkadian"),
]
LANGUAGE_SUMERIAN = "Sumerian"
LANGUAGE_AKKADIAN = "Akkadian"
LANGUAGE_BILINGUAL = "Sumerian–Akkadian (bilingual)"

# Previous category page slugs, redirected to the topic that now holds them.
# Names that are also current topics keep their own page.
OLD_CATEGORY_REDIRECTS = {
    "receipts-and-transactions": "receipts-and-deliveries",
    "labor-records": "labor-and-rations",
    "school-work": "school-and-scholarly",
    "scholarly-lexical-texts": "school-and-scholarly",
    "history-and-royal-inscriptions": "royal-inscriptions-and-history",
    "letters": "literature-and-letters",
    "legal-texts": "legal",
    "royal-and-votive-inscriptions": "royal-inscriptions-and-history",
    "literary": "literature-and-letters",
    "offerings-and-cult": "religion-and-mythology",
    "livestock": "agriculture-and-livestock",
    "textiles": "accounts-and-inventories",
    "metals": "accounts-and-inventories",
    "tools-and-equipment": "accounts-and-inventories",
    "cereals-and-foodstuffs": "labor-and-rations",
    "agriculture": "agriculture-and-livestock",
    "agriculture-orchards": "agriculture-and-livestock",
    "agriculture-irrigation": "agriculture-and-livestock",
    "fish-and-fishing": "agriculture-and-livestock",
    "letters-and-orders": "literature-and-letters",
    "labor-and-personnel": "labor-and-rations",
    "household-goods-and-furniture": "accounts-and-inventories",
    "food-and-provisions": "labor-and-rations",
    "lexical-and-school-texts": "school-and-scholarly",
    "accounts": "accounts-and-inventories",
    "accounts-and-balances": "accounts-and-inventories",
    "agriculture-and-irrigation": "agriculture-and-livestock",
    "agriculture-grain-transport": "agriculture-and-livestock",
    "agriculture-land-allotment": "agriculture-and-livestock",
    "agriculture-plow-teams": "agriculture-and-livestock",
    "boats": "accounts-and-inventories",
    "building": "royal-inscriptions-and-history",
    "building-and-dedication": "royal-inscriptions-and-history",
    "deliveries": "receipts-and-deliveries",
    "deliveries-mu-kux": "receipts-and-deliveries",
    "expenditures": "receipts-and-deliveries",
    "food-and-provisions-barley": "labor-and-rations",
    "grain-and-flour": "labor-and-rations",
    "labor": "labor-and-rations",
    "labor-and-wages": "labor-and-rations",
    "leather": "accounts-and-inventories",
    "legal-texts-sale": "legal",
    "legal-administrative-procedure": "legal",
    "livestock-equids": "agriculture-and-livestock",
    "livestock-wild-animals": "agriculture-and-livestock",
    "oaths": "legal",
    "prosopography": "accounts-and-inventories",
    "rations-and-allotments": "labor-and-rations",
    "rations-barley": "labor-and-rations",
    "raw-materials": "accounts-and-inventories",
    "religion-and-cult": "religion-and-mythology",
    "religion-and-cult-festivals": "religion-and-mythology",
    "religion-and-cult-royal-ancestor-cult": "religion-and-mythology",
    "religion-and-cult-temple-household": "religion-and-mythology",
    "royal-household": "accounts-and-inventories",
    "royal-inscriptions": "royal-inscriptions-and-history",
    "royal-inscriptions-votive": "royal-inscriptions-and-history",
    "school-and-scribal-life": "school-and-scholarly",
    "seals": "accounts-and-inventories",
    "seals-envelope": "accounts-and-inventories",
    "silver": "receipts-and-deliveries",
    "slavery": "legal",
    "temple-administration": "religion-and-mythology",
    "textiles-wool": "accounts-and-inventories",
    "trade-and-merchants": "receipts-and-deliveries",
    "transport-boats": "accounts-and-inventories",
    "travel": "labor-and-rations",
    "wild-animals": "agriculture-and-livestock",
    "wisdom-and-proverbs": "literature-and-letters",
    "women-s-household-e2-munus": "accounts-and-inventories",
    "administrative-and-economic": "accounts-and-inventories",
    "animals": "agriculture-and-livestock",
    "grain-and-rations": "labor-and-rations",
    "incantation": "religion-and-mythology",
    "labor-and-work-orders": "labor-and-rations",
    "lexical": "school-and-scholarly",
    "lexical-drawn-from-the-literary-pool": "school-and-scholarly",
    "lexical-sumerian-akkadian-drawn-from-the-literary-pool": "school-and-scholarly",
    "literary-catalogue": "literature-and-letters",
    "literary-catalogue-or-liturgical-list": "literature-and-letters",
    "literary-letter": "literature-and-letters",
    "literary-letters": "literature-and-letters",
    "literature-and-school-texts": "literature-and-letters",
    "loans-and-legal": "legal",
    "metal-and-objects": "accounts-and-inventories",
    "royal-inscription": "royal-inscriptions-and-history",
    "royal-votive-inscriptions": "royal-inscriptions-and-history",
    "administrative-style-copy": "categories/index.html",
}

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
        current["source_categories"] = (
            current["fields"].get("Categories") or current["fields"].get("Category") or ""
        )
        current["categories"] = map_categories(current["source_categories"], current)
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


def category_parts(raw: str) -> list[str]:
    """Split a Categories line into names. Commas stay inside a name.

    Some lines add a short note after the names. A known name at the start of
    a part is kept; leftover prose is not treated as a category.
    """
    known = sorted(TOPIC_MAP, key=len, reverse=True)
    parts: list[str] = []
    for chunk in re.split(r"[;]", raw or ""):
        name = chunk.strip().strip("*").strip()
        if not name:
            continue
        folded = name.casefold()
        if folded in TOPIC_MAP or folded in IGNORED_CATEGORY_PARTS or folded in AMBIGUOUS_NAMES:
            parts.append(name)
            continue
        matched = ""
        for key in known:
            if folded == key or folded.startswith(key + " ") or folded.startswith(key + ",") or folded.startswith(key + "."):
                matched = name[: len(key)]
                break
        if matched:
            parts.append(matched)
            rest = name[len(matched) :].strip(" ,.;:-")
            if rest:
                print(f"note: ignored category prose {rest!r}", file=sys.stderr)
        else:
            parts.append(name)
    return parts


def _prefix_topic(name: str) -> str | None:
    folded = name.casefold()
    rules = (
        ("agriculture", FARM),
        ("livestock", FARM),
        ("lexical", SCHOOL),
        ("literary", LETTERS),
        ("literature", LETTERS),
        ("religion", RELIGION),
        ("royal inscription", ROYAL),
        ("royal/votive", ROYAL),
        ("royal & votive", ROYAL),
        ("legal", LEGAL),
        ("labor", LABOR),
        ("ration", LABOR),
        ("receipt", RECEIPTS),
        ("deliver", RECEIPTS),
        ("account", ACCOUNTS),
        ("letter", LETTERS),
        ("school", SCHOOL),
        ("offering", RELIGION),
    )
    for prefix, topic in rules:
        if folded.startswith(prefix):
            return topic
    return None


def map_categories(raw: str, tablet: dict | None = None) -> list[str]:
    tablet = tablet or {}
    pid = tablet.get("p", "")
    if pid in TABLET_TOPIC_OVERRIDES:
        return list(TABLET_TOPIC_OVERRIDES[pid])
    names = category_parts(raw)
    if not names:
        return ["Other"]
    folded_names = [name.casefold() for name in names]
    genre = (tablet.get("fields") or {}).get("Genre", "")
    description = tablet_description(tablet) if tablet.get("fields") else ""
    blob = f"{genre} {description}".casefold()
    royal_context = any(
        TOPIC_MAP.get(name) == ROYAL or name.startswith("royal") or name.startswith("history & royal")
        for name in folded_names
    ) or "royal" in blob or "votive" in blob
    admin_context = any(
        TOPIC_MAP.get(name) in {RECEIPTS, ACCOUNTS, LABOR, FARM}
        for name in folded_names
    ) or "administrative" in blob
    legal_context = any(TOPIC_MAP.get(name) == LEGAL for name in folded_names) or blob.startswith("legal")

    found: list[str] = []

    def add(topic: str) -> None:
        if topic and topic not in found:
            found.append(topic)

    for name in names:
        folded = name.casefold()
        if folded in IGNORED_CATEGORY_PARTS:
            continue
        if folded == "building":
            add(ROYAL if royal_context else LABOR)
            continue
        if folded == "seals":
            if admin_context or legal_context:
                continue
            add(ROYAL if royal_context else ACCOUNTS)
            continue
        if folded == "literature & school texts":
            if "lexical" in blob and "literary" not in genre.casefold():
                add(SCHOOL)
            else:
                add(LETTERS)
            continue
        topic = TOPIC_MAP.get(folded)
        if topic is None:
            topic = _prefix_topic(name)
        if topic is None:
            print(f"warning: unknown category {name!r}; filing the tablet under Other as well", file=sys.stderr)
            topic = "Other"
        add(topic)
    if "Other" in found and len(found) > 1:
        found = [topic for topic in found if topic != "Other"]
    # A tablet is filed under one topic, or two when the source names two subjects.
    if len(found) > 2:
        found = found[:2]
    return found or ["Other"]


def normalize_categories(raw: str) -> list[str]:
    return map_categories(raw)


def artifact_language_names(folder: Path) -> list[str]:
    path = folder / "artifact.json"
    if not path.is_file():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []
    if isinstance(data, list):
        data = data[0] if data else {}
    names = []
    for item in data.get("languages") or []:
        label = ((item or {}).get("language") or {}).get("language")
        if label:
            names.append(label)
    return names


def detect_language(folder: Path, atf_text: str) -> str:
    """Sumerian, Akkadian, or bilingual, from the ATF and the CDLI language list.

    CDLI currently labels every tablet Sumerian. An ATF language line or an
    inline %a / %akk switch is what shows Akkadian content.
    """
    file_atf = folder / "transliteration.atf"
    text = file_atf.read_text(encoding="utf-8", errors="replace") if file_atf.is_file() else (atf_text or "")
    codes = [code.casefold() for code in re.findall(r"#atf:\s*lang\s+([A-Za-z0-9_-]+)", text)]
    akk_switch = bool(re.search(r"(?:^|[\s=])%(?:a|akk)\b", text))
    sux_switch = bool(re.search(r"(?:^|[\s=])%(?:sux)\b", text))
    atf_akk = any(code.startswith("akk") for code in codes) or akk_switch
    atf_sux = any(code.startswith("sux") for code in codes) or sux_switch
    cdli = [name.casefold() for name in artifact_language_names(folder)]
    cdli_akk = any("akkadian" in name for name in cdli)
    cdli_sux = any("sumerian" in name for name in cdli)
    if atf_akk and (atf_sux or akk_switch):
        return LANGUAGE_BILINGUAL
    if atf_akk:
        return LANGUAGE_AKKADIAN
    if cdli_akk and cdli_sux:
        return LANGUAGE_BILINGUAL
    if cdli_akk and not cdli_sux:
        return LANGUAGE_AKKADIAN
    return LANGUAGE_SUMERIAN


def language_keys(language: str) -> list[str]:
    if language == LANGUAGE_BILINGUAL:
        return ["sumerian", "akkadian"]
    if language == LANGUAGE_AKKADIAN:
        return ["akkadian"]
    return ["sumerian"]


def language_badge(language: str) -> str:
    if language == LANGUAGE_BILINGUAL:
        return '<span class="badge bilingual">bilingual</span>'
    return ""


def language_row(tablet: dict) -> str:
    label = tablet["language"]
    rendered = esc(label)
    if label == LANGUAGE_BILINGUAL:
        rendered += ' <span class="badge bilingual">bilingual</span>'
    drafted = (tablet.get("fields") or {}).get("Language", "").strip()
    if drafted and drafted != label:
        rendered += f'<span class="language-note">{esc(drafted)}</span>'
    return rendered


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
            '<details class="cat-menu"><summary>Topics</summary><ul>'
            + "".join(items)
            + "</ul></details>"
        )
        tablets_current = ' aria-current="page"' if current == "tablets" else ""
        about_current = ' aria-current="page"' if current == "about" else ""
        sumerian_href = self.url(depth, "language/sumerian/index.html")
        akkadian_href = self.url(depth, "language/akkadian/index.html")
        sumerian_current = ' aria-current="page"' if current == "sumerian" else ""
        akkadian_current = ' aria-current="page"' if current == "akkadian" else ""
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
      <a href="{esc(sumerian_href)}"{sumerian_current}>Sumerian</a>
      <a href="{esc(akkadian_href)}"{akkadian_current}>Akkadian</a>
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
        elif key == "Language":
            rendered = language_row(tablet)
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
  <p class="tags">{"".join(cats)} {language_badge(tablet["language"])}</p>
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


def visible_topics(grouped: dict[str, list[dict]]) -> list[str]:
    names = list(TOPICS)
    if grouped.get("Other"):
        names.append("Other")
    return names


def catalog_cards(site: Site, tablets: list[dict], depth: int, *, show_language: bool = False) -> str:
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
                tablet["language"] if show_language else "",
                tablet["fields"].get("Period", ""),
                tablet["fields"].get("Provenience", ""),
            )
            if part
        )
        cards.append(
            f"""<article class="card" data-categories="{esc("|".join(tablet["categories"]))}" data-languages="{esc("|".join(language_keys(tablet["language"])))}">
  <a class="card-link" href="{esc(href)}">
    {thumb}
    <div>
      <p class="card-kicker">{esc(tablet["p"])} · {esc(tablet["designation"])}</p>
      <h2>{esc(tablet_description(tablet))}</h2>
      <p class="card-meta">{esc(meta)}</p>
      <p class="tags">{tags} {language_badge(tablet["language"])} <span class="badge {level}">{esc(label)}</span></p>
    </div>
  </a>
</article>"""
        )
    return "".join(cards)


def index_body(site: Site, tablets: list[dict], depth: int, grouped: dict[str, list[dict]]) -> str:
    counts = {name: 0 for name in CATEGORIES}
    lang_counts = {"sumerian": 0, "akkadian": 0}
    for tablet in tablets:
        for name in tablet["categories"]:
            counts[name] = counts.get(name, 0) + 1
        for key in language_keys(tablet["language"]):
            lang_counts[key] += 1
    buttons = ['<button type="button" data-filter="all" aria-pressed="true">All topics <span class="n">' + str(len(tablets)) + "</span></button>"]
    for name in visible_topics(grouped):
        buttons.append(
            f'<button type="button" data-filter="{esc(name)}" aria-pressed="false">{esc(name)} <span class="n">{counts.get(name, 0)}</span></button>'
        )
    sumerian_href = site.url(depth, "language/sumerian/index.html")
    akkadian_href = site.url(depth, "language/akkadian/index.html")
    akkadian_note = ""
    if lang_counts["akkadian"] < 10:
        akkadian_note = '<p class="lang-note" id="akkadian-note" hidden>Akkadian tablets will be added. Bilingual tablets are listed here with a bilingual badge.</p>'
    return f"""
<div class="wrap">
  <p class="page-kicker">{len(tablets)} tablet{"s" if len(tablets) != 1 else ""}</p>
  <h1>Read a tablet beside its photograph</h1>
  <p class="lede">{esc(site.config["tagline"])} Choose Sumerian or Akkadian, then a topic.</p>
  <div class="lang-switch" role="group" aria-label="Language">
    <button type="button" data-language="all" aria-pressed="true">All languages <span class="n">{len(tablets)}</span></button>
    <button type="button" data-language="sumerian" aria-pressed="false">Sumerian <span class="n">{lang_counts["sumerian"]}</span></button>
    <button type="button" data-language="akkadian" aria-pressed="false">Akkadian <span class="n">{lang_counts["akkadian"]}</span></button>
    <a href="{esc(sumerian_href)}">Sumerian page</a>
    <a href="{esc(akkadian_href)}">Akkadian page</a>
  </div>
  {akkadian_note}
  <div class="filters" role="group" aria-label="Filter tablets by topic">{"".join(buttons)}</div>
  <div class="catalog">{catalog_cards(site, tablets, depth, show_language=True)}</div>
  <p class="empty" id="filter-empty" hidden>No tablets match this language and topic.</p>
</div>
"""


def category_body(site: Site, name: str, tablets: list[dict], depth: int) -> str:
    if not tablets:
        listing = '<p class="empty">No tablets yet.</p>'
    else:
        listing = f'<div class="catalog">{catalog_cards(site, tablets, depth, show_language=True)}</div>'
    if tablets:
        lede = f'{len(tablets)} tablet{"s" if len(tablets) != 1 else ""} in this topic. A tablet is filed under one topic, or two.'
    else:
        lede = "Nothing is filed here yet."
    return f"""
<div class="wrap">
  <p class="page-kicker">Topic</p>
  <h1>{esc(name)}</h1>
  <p class="lede">{lede}</p>
  {listing}
</div>
"""


def categories_index_body(site: Site, grouped: dict[str, list[dict]], depth: int) -> str:
    items = []
    for name in visible_topics(grouped):
        count = len(grouped.get(name, []))
        href = site.url(depth, f"categories/{slugify(name)}/index.html")
        note = "No tablets yet." if count == 0 else f"{count} tablet{'s' if count != 1 else ''}."
        items.append(f'<li><a href="{esc(href)}">{esc(name)}</a> — {note}</li>')
    return f"""
<div class="wrap prose">
  <p class="page-kicker">Browse</p>
  <h1>Topics</h1>
  <p>Tablets are filed under nine topics. A tablet has one topic, or two when the text belongs to both.</p>
  <ul>{"".join(items)}</ul>
</div>
"""


def language_body(site: Site, key: str, tablets: list[dict], depth: int) -> str:
    title = "Sumerian" if key == "sumerian" else "Akkadian"
    members = [tablet for tablet in tablets if key in language_keys(tablet["language"])]
    note = ""
    if key == "akkadian" and len(members) < 10:
        note = "<p>Akkadian tablets will be added. Bilingual tablets appear here and on the Sumerian page, marked bilingual.</p>"
    if not members:
        listing = '<p class="empty">No tablets yet.</p>'
    else:
        listing = f'<div class="catalog">{catalog_cards(site, members, depth, show_language=True)}</div>'
    return f"""
<div class="wrap">
  <p class="page-kicker">Language</p>
  <h1>{esc(title)}</h1>
  <p class="lede">{len(members)} tablet{"s" if len(members) != 1 else ""}.</p>
  {note}
  {listing}
</div>
"""


def redirect_page(target: str, label: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="refresh" content="0; url={esc(target)}">
<link rel="canonical" href="{esc(target)}">
<title>Moved</title>
</head>
<body>
<p>This category has moved to <a href="{esc(target)}">{esc(label)}</a>.</p>
</body>
</html>
"""


ABOUT_FILING = """
## How tablets are filed

Each tablet is filed under one of nine topics, or two when the text belongs to both: Receipts & Deliveries; Accounts & Inventories; Labor & Rations; Agriculture & Livestock; Religion & Mythology; Royal Inscriptions & History; Literature & Letters; School & Scholarly; Legal. Older category names in the drafts are mapped to these topics when the site is built.

Language is Sumerian, Akkadian, or Sumerian–Akkadian (bilingual). The CDLI catalogue lists these tablets as Sumerian. A tablet is Akkadian when its transliteration is marked Akkadian, and bilingual when the transliteration also has Akkadian lines. Bilingual tablets appear in both language lists.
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
        tablet["language"] = detect_language(folder, tablet.get("atf", ""))
        if not tablet["fields"].get("Language"):
            tablet["fields"]["Language"] = tablet["language"]
        meta_path = folder / "meta.json"
        if meta_path.is_file():
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
            meta_cats = meta.get("categories") or []
            if meta_cats:
                mapped_meta = map_categories("; ".join(meta_cats), tablet)
                if mapped_meta != tablet["categories"]:
                    print(
                        f"note: {tablet['p']} meta.json categories {meta_cats} differ from translations.md {tablet['source_categories']}; using translations.md",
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
            for name in visible_topics(grouped)
        ]

    site.category_nav = nav_for(0)
    write(
        DIST / "index.html",
        site.page(
            title=config["title"],
            description=config["tagline"],
            depth=0,
            body=index_body(site, prepared, 0, grouped),
            current="tablets",
        ),
    )
    site.category_nav = nav_for(1)
    about_html = render_markdown(intro) if intro else "<p>No introduction in translations.md.</p>"
    about_html += render_markdown(ABOUT_FILING)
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
            title=f"Topics · {config['title']}",
            description="Browse tablets by topic.",
            depth=1,
            body=categories_index_body(site, grouped, 1),
            current="",
        ),
    )
    site.category_nav = nav_for(1)
    for key, label in LANGUAGES:
        write(
            DIST / "language" / key / "index.html",
            site.page(
                title=f"{label} · {config['title']}",
                description=f"{label} tablets, including bilingual tablets.",
                depth=1,
                body=language_body(site, key, prepared, 1),
                current=key,
            ),
        )
    site.category_nav = nav_for(2)
    for name in visible_topics(grouped):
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
    current_slugs = {slugify(name) for name in CATEGORIES}
    for old_slug, target in OLD_CATEGORY_REDIRECTS.items():
        if old_slug in current_slugs:
            continue
        if target.endswith(".html"):
            dest = site.url(2, target)
            label = "Topics"
        else:
            dest = site.url(2, f"categories/{target}/index.html")
            label = target.replace("-", " ")
        write(DIST / "categories" / old_slug / "index.html", redirect_page(dest, label))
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
        if "<dt>Language</dt>" not in text or tablet["language"] not in html.unescape(text):
            missing.append(f"{tablet['p']} missing language {tablet['language']}")
        if len(tablet["categories"]) > 2:
            missing.append(f"{tablet['p']} has more than two topics")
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
        "How tablets are filed",
        "Sumerian–Akkadian (bilingual)",
    ):
        if needle not in about:
            missing.append(f"about page missing {needle!r}")
    for name in visible_topics(grouped):
        page = (DIST / "categories" / slugify(name) / "index.html").read_text(encoding="utf-8")
        if not grouped.get(name) and "No tablets yet." not in page:
            missing.append(f"empty topic {name}")
    for key, label in LANGUAGES:
        page_path = DIST / "language" / key / "index.html"
        if not page_path.is_file():
            missing.append(f"missing language page {key}")
        elif key == "akkadian" and "Akkadian tablets will be added" not in page_path.read_text(encoding="utf-8"):
            missing.append("akkadian page missing the note that tablets will be added")
    stale = []
    cat_root = DIST / "categories"
    if cat_root.is_dir():
        allowed = {slugify(name) for name in visible_topics(grouped)} | set(OLD_CATEGORY_REDIRECTS)
        for child in cat_root.iterdir():
            if child.is_dir() and child.name not in allowed:
                stale.append(child.name)
    if stale:
        missing.append("stale category pages: " + ", ".join(sorted(stale)))
    if missing:
        raise SystemExit("build checks failed:\n- " + "\n- ".join(missing))
    print(f"wrote {DIST} ({len(prepared)} tablets, base {config['basePath'] or 'relative'})")


if __name__ == "__main__":
    main()
