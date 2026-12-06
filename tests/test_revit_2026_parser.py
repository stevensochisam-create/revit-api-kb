"""Regression coverage for both SDK documentation layouts."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from lib_parse import TocEntry, iter_toc_types, parse_page


class Revit2026ParserTests(unittest.TestCase):
    def test_language_tabs_use_csharp_and_extract_namespace(self):
        page = """<div class="summary">A test summary.</div>
<strong>Namespace:</strong>&nbsp;<a href="namespace.htm">Autodesk.Revit.DB</a>
<strong>Assembly:</strong>&nbsp;RevitAPI (in RevitAPI.dll) Version: 26.0.4.0
<a onclick="ChangeTab('x','vb','1','2');return false;">VB</a>
<a onclick="ChangeTab('x','cs','2','2');return false;">C#</a>
<div id="x_code_Div1"><pre>Public Sub Example()</pre></div>
<div id="x_code_Div2"><pre>public void Example(<span class="parameter">id</span>)</pre></div>
"""
        result = parse_page(page)
        self.assertEqual(result["signature_cs"], "public void Example( id )")
        self.assertEqual(result["parameters"], ["id"])
        self.assertEqual(result["namespace"], "Autodesk.Revit.DB")
        self.assertEqual(result["api_version"], "26.0.4.0")

    def test_legacy_csharp_layout_still_works(self):
        result = parse_page('<b>Since:</b> 2024 <span codeLanguage="CSharp"><pre>public long Value</pre>')
        self.assertEqual(result["signature_cs"], "public long Value")
        self.assertEqual(result["since"], "2024")

    def test_namespace_suffix_optional_inside_namespaces_section(self):
        toc = [
            TocEntry(1, "Namespaces", "namespaces.htm"),
            TocEntry(2, "Autodesk.Revit.DB", "db.htm"),
            TocEntry(3, "ElementId Class", "id.htm"),
            TocEntry(2, "Autodesk.Revit.UI Namespace", "ui.htm"),
            TocEntry(3, "UIApplication Class", "app.htm"),
            TocEntry(1, "Other contents", "other.htm"),
            TocEntry(2, "Outside Class", "outside.htm"),
        ]
        self.assertEqual(list(iter_toc_types(toc)), [
            ("Autodesk.Revit.DB", "ElementId", "Class", "id.htm"),
            ("Autodesk.Revit.UI", "UIApplication", "Class", "app.htm"),
            ("", "Outside", "Class", "outside.htm"),
        ])


if __name__ == "__main__":
    unittest.main()
