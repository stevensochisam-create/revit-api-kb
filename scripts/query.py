#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""query.py — Look up Revit API signatures and version differences.

Data lives in the cloud (GitHub Pages) by default; a local `data/` cache is
used when present so offline lookups still work.

Usage
-----
    # find members by name (case-insensitive substring)
    python scripts/query.py member CopyModel
    python scripts/query.py member "GetAnalytical" --kind Method --since 2021

    # describe a type using only the specified Revit version
    python scripts/query.py type Wall --version 2024

    # what changed between two versions
    python scripts/query.py diff 2023 2024 --only added

    # official "API Changes <year>" migration notes (deprecated -> replacement)
    python scripts/query.py changes 2026
    python scripts/query.py changes 2026 Rebar
    python scripts/query.py changes 2026 --section "Obsolete API removal"

    # force remote / local, override the remote base URL
    python scripts/query.py member ForgeTypeId --source remote
    python scripts/query.py member ForgeTypeId --base https://<user>.github.io/revit-api-kb

Exit codes: 0 found, 1 fatal, 2 nothing found.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import textwrap
from typing import Dict, List, Optional
from urllib.request import Request, urlopen

DEFAULT_BASE = "https://github.com"  # overridden via --base or REVIT_API_KB_BASE
USER_AGENT = "revit-api-kb/1.0"

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(SCRIPT_DIR)
DEFAULT_DATA_DIR = os.path.join(SKILL_DIR, "data")


# --------------------------------------------------------------------------
# Loading
# --------------------------------------------------------------------------


def _local(path: str) -> Optional[dict]:
    if os.path.isfile(path):
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    return None


def _remote(url: str, timeout: int = 60) -> Optional[dict]:
    req = Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except Exception as exc:  # noqa: BLE001
        print(f"[warn] remote fetch failed: {exc}", file=sys.stderr)
        return None


def load(name: str, source: str, base: str) -> Optional[dict]:
    """Load `name` (e.g. api_2024.json) from local cache or the remote site."""
    if source in ("auto", "local"):
        data = _local(os.path.join(DEFAULT_DATA_DIR, name))
        if data:
            return data
        if source == "local":
            return None
    if source in ("auto", "remote"):
        url = f"{base.rstrip('/')}/{name}"
        return _remote(url)
    return None


def resolve_version(source: str, base: str, requested: Optional[str] = None) -> Optional[dict]:
    if requested is not None:
        # In auto mode a stale/mislabeled cache must not hide a valid remote copy.
        sources = ("local", "remote") if source == "auto" else (source,)
        for selected_source in sources:
            data = load(f"api_{requested}.json", selected_source, base)
            if data and str(data.get("version")) == requested:
                return data
        return None

    for candidate in ("2024", "2023", "2025"):
        data = load(f"api_{candidate}.json", source, base)
        if data:
            return data
    return None


def query_database(args: argparse.Namespace) -> Optional[dict]:
    db = resolve_version(args.source, args.base, args.version)
    if not db:
        if args.version is None:
            message = "no signature database available (try --source remote --base <url>)"
        else:
            message = (
                f"no matching signature database for Revit {args.version} "
                f"(--source {args.source}); no other version was used"
            )
        print(f"FATAL: {message}", file=sys.stderr)
    return db


# --------------------------------------------------------------------------
# Commands
# --------------------------------------------------------------------------


def cmd_member(args: argparse.Namespace) -> int:
    db = query_database(args)
    if not db:
        return 1

    needle = args.pattern.lower()
    hits: List[dict] = []
    for member in db.get("members", []):
        if needle not in member.get("n", "").lower():
            continue
        if args.kind and member.get("k") != args.kind:
            continue
        if args.since and str(member.get("s", "")) < args.since:
            continue
        if args.type and args.type.lower() not in str(member.get("t", "")).lower():
            continue
        hits.append(member)
        if len(hits) >= args.limit:
            break

    if not hits:
        print(f"No member matching {args.pattern!r}")
        return 2

    print(f"Revit {db.get('version')} — {len(hits)} match(es)\n")
    for member in hits:
        header = f"{member['t']}.{member['n']}  [{member['k']}]"
        if member.get("s"):
            header += f"  since {member['s']}"
        if member.get("o"):
            header += "  [OBSOLETE]"
        print(header)
        if member.get("sig"):
            print(textwrap.fill(member["sig"], 96, initial_indent="    ", subsequent_indent="        "))
        if member.get("om"):
            print(textwrap.fill("[obsolete] " + member["om"], 96, initial_indent="    ", subsequent_indent="        "))
        if member.get("d") and args.desc:
            print(textwrap.fill(member["d"], 96, initial_indent="    ", subsequent_indent="    "))
        print()
    return 0


