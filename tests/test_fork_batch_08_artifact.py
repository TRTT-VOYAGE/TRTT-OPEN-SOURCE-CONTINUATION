from pathlib import Path
import re
import unittest

ARTIFACT = Path(__file__).resolve().parents[1] / "batches" / "BATCH-08-FORKS-141-160.md"
EXPECTED = [
    "github-mcp-server", "github-readme-stats", "gitignore", "GNM", "googletest",
    "goonami-scanner", "gpui", "guava", "hallmark", "herb", "hermes-agent",
    "horologist", "HTMLpaper", "idurar-erp-crm", "immers", "impeccable",
    "infisical", "instagram-agent-skill", "intern-backend-practise", "InvoicePlane",
]

class ForkBatch08Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = ARTIFACT.read_text(encoding="utf-8")

    def test_exact_sequential_twenty(self):
        rows = re.findall(r"^\| (\d{3}) \| \[", self.text, re.MULTILINE)
        self.assertEqual(rows, [f"{n:03d}" for n in range(141, 161)])
        for name in EXPECTED:
            self.assertIn(f"`{name}`", self.text)

    def test_license_deferred_and_readme_counts(self):
        self.assertIn("**15/20**", self.text)
        self.assertIn("**5/20 DEFERRED", self.text)
        self.assertIn("**12 MATCH / 7 DIFFER / 1 UPSTREAM UNAVAILABLE**", self.text)

    def test_parent_privacy_and_next_seed(self):
        self.assertIn("TRTT-LOOP-BOSS-CORE/pull/682", self.text)
        self.assertIn("Records 161–180", self.text)
        self.assertIn("No private repository name", self.text)
        self.assertIn("No upstream issue, PR", self.text)
        self.assertIn("Mother #682 remains OPEN / DRAFT / UNMERGED", self.text)

    def test_no_reuse_or_attribution_claim(self):
        self.assertIn("No code is approved for reuse", self.text)
        self.assertIn("20/20** lack a TRTT additions/modifications section", self.text)

if __name__ == "__main__":
    unittest.main()
