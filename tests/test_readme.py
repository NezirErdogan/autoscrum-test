"""Checks that the README stays complete. GitHub Actions runs these on every push."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = (ROOT / "README.md").read_text(encoding="utf-8")


class ReadmeTest(unittest.TestCase):
    def test_starts_with_a_title(self) -> None:
        self.assertTrue(README.startswith("# "), "The README must start with a '# ' title.")

    def test_has_the_required_sections(self) -> None:
        sections = re.findall(r"^## (.+)$", README, re.MULTILINE)
        for name in ("About", "Team", "Rules"):
            self.assertIn(name, sections, f"The '## {name}' section is missing.")

    def test_has_no_unfinished_notes(self) -> None:
        self.assertNotIn("TODO", README, "Finish or remove the TODO notes.")

    def test_local_links_work(self) -> None:
        for target in re.findall(r"\]\((?!https?://|mailto:|#)([^)#]+)", README):
            self.assertTrue((ROOT / target).exists(), f"The link to '{target}' is broken.")


if __name__ == "__main__":
    unittest.main()