def cmd_type(args: argparse.Namespace) -> int:
    db = query_database(args)
    if not db:
        return 1

    needle = args.pattern.lower()
    fq = [k for k in db.get("types", {}) if needle in k.lower()]
    if not fq:
        print(f"No type matching {args.pattern!r}")
        return 2

    print(f"Revit {db.get('version')} — {len(fq[:args.limit])} type match(es)\n")
    for name in fq[: args.limit]:
        members = [
            m
            for m in db.get("members", [])
            if m.get("t", "") == name.rsplit(".", 1)[-1]
        ]
        print(f"{name}  [{db['types'][name].get('kind','')}]  {len(members)} members")
        for member in sorted(members, key=lambda m: (m.get("k", ""), m.get("n", "")))[
            : args.member_limit
        ]:
            since = f" since {member['s']}" if member.get("s") else ""
            print(f"  [{member['k']}]{since}  {member['n']}")
            if member.get("sig"):
                print(textwrap.fill(member["sig"], 96, initial_indent="      ", subsequent_indent="          "))
        print()
    return 0


def cmd_diff(args: argparse.Namespace) -> int:
    name = f"diff_{args.older}_{args.newer}.json"
    diff = load(name, args.source, args.base)
    if not diff:
        print(f"FATAL: {name} not found locally or remotely")
        return 1

    counts = diff.get("counts", {})
    print(f"Revit {diff.get('from')} -> {diff.get('to')}")
    for key, value in counts.items():
        print(f"  {key}: {value}")

    if args.only in ("", "added"):
        print("\n--- types added ---")
        for item in diff.get("types_added", [])[: args.limit]:
            print("  " + item)
        print("\n--- members added ---")
        for item in diff.get("members_added", [])[: args.limit]:
            print("  " + item)

    if args.only in ("", "removed"):
        print("\n--- types removed ---")
        for item in diff.get("types_removed", [])[: args.limit]:
            print("  " + item)
        print("\n--- members removed ---")
        for item in diff.get("members_removed", [])[: args.limit]:
            print("  " + item)

    if args.only in ("", "changed"):
        print("\n--- signature changes ---")
        for item in diff.get("members_changed", [])[: args.limit]:
            print(f"  {item['key']}")
            print(f"    - {item['old_sig']}")
            print(f"    + {item['new_sig']}")
    return 0


def cmd_stats(args: argparse.Namespace) -> int:
    for version in args.versions:
        db = load(f"api_{version}.json", args.source, args.base)
        if not db:
            print(f"{version}: unavailable")
            continue
        counts = db.get("counts", {})
        print(
            f"{version}: types={counts.get('types',0)} "
            f"members={counts.get('members',0)} pages={counts.get('pages',0)}"
        )
    return 0


def _topic_lines(topic: dict) -> List[str]:
    lines: List[str] = []
    title = topic.get("title") or "(intro)"
    parent = topic.get("parent") or ""
    header = f"[{parent}] {title}" if parent and parent != title else title
    lines.append(header)
    for para in topic.get("paragraphs", [])[:12]:
        lines.append(textwrap.fill(para, 96, initial_indent="    ", subsequent_indent="    "))
    for bullet in topic.get("bullets", [])[:40]:
        lines.append(textwrap.fill("- " + bullet, 96, initial_indent="    ", subsequent_indent="      "))
    for table in topic.get("tables", []):
        headers = table.get("headers", [])
        if headers:
            lines.append("    " + " | ".join(headers))
        for row in table.get("rows", [])[:40]:
            lines.append("    " + " | ".join(cell.replace("\n", " / ") for cell in row))
    return lines


