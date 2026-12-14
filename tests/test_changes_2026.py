"""Tests for the Revit 2026 API-changes migration guide (revitapidocs scrape)."""
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from build_changes import parse_changes  # noqa: E402
from lib_parse import parse_page  # noqa: E402

DATA = ROOT / "data"
QUERY = ROOT / "scripts" / "query.py"


class ParseChangesTests(unittest.TestCase):
    SAMPLE = """---
source: https://example.test/news
scraped: 2026-01-02
---

# API Changes 2026

* * *

![](icon.png)
API changes

**Geometry API changes**

_Curve Intersection API_

Older overloads are deprecated:

| Deprecated member(s) | Replacement member(s) |
| --- | --- |
| Curve.Intersect (Curve otherCurve) | Curve.Intersect(Curve otherCurve, CurveIntersectionResultOption.Simple) |

- CurveIntersectResult
- CurveIntersectResult.Result

![](icon.png)
Obsolete API removal

_Properties_

- Autodesk.Revit.DB.ElementId.IntegerValue
"""

    def test_sections_topics_and_tables(self):
        payload = parse_changes(self.SAMPLE)
        self.assertEqual(payload["version"], "2026")
        self.assertEqual(payload["title"], "API Changes 2026")
        self.assertEqual(payload["source"], "https://example.test/news")
        self.assertEqual(
            [s["title"] for s in payload["sections"]],
            ["API changes", "Obsolete API removal"],
        )

        geometry = next(
            t for t in payload["sections"][0]["topics"] if t["title"] == "Curve Intersection API"
        )
        self.assertEqual(geometry["title"], "Curve Intersection API")
        self.assertEqual(geometry["parent"], "Geometry API changes")
        self.assertEqual(geometry["level"], 3)
        self.assertEqual(geometry["bullets"], ["CurveIntersectResult", "CurveIntersectResult.Result"])
        self.assertEqual(geometry["tables"][0]["headers"], ["Deprecated member(s)", "Replacement member(s)"])
        self.assertIn("CurveIntersectionResultOption.Simple", geometry["tables"][0]["rows"][0][1])

        removed = payload["sections"][1]
        self.assertEqual(removed["topics"][0]["bullets"], ["Autodesk.Revit.DB.ElementId.IntegerValue"])
        self.assertEqual(payload["counts"]["sections"], 2)


class ChangesDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((DATA / "changes_2026.json").read_text(encoding="utf-8"))
        cls.sections = {s["title"]: s for s in cls.data["sections"]}

    def test_metadata_and_counts(self):
        self.assertEqual(self.data["version"], "2026")
        self.assertEqual(self.data["source"], "https://www.revitapidocs.com/2026/news")
        self.assertEqual(self.data["scraped"], "2026-12-14")
        self.assertEqual(
            list(self.sections),
            ["API changes", "Obsolete API removal", "API additions"],
        )
        counts = self.data["counts"]
        self.assertEqual(counts["sections"], 3)
        self.assertGreaterEqual(counts["topics"], 80)
        self.assertGreaterEqual(counts["tables"], 20)
        self.assertGreaterEqual(counts["bullets"], 200)

    def _blob(self, section_title):
        return json.dumps(self.sections[section_title], ensure_ascii=False)

    def test_deprecated_curve_intersect_has_replacement(self):
        blob = self._blob("API changes")
        self.assertIn("Curve.Intersect", blob)
        self.assertIn("CurveIntersectResult", blob)
        self.assertIn("RebarTerminationOrientation", blob)
        self.assertIn("GenericZone.CreateSketchBased()", blob)

    def test_obsolete_removals(self):
        blob = self._blob("Obsolete API removal")
        for member in (
            "Autodesk.Revit.DB.ElementId.IntegerValue",
            "Rebar.DistributionType",
            "Floor.SlabShapeEditor",
            "OptionalFunctionalityUtils.IsPDFImportAvailable()",
        ):
            self.assertIn(member, blob)

    def test_api_additions(self):
        blob = self._blob("API additions")
        for member in (
            "Wall.GetAttachmentIds()",
            "Toposolid.CreateSubDivision(Document, ElementId, IList<CurveLoop>)",
            "Document.IsInEditMode()",
            "SolidUtils.ComputeIsTopologicallyClosed()",
        ):
            self.assertIn(member, blob)

    def test_obsolete_message_enriched_in_api_2026(self):
        db = json.loads((DATA / "api_2026.json").read_text(encoding="utf-8"))
        by_key = {(m["t"], m["n"]): m for m in db["members"]}
        zone = by_key[("Document", "NewZone")]
        self.assertTrue(zone.get("o"))
        self.assertIn("GenericZone", zone.get("om", ""))
        self.assertGreaterEqual(sum(1 for m in db["members"] if m.get("om")), 100)


class ObsoleteMessageParserTests(unittest.TestCase):
    def test_obsolete_attribute_message_is_extracted(self):
        page = (
            """<a onclick="ChangeTab('x','vb','1','2');return false;">VB</a>
<a onclick="ChangeTab('x','cs','2','2');return false;">C#</a>
<div id="x_code_Div1"><pre>Public Sub Foo()</pre></div>
<div id="x_code_Div2"><pre>[ObsoleteAttribute("This method is deprecated in Revit 2026. Please use Bar() instead.")] public void Foo()</pre></div>
"""
        )
        result = parse_page(page)
        self.assertTrue(result["obsolete"])
        self.assertEqual(
            result["obsolete_message"],
            "This method is deprecated in Revit 2026. Please use Bar() instead.",
        )


class ChangesQueryTests(unittest.TestCase):
    def cli(self, *args):
        return subprocess.run(
            [sys.executable, str(QUERY), "--source", "local", *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            cwd=str(ROOT),
            check=False,
        )

    def test_changes_search(self):
        result = self.cli("changes", "2026", "Curve.Intersect")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("CurveIntersectResult", result.stdout)

    def test_changes_section_filter(self):
        result = self.cli("changes", "2026", "--section", "Obsolete API removal")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Obsolete API removal", result.stdout)
        self.assertNotIn("API additions", result.stdout)

    def test_changes_unknown_keyword(self):
        result = self.cli("changes", "2026", "zzz-no-such-symbol")
        self.assertEqual(result.returncode, 2)
        self.assertIn("No API-change topic matching", result.stdout)


if __name__ == "__main__":
    unittest.main()
