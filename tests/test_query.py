import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from importlib.util import module_from_spec, spec_from_file_location
from unittest.mock import patch


QUERY = Path(__file__).resolve().parents[1] / "scripts" / "query.py"


class QueryVersionTests(unittest.TestCase):
    def setUp(self):
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        root = Path(workspace.name)
        self.script = root / "scripts" / "query.py"
        self.script.parent.mkdir()
        shutil.copyfile(QUERY, self.script)
        self.data = root / "data"
        self.data.mkdir()
        self.write_db("2024")

    def write_db(self, filename_version, actual_version=None):
        data = {
            "version": actual_version or filename_version,
            "types": {"Autodesk.Revit.DB.ElementId": {"kind": "Class"}},
            "members": [{"t": "ElementId", "n": "Value", "k": "Property"}],
        }
        (self.data / f"api_{filename_version}.json").write_text(
            json.dumps(data), encoding="utf-8"
        )

    def cli(self, *args):
        return subprocess.run(
            [sys.executable, str(self.script), "--source", "local", *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
            check=False,
        )

    def test_explicit_missing_version_does_not_fall_back(self):
        for command, pattern in (("member", "Value"), ("type", "ElementId")):
            with self.subTest(command=command):
                result = self.cli(command, pattern, "--version", "2026")
                self.assertEqual(result.returncode, 1)
                self.assertIn("Revit 2026", result.stderr)
                self.assertIn("no other version was used", result.stderr)
                self.assertEqual(result.stdout, "")

    def test_explicit_existing_version_is_reported(self):
        self.write_db("2023")
        for command, pattern in (("member", "Value"), ("type", "ElementId")):
            for args in (
                ("--version", "2023", command, pattern),
                (command, pattern, "--version", "2023"),
            ):
                with self.subTest(args=args):
                    result = self.cli(*args)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertIn("Revit 2023", result.stdout)
                    self.assertNotIn("Revit 2024", result.stdout)

    def test_unversioned_queries_retain_default(self):
        for command, pattern in (("member", "Value"), ("type", "ElementId")):
            with self.subTest(command=command):
                result = self.cli(command, pattern)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("Revit 2024", result.stdout)

    def test_unversioned_queries_fall_back_if_default_is_missing(self):
        (self.data / "api_2024.json").unlink()
        self.write_db("2023")
        result = self.cli("type", "ElementId")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Revit 2023", result.stdout)

    def test_mislabeled_database_is_rejected(self):
        self.write_db("2026", "2024")
        result = self.cli("type", "ElementId", "--version", "2026")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Revit 2026", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_present_database_without_matching_member_exits_two(self):
        result = self.cli("member", "NoSuchMember", "--version", "2024")
        self.assertEqual(result.returncode, 2)
        self.assertIn("No member matching", result.stdout)

    def test_empty_version_does_not_trigger_default(self):
        result = self.cli("type", "ElementId", "--version", "")
        self.assertEqual(result.returncode, 2)
        self.assertIn("four-digit Revit version", result.stderr)

    def test_auto_checks_same_version_remotely_if_local_copy_is_mislabeled(self):
        self.write_db("2026", "2024")
        spec = spec_from_file_location("revit_api_query", self.script)
        query = module_from_spec(spec)
        spec.loader.exec_module(query)
        base = "https://example.com/revit-api-kb"
        db = {"version": "2026"}
        with patch.object(query, "_remote", return_value=db) as remote:
            self.assertEqual(query.resolve_version("auto", base, "2026"), db)
            remote.assert_called_once_with(f"{base}/api_2026.json")

    def test_remote_never_requests_another_version(self):
        spec = spec_from_file_location("revit_api_query", self.script)
        query = module_from_spec(spec)
        spec.loader.exec_module(query)
        base = "https://example.com/revit-api-kb"
        with patch.object(query, "_remote", return_value=None) as remote:
            self.assertIsNone(query.resolve_version("remote", base, "2025"))
            remote.assert_called_once_with(f"{base}/api_2025.json")


if __name__ == "__main__":
    unittest.main()
