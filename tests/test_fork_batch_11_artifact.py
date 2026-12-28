from pathlib import Path
import re
import unittest

ARTIFACT = Path(__file__).resolve().parents[1] / "batches" / "BATCH-11-FORKS-201-220.md"
EXPECTED = [
    "models",
    "monica",
    "MoonTV",
    "n8n",
    "nanoclaw",
    "newspaper-bot-tg",
    "next.js",
    "NextChat",
    "nginx",
    "nocobase",
    "node",
    "octocat.github.io",
    "odoo",
    "ollama",
    "open-design",
    "openblocks",
    "openclaw",
    "opencode",
    "opencv",
    "OpenMausBot",
]

class ForkBatch11Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = ARTIFACT.read_text(encoding="utf-8")

    def test_exact_sequential_twenty(self):
        rows = re.findall(r"^\| (\d{3}) \| \[", self.text, re.MULTILINE)
        self.assertEqual(rows, [f"{n:03d}" for n in range(201, 221)])
        actual_names = re.findall(r"^\\| \\d{3} \\| \\[`([^`]+)`\\]", self.text, re.MULTILINE)
        self.assertEqual(actual_names, EXPECTED)

    def test_license_deferred_and_readme_counts(self):
        self.assertIn("**17/20**", self.text)
        self.assertIn("**5/20 DEFERRED", self.text)
        self.assertIn("**12 MATCH / 7 DIFFER / 1 UNAVAILABLE**", self.text)

    def test_parent_privacy_and_next_seed(self):
        self.assertIn("TRTT-LOOP-BOSS-CORE/pull/682", self.text)
        self.assertIn("Records 221–240", self.text)
        self.assertIn("No private repository name", self.text)
        self.assertIn("No upstream issue, PR", self.text)
        self.assertIn("Mother #682 remains OPEN / DRAFT / UNMERGED", self.text)

    def test_no_reuse_or_attribution_claim(self):
        self.assertIn("No code is approved for reuse", self.text)
        self.assertIn("**19/19** available fork READMEs lack", self.text)

if __name__ == "__main__":
    unittest.main()
