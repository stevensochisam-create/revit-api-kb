"""Tests for the API Changes <year> migration guides (revitapidocs scrape)."""
import json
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


class ParseChangesBoldLayoutTests(unittest.TestCase):
    """Revit 2026 layout: section lines under an icon, **bold** / _italic_ topics."""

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
        self.assertEqual(geometry["parent"], "Geometry API changes")
        self.assertEqual(geometry["level"], 3)
        self.assertEqual(geometry["bullets"], ["CurveIntersectResult", "CurveIntersectResult.Result"])
        self.assertEqual(geometry["tables"][0]["headers"], ["Deprecated member(s)", "Replacement member(s)"])
        self.assertIn("CurveIntersectionResultOption.Simple", geometry["tables"][0]["rows"][0][1])

        removed = payload["sections"][1]
        self.assertEqual(removed["topics"][0]["bullets"], ["Autodesk.Revit.DB.ElementId.IntegerValue"])
        self.assertEqual(payload["counts"]["sections"], 2)


class ParseChangesHeadingLayoutTests(unittest.TestCase):
    """Revit 2023 layout: # / ## / ### headings, tables without separator row."""

    SAMPLE = """---
title: API Changes 2023
source: https://example.test/2023/news
---

# Major changes and renovations to the Revit API

# API changes

## Replacement for Structural Analytical Model elements

### Analytical Model classes

| **Removed API** | **Replacement** |
| AnalyticalModel | AnalyticalElement |
| AnalyticalModelStick | AnalyticalMember |

## Obsolete API removal

### Classes

- Autodesk.Revit.UI.SetupEnergySimulationDialog

# API additions

## Schedule API additions

### Schedule heights on sheets

- ViewSchedule.GetScheduleHeightsOnSheet()
"""

    def test_heading_layout(self):
        payload = parse_changes(self.SAMPLE)
        self.assertEqual(payload["title"], "API Changes 2023")
        self.assertEqual(payload["version"], "2023")
        self.assertEqual(
            [s["title"] for s in payload["sections"]],
            ["API changes", "Obsolete API removal", "API additions"],
        )
        sub = next(
            t for t in payload["sections"][0]["topics"] if t["title"] == "Analytical Model classes"
        )
        self.assertEqual(sub["parent"], "Replacement for Structural Analytical Model elements")
        self.assertEqual(sub["tables"][0]["headers"], ["Removed API", "Replacement"])
        self.assertEqual(sub["tables"][0]["rows"][0], ["AnalyticalModel", "AnalyticalElement"])
        self.assertEqual(sub["tables"][0]["rows"][1], ["AnalyticalModelStick", "AnalyticalMember"])
        self.assertEqual(
            payload["sections"][1]["topics"][0]["bullets"],
            ["Autodesk.Revit.UI.SetupEnergySimulationDialog"],
        )
        self.assertEqual(payload["counts"]["tables"], 1)