def cmd_changes(args: argparse.Namespace) -> int:
    name = f"changes_{args.change_version}.json"
    data = load(name, args.source, args.base)
    if not data:
        print(f"FATAL: {name} not found locally or remotely", file=sys.stderr)
        return 1

    counts = data.get("counts", {})
    print(f"Revit {data.get('version')} — {data.get('title', 'API changes')}")
    if data.get("source"):
        print(f"  source: {data['source']}  scraped: {data.get('scraped', '')}")
    print(
        "  sections={sections} topics={topics} tables={tables} bullets={bullets}".format(
            **{k: counts.get(k, 0) for k in ("sections", "topics", "tables", "bullets")}
        )
    )

    needle = (args.pattern or "").lower()
    section_filter = (args.section or "").lower()
    hits = 0
    for section in data.get("sections", []):
        sec_title = section.get("title", "")
        if section_filter and section_filter not in sec_title.lower():
            continue
        topics = section.get("topics", [])
        if needle:
            topics = [
                t for t in topics
                if needle in json.dumps(t, ensure_ascii=False).lower()
            ]
            if not topics:
                continue
        print(f"\n## {sec_title or '(untitled)'}")
        for intro in section.get("intro", [])[:6]:
            print(textwrap.fill(intro, 96, initial_indent="  ", subsequent_indent="  "))
        for topic in topics:
            if hits >= args.limit:
                print(f"  ... (limit {args.limit} reached)")
                return 0
            if needle:
                print()
                for line in _topic_lines(topic):
                    print(line if line.startswith((" ", "[")) else "  " + line)
                hits += 1
            else:
                parent = topic.get("parent") or ""
                indent = "    " if topic.get("level") == 3 and parent else "  "
                suffix = f"  ({parent})" if parent else ""
                print(f"{indent}- {topic.get('title') or '(intro)'}{suffix}")
                hits += 1
    if needle and not hits:
        print(f"\nNo API-change topic matching {args.pattern!r}")
        return 2
    return 0


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------


def revit_version(value: str) -> str:
    if len(value) != 4 or not value.isascii() or not value.isdigit():
        raise argparse.ArgumentTypeError("expected a four-digit Revit version, e.g. 2024")
    return value


def main(argv: Optional[List[str]] = None) -> int:
    # `common` uses SUPPRESS so the global flags work BOTH before and after the
    # subcommand (`query.py --source local member X` and `query.py member X --source local`).
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--source", choices=["auto", "local", "remote"], default=argparse.SUPPRESS)
    common.add_argument("--base", default=argparse.SUPPRESS,
                        help="remote base URL serving api_*.json / diff_*.json")
    common.add_argument("--version", type=revit_version, default=argparse.SUPPRESS,
                        help="require this Revit version for member/type lookups")
    common.add_argument("--limit", type=int, default=argparse.SUPPRESS)

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", choices=["auto", "local", "remote"],
                        default=os.environ.get("REVIT_API_KB_SOURCE", "auto"))
    parser.add_argument(
        "--base",
        default=os.environ.get("REVIT_API_KB_BASE", DEFAULT_BASE),
        help="remote base URL serving api_*.json / diff_*.json",
    )
    parser.add_argument("--version", type=revit_version,
                        help="require this Revit version for member/type lookups")
    parser.add_argument("--limit", type=int, default=40)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_member = sub.add_parser("member", help="search members by name", parents=[common])
    p_member.add_argument("pattern")
    p_member.add_argument("--kind", default="", choices=["", "Method", "Property", "Constructor", "Event", "Field"])
    p_member.add_argument("--since", default="", help="only members introduced >= version, e.g. 2021")
    p_member.add_argument("--type", default="", help="restrict to a containing type")
    p_member.add_argument("--desc", action="store_true", help="print the summary text")
    p_member.set_defaults(func=cmd_member)

    p_type = sub.add_parser("type", help="describe a type and list its members", parents=[common])
    p_type.add_argument("pattern")
    p_type.add_argument("--member-limit", type=int, default=60)
    p_type.set_defaults(func=cmd_type)

    p_diff = sub.add_parser("diff", help="version differences", parents=[common])
    p_diff.add_argument("older", nargs="?", default="2023")
    p_diff.add_argument("newer", nargs="?", default="2024")
    p_diff.add_argument("--only", default="", choices=["", "added", "removed", "changed"])
    p_diff.set_defaults(func=cmd_diff)

    p_stats = sub.add_parser("stats", help="database sizes", parents=[common])
    p_stats.add_argument("versions", nargs="*", default=["2023", "2024"])
    p_stats.set_defaults(func=cmd_stats)

    p_changes = sub.add_parser(
        "changes", help="official API Changes <year> migration notes", parents=[common]
    )
    p_changes.add_argument("change_version", metavar="VERSION", type=revit_version)
    p_changes.add_argument("pattern", nargs="?", default="",
                           help="filter topics / tables by keyword")
    p_changes.add_argument("--section", default="",
                           help='restrict to a section, e.g. "Obsolete API removal"')
    p_changes.set_defaults(func=cmd_changes)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
