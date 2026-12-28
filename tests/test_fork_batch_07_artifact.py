from pathlib import Path
import re
import unittest

ARTIFACT = Path(__file__).resolve().parents[1] / "batches" / "BATCH-07-FORKS-121-140.md"
EXPECTED = [
    "firecrawl", "flirextractor", "flutter", "flutter_login_ui", "framework",
    "free-nextjs-admin-dashboard", "free-programming-books", "free-programming-books-zh_CN",
    "freeCodeCamp", "freeradius-server", "gatherpress", "gauzy",
    "generative-ai-for-beginners", "genomic-read-matching", "gh-aw",
    "gh-aw-firewall", "gh-aw-mcpg", "gh-ost", "Ghost-Downloader-3", "git",
]

class ForkBatch07Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = ARTIFACT.read_text(encoding="utf-8")

    def test_exact_sequential_twenty(self):
        rows = re.findall(r"^\| (\d{3}) \| \[", self.text, re.MULTILINE)
        self.assertEqual(rows, [f"{n:03d}" for n in range(121, 141)])
        for name in EXPECTED:
            self.assertIn(f"`{name}`", self.text)

    def test_rights_and_readme_counts(self):
        self.assertIn("**18/20**", self.text)
        self.assertIn("**2/20 DEFERRED", self.text)
        self.assertIn("**13 MATCH / 7 DIFFER**", self.text)
        self.assertIn("flutter_login_ui", self.text)
        self.assertIn("genomic-read-matching", self.text)

    def test_parent_privacy_and_next_seed(self):
        self.assertIn("TRTT-LOOP-BOSS-CORE/pull/682", self.text)
        self.assertIn("Records 141–160", self.text)
        self.assertIn("No private repository name", self.text)
        self.assertIn("No upstream issue, PR", self.text)
        self.assertIn("Mother #682 remains OPEN / DRAFT / UNMERGED", self.text)

    def test_no_reuse_or_attribution_claim(self):
        self.assertIn("No code is approved for reuse", self.text)
        self.assertIn("20/20** lack a TRTT additions/modifications section", self.text)

if __name__ == "__main__":
    unittest.main()
