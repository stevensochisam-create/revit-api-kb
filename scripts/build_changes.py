#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_changes.py — Structure the scraped revitapidocs "API Changes <year>"
page into a JSON migration guide.

Input : data/changes_<year>.md    firecrawl_scrape markdown (YAML front-matter
                                  header + `# API Changes <year>` body)
Output: data/changes_<year>.json  sections -> topics -> paragraphs / bullets / tables

Usage:
    python scripts/build_changes.py --year 2026 --data-dir data
"""

from __future__ import annotations

import argparse
import json
import logging
import os
import re
from typing import Dict, List, Optional

LOG = logging.getLogger("build_changes")

_ESCAPE_RE = re.compile(r"\\([\\`*_{}\[\]()#+\-.!|<>])")
_BOLD_RE = re.compile(r"^\*\*(.+?)\*\*$")
_ITALIC_RE = re.compile(r"^_(.+?)_$")
_BULLET_RE = re.compile(r"^[-*]\s+(.*)$")
_TABLE_SEP_RE = re.compile(r"^\|[\s\-:|]+\|$")
_IMAGE_RE = re.compile(r"^!\[[^\]]*\]\([^)]*\)$")


def _clean(text: str) -> str:
    """Unescape markdown escapes and normalise non-breaking spaces."""
    text = text.replace("\xa0", " ")
    return _ESCAPE_RE.sub(r"\1", text).strip()


def _split_front_matter(text: str) -> Dict[str, str]:
    meta: Dict[str, str] = {}
    if not text.startswith("---"):
        return meta
    lines = text.split("\n")
    end = None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            end = index
            break
    if end is None:
        return meta
    for line in lines[1:end]:
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip()] = value.strip()
    return meta


def _strip_front_matter(text: str) -> str:
    if not text.startswith("---"):
        return text
    lines = text.split("\n")
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            return "\n".join(lines[index + 1:])
    return text


def _split_table_row(line: str) -> List[str]:
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|"):
        body = body[:-1]
    cells = [_clean(cell).replace("<br>", "\n") for cell in body.split("|")]
    return [re.sub(r"[ \t]*\n[ \t]*", "\n", cell) for cell in cells]


def _new_topic(title: str, level: int, parent: str) -> dict:
    return {
        "title": title,
        "parent": parent,
        "level": level,
        "paragraphs": [],
        "bullets": [],
        "tables": [],
    }


def parse_changes(markdown: str) -> dict:
    """Parse the revitapidocs news markdown into sections/topics."""
    meta = _split_front_matter(markdown)
    body = _strip_front_matter(markdown)
    raw_lines = [line.rstrip() for line in body.split("\n")]

    # Drop the ad footer and image-only decoration lines.
    lines: List[str] = []
    for line in raw_lines:
        if "ArchiLabs Desktop" in line:
            break
        stripped = line.strip()
        lines.append(line)

    title = ""
    sections: List[dict] = []
    section: Optional[dict] = None
    topic: Optional[dict] = None
    parent_title = ""
    prev_was_image = False
    index = 0

    def ensure_section() -> dict:
        nonlocal section, topic, parent_title
        if section is None:
            section = {"title": "", "intro": [], "topics": []}
            sections.append(section)
            topic = None
            parent_title = ""
        return section

    def ensure_topic(level: int = 0) -> dict:
        nonlocal topic
        ensure_section()
        if topic is None:
            topic = _new_topic("", level, parent_title if level != 2 else "")
            section["topics"].append(topic)
        return topic

    while index < len(lines):
        raw = lines[index]
        stripped = raw.strip()
        index += 1

        if not stripped:
            prev_was_image = False
            continue
        if _IMAGE_RE.match(stripped):
            prev_was_image = True
            continue
        if stripped == "* * *":
            prev_was_image = False
            continue
        if stripped.startswith("#### "):
            title = stripped[5:].strip()
            prev_was_image = False
            continue
        if stripped.startswith("# "):
            title = title or stripped[2:].strip()
            prev_was_image = False
            continue

        # Section heading: a plain-text line directly under a section icon.
        if (
            prev_was_image
            and not stripped.startswith(("|", "-", "*", "_"))
            and not _BOLD_RE.match(stripped)
        ):
            section = {"title": _clean(stripped), "intro": [], "topics": []}
            sections.append(section)
            topic = None
            parent_title = ""
            prev_was_image = False
            continue
        prev_was_image = False

        # Tables: consecutive `| ... |` lines.
        if stripped.startswith("|"):
            table_lines = [stripped]
            while index < len(lines) and lines[index].strip().startswith("|"):
                table_lines.append(lines[index].strip())
                index += 1
            if len(table_lines) < 2 or not _TABLE_SEP_RE.match(table_lines[1]):
                continue
            headers = _split_table_row(table_lines[0])
            rows = [_split_table_row(row) for row in table_lines[2:]]
            if not any(cell for cell in headers):
                # Layout table (e.g. the page subtitle "# Major changes ...").
                if rows and rows[0] and rows[0][0].startswith("# "):
                    title = title or rows[0][0][2:].strip()
                continue
            ensure_topic()["tables"].append({"headers": headers, "rows": rows})
            continue

        bold = _BOLD_RE.match(stripped)
        if bold:
            parent_title = _clean(bold.group(1))
            topic = _new_topic(parent_title, 2, "")
            ensure_section()["topics"].append(topic)
            continue

        italic = _ITALIC_RE.match(stripped)
        if italic and len(stripped) > 2:
            topic = _new_topic(_clean(italic.group(1)), 3, parent_title)
            ensure_section()["topics"].append(topic)
            continue

        bullet = _BULLET_RE.match(stripped)
        if bullet:
            ensure_topic()["bullets"].append(_clean(bullet.group(1)))
            continue

        text = _clean(stripped)
        if topic is None and section is not None:
            section["intro"].append(text)
        else:
            ensure_topic()["paragraphs"].append(text)

    # Drop empty intro topics and compute counts.
    total_topics = 0
    total_tables = 0
    total_rows = 0
    total_bullets = 0
    for sec in sections:
        cleaned_topics = []
        for item in sec["topics"]:
            if not (item["title"] or item["paragraphs"] or item["bullets"] or item["tables"]):
                continue
            cleaned_topics.append(item)
            total_topics += 1
            total_tables += len(item["tables"])
            total_rows += sum(len(t["rows"]) for t in item["tables"])
            total_bullets += len(item["bullets"])
        sec["topics"] = cleaned_topics

    year = ""
    match = re.search(r"(\d{4})", title)
    if match:
        year = match.group(1)

    return {
        "version": year or meta.get("version", ""),
        "title": title,
        "source": meta.get("source", ""),
        "scraped": meta.get("scraped", ""),
        "scrape_id": meta.get("scrape_id", ""),
        "counts": {
            "sections": len(sections),
            "topics": total_topics,
            "tables": total_tables,
            "table_rows": total_rows,
            "bullets": total_bullets,
        },
        "sections": sections,
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--year", default="2026")
    parser.add_argument("--data-dir", default="data")
    parser.add_argument("-v", "--verbose", action="store_true")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO,
                        format="%(levelname)s %(message)s")

    src = os.path.join(args.data_dir, f"changes_{args.year}.md")
    dst = os.path.join(args.data_dir, f"changes_{args.year}.json")
    with open(src, "r", encoding="utf-8") as fh:
        payload = parse_changes(fh.read())
    payload["version"] = payload["version"] or args.year
    with open(dst, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    LOG.info("wrote %s %s", dst, payload["counts"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
