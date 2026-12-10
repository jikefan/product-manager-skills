"""Regression checks for installation-breaking package errors, not LLM quality."""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate import validate_repository  # noqa: E402


class PackageValidationTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.repo = Path(self.directory.name) / "package"
        shutil.copytree(ROOT, self.repo, ignore=shutil.ignore_patterns(".git", ".venv", "__pycache__"))

    def test_package_is_installable_and_self_contained(self):
        self.assertEqual(
            {p.parent.name for p in (self.repo / "skills").glob("*/SKILL.md")},
            {"prd-discovery", "prd-review", "pr-review"},
        )
        self.assertEqual(validate_repository(self.repo), [])

    def test_missing_skill_reference_is_rejected(self):
        (self.repo / "skills/prd-discovery/references/product-options.md").unlink()
        self.assertTrue(any("missing reference" in e for e in validate_repository(self.repo)))

    def test_host_version_drift_is_rejected(self):
        path = self.repo / ".claude-plugin/plugin.json"
        value = json.loads(path.read_text())
        value["version"] = "99.0.0"
        path.write_text(json.dumps(value))
        self.assertTrue(any("differs from canonical" in e for e in validate_repository(self.repo)))

    def test_skill_cannot_depend_on_files_outside_its_folder(self):
        for skill_name in ("prd-discovery", "pr-review"):
            with self.subTest(skill=skill_name):
                repo = Path(self.directory.name) / f"outside-{skill_name}"
                shutil.copytree(self.repo, repo)
                path = repo / f"skills/{skill_name}/SKILL.md"
                with path.open("a", encoding="utf-8") as stream:
                    stream.write("\n[Outside](../../plugin.json)\n")
                self.assertTrue(any("not self-contained" in e for e in validate_repository(repo)))

    def test_pr_review_rejects_private_paths(self):
        path = self.repo / "skills/pr-review/SKILL.md"
        private_sample = "/" + "Users" + "/demo/private-repo"
        with path.open("a", encoding="utf-8") as stream:
            stream.write(f"\n{private_sample}\n")
        self.assertTrue(any("possible private path" in e for e in validate_repository(self.repo)))


if __name__ == "__main__":
    unittest.main()
