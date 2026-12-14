# revit-api-kb

Revit API signature + version-compatibility knowledge base, built for writing
Dynamo **CPython 3** / pyRevit code. Zero local corpus: everything is extracted
in GitHub Actions and published to GitHub Pages.

## Layout

```
SKILL.md                  query routing + code-generation rules
scripts/
  lib_parse.py            CHM hhc + member-page parser
  build_signature_db.py   sparse-clone → extract → api_<ver>.json + diff
  build_changes.py        scraped revitapidocs news markdown → changes_<ver>.json
  build_tbc_notes.py      The Building Coder → tbc_notes.json
  build_vault.py          → vault/ (Obsidian) + site/ (static search UI)
  query.py                local/remote CLI lookup
.github/workflows/build.yml   monthly + manual cloud build
data/                     committed build output (gitignored except JSON)
vault/                    Obsidian vault: Class/ Version/ Pitfall/ Note/ graph.canvas
site/                     static site (published to Pages)
references/               generate-dynamo + revit-api-code (upstream: Utopia5327, MIT)
```

## Data model

```
Class --has_member--> Method/Property --added_in/changed_in--> Revit version
Note (TBC snippet)      Pitfall (migration trap)
Migration guide (changes_2026.json): section → topic → paragraphs / bullets / tables
```

Member record keys: `t` type · `n` name · `k` kind · `sig` C# signature ·
`s` since-version · `p` parameters · `d` summary · `o` obsolete · `om` official obsolete message
(from `[ObsoleteAttribute("...")]`, includes the suggested replacement).

`changes_<ver>.json` is the structured "API Changes <ver>" page from revitapidocs.com
(deprecated → replacement tables, obsolete API removals, API additions), available for
2023 and 2026. The raw scrape lives next to it as `changes_<ver>.md`; regenerate the JSON
with `python scripts/build_changes.py --year 2026 --data-dir data` (the parser handles both
the 2026 bold/italic layout and the 2023 `#`/`##`/`###` heading layout).

## Sources

- `ADN-DevTech/revit-api-chms` (MIT) — Revit SDK API docs, decompiled HTML
- `revitapidocs.com/<ver>/news` — "API Changes <ver>" migration notes (scraped via Firecrawl)
- `jeremytammik/tbc` (MIT) — The Building Coder, 2081 posts (2008–2026)
- `Utopia5327/claude-plugin-for-revit-bim` (MIT) — 2 reference skills,
  re-pointed from IronPython 2.7 to CPython 3

## Setup

1. Push this directory as a **public** GitHub repo (Pages free tier requires it).
2. Settings → Pages → Source: **GitHub Actions**.
3. Actions → `build` → **Run workflow**.
4. Set `REVIT_API_KB_BASE=https://<owner>.github.io/revit-api-kb` in your shell
   so `query.py` resolves the remote data.

## Known limitations

- Revit 2026 uses the pinned ADN SDK CHM (RevitAPI 26.0.4.0), not a
  release-notes-only index. When building locally with `--fetch`, install
  `extract_chmLib` (Ubuntu package `libchm-bin`). The 2026 help does not
  supply member introduction dates; use version-specific lookups instead.
- TBC's own topic taxonomy (`toc-data.json`, 58 topics) is legacy 2013-era and
  contains no modern themes; filtering is title-keyword + body-grep instead.
- Title-keyword filtering misses posts that only mention a term in the body —
  Pagefind full-text search on the live site is the long-term fix.