class ChangesDataTests(unittest.TestCase):
    EXPECTED = {
        "2026": {
            "source": "https://www.revitapidocs.com/2026/news",
            "scraped": "2026-12-14",
            "min_topics": 80,
            "min_tables": 20,
            "min_bullets": 200,
        },
        "2023": {
            "source": "https://www.revitapidocs.com/2023/news",
            "scraped": "2026-12-15",
            "min_topics": 95,
            "min_tables": 10,
            "min_bullets": 200,
        },
    }

    @classmethod
    def setUpClass(cls):
        cls.payloads = {
            year: json.loads((DATA / f"changes_{year}.json").read_text(encoding="utf-8"))
            for year in cls.EXPECTED
        }
        cls.sections = {
            year: {s["title"]: s for s in payload["sections"]}
            for year, payload in cls.payloads.items()
        }

    def test_metadata_and_counts(self):
        for year, expected in self.EXPECTED.items():
            with self.subTest(year=year):
                data = self.payloads[year]
                self.assertEqual(data["version"], year)
                self.assertEqual(data["source"], expected["source"])
                self.assertEqual(data["scraped"], expected["scraped"])
                self.assertEqual(
                    list(self.sections[year]),
                    ["API changes", "Obsolete API removal", "API additions"],
                )
                counts = data["counts"]
                self.assertEqual(counts["sections"], 3)
                self.assertGreaterEqual(counts["topics"], expected["min_topics"])
                self.assertGreaterEqual(counts["tables"], expected["min_tables"])
                self.assertGreaterEqual(counts["bullets"], expected["min_bullets"])

    def _blob(self, year, section_title):
        return json.dumps(self.sections[year][section_title], ensure_ascii=False)

    def test_2026_deprecated_members_have_replacements(self):
        blob = self._blob("2026", "API changes")
        for needle in (
            "Curve.Intersect",
            "CurveIntersectResult",
            "RebarTerminationOrientation",
            "GenericZone.CreateSketchBased()",
        ):
            self.assertIn(needle, blob)

    def test_2026_obsolete_removals(self):
        blob = self._blob("2026", "Obsolete API removal")
        for member in (
            "Autodesk.Revit.DB.ElementId.IntegerValue",
            "Rebar.DistributionType",
            "Floor.SlabShapeEditor",
            "OptionalFunctionalityUtils.IsPDFImportAvailable()",
        ):
            self.assertIn(member, blob)

    def test_2026_api_additions(self):
        blob = self._blob("2026", "API additions")
        for member in (
            "Wall.GetAttachmentIds()",
            "Toposolid.CreateSubDivision(Document, ElementId, IList<CurveLoop>)",
            "Document.IsInEditMode()",
            "SolidUtils.ComputeIsTopologicallyClosed()",
        ):
            self.assertIn(member, blob)

    def test_2023_analytical_model_replacement(self):
        blob = self._blob("2023", "API changes")
        for needle in (
            "AnalyticalModelStick",
            "AnalyticalMember",
            "AnalyticalModelSurface",
            "AnalyticalPanel",
            "AnalyticalToPhysicalRelationManager.GetCounterpartsIds",
            "STLExportResolution",
            "ExportResolution",
            "GeometryInstance.GetSymbolGeometryId()",
        ):
            self.assertIn(needle, blob)

    def test_2023_obsolete_removals(self):
        blob = self._blob("2023", "Obsolete API removal")
        for member in (
            "Autodesk.Revit.UI.SetupEnergySimulationDialog",
            "AnalyticalToPhysicalRelationManager.UpdateRelation()",
            "Definition.ParameterType",
            "IndependentTag.TaggedLocalElementId",
            "ParameterType",
        ):
            self.assertIn(member, blob)

    def test_2023_api_additions(self):
        blob = self._blob("2023", "API additions")
        for member in (
            "ViewSchedule.GetScheduleHeightsOnSheet()",
            "ViewSchedule.Split(IList<double> segmentHeights)",
            "WorksetTable.DeleteWorkset()",
            "ElementId.Parse()",
            "ViewSheet.Duplicate(SheetDuplicateOption)",
            "SelectionChangedEventArgs.GetReferences()",
        ):
            self.assertIn(member, blob)


class ObsoleteMessageDataTests(unittest.TestCase):
    def test_obsolete_message_enriched_in_api_2026(self):
        db = json.loads((DATA / "api_2026.json").read_text(encoding="utf-8"))
        by_key = {(m["t"], m["n"]): m for m in db["members"]}
        zone = by_key[("Document", "NewZone")]
        self.assertTrue(zone.get("o"))
        self.assertIn("GenericZone", zone.get("om", ""))
        self.assertGreaterEqual(sum(1 for m in db["members"] if m.get("om")), 100)

    def test_obsolete_message_enriched_in_api_2023(self):
        db = json.loads((DATA / "api_2023.json").read_text(encoding="utf-8"))
        by_key = {(m["t"], m["n"]): m for m in db["members"]}
        margin = by_key[("PrintParameters", "UserDefinedMarginX")]
        self.assertIn("OriginOffsetX", margin.get("om", ""))
        self.assertGreaterEqual(sum(1 for m in db["members"] if m.get("om")), 18)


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

    def test_changes_search_2026(self):
        result = self.cli("changes", "2026", "Curve.Intersect")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("CurveIntersectResult", result.stdout)

    def test_changes_search_2023(self):
        result = self.cli("changes", "2023", "GetScheduleHeightsOnSheet")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("ViewSchedule.GetScheduleHeightsOnSheet()", result.stdout)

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
