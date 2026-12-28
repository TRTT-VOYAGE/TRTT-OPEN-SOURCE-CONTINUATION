from pathlib import Path
import re
import unittest

ARTIFACT = Path(__file__).resolve().parents[1] / "batches" / "BATCH-10-FORKS-181-200.md"
EXPECTED = [
    "LibreTV", "lightflow", "linkedom", "linux", "llm-usage-bar",
    "locally-uncensored", "lubanovic-python", "machine-learning",
    "machine-learning-for-software-engineers", "macro", "magnitude", "magpie",
    "mall", "markdown-core", "material-design-icons", "material-ui",
    "mermaid", "mermaid-v13", "minimind", "model-viewer",
]

class ForkBatch10Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = ARTIFACT.read_text(encoding="utf-8")

    def test_exact_sequential_twenty(self):
        rows = re.findall(r"^\| (\d{3}) \| \[", self.text, re.MULTILINE)
        self.assertEqual(rows, [f"{n:03d}" for n in range(181, 201)])
        for name in EXPECTED:
            self.assertIn(name, self.text)

    def test_license_deferred_and_readme_counts(self):
        self.assertIn("**16/20**", self.text)
        self.assertIn("**4/20 DEFERRED", self.text)
        self.assertIn("**10 MATCH / 10 DIFFER**", self.text)

    def test_parent_privacy_and_next_seed(self):
        self.assertIn("TRTT-LOOP-BOSS-CORE/pull/682", self.text)
        self.assertIn("Records 201–220", self.text)
        self.assertIn("No private repository name", self.text)
        self.assertIn("No upstream issue, PR", self.text)
        self.assertIn("Mother #682 remains OPEN / DRAFT / UNMERGED", self.text)

    def test_no_reuse_or_attribution_claim(self):
        self.assertIn("No code is approved for reuse", self.text)
        self.assertIn("20/20** lack a TRTT additions/modifications section", self.text)

if __name__ == "__main__":
    unittest.main()
