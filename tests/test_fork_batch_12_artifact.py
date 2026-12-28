from pathlib import Path
import unittest

ARTIFACT = Path(__file__).resolve().parents[1] / "batches" / "BATCH-12-FORKS-221-240.md"
EXPECTED = [
    "opensre", "openvino", "openworker", "or-tools", "orca", "paperclip",
    "patchwork", "personal-management-system", "plannotator", "platform",
    "plugins", "pm-slop", "posthog-js", "practice-c", "practice-cpp",
    "practice-go", "practice-python", "Premium-blogger-templates",
    "pretender", "prettier",
]

class ForkBatch12Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = ARTIFACT.read_text(encoding="utf-8")

    def test_exact_registry_order_and_twenty(self):
        rows = [line for line in self.text.splitlines() if line.startswith("| ") and line.split("|")[1].strip().isdigit()]
        self.assertEqual([int(line.split("|")[1].strip()) for line in rows], list(range(221, 241)))
        actual_names = [line.split("|")[2].split("]")[0].split("`")[-1] for line in rows]
        self.assertEqual(actual_names, EXPECTED)

    def test_license_deferred_and_readme_counts(self):
        self.assertIn("**14/20**", self.text)
        self.assertIn("**6/20 DEFERRED", self.text)
        self.assertIn("**14 MATCH / 6 DIFFER**", self.text)

    def test_parent_privacy_and_next_seed(self):
        self.assertIn("TRTT-LOOP-BOSS-CORE/pull/682", self.text)
        self.assertIn("Records 241–260", self.text)
        self.assertIn("No private repository name", self.text)
        self.assertIn("No upstream issue, PR", self.text)
        self.assertIn("Mother #682 remains OPEN / DRAFT / UNMERGED", self.text)

    def test_no_reuse_and_deferred_names(self):
        self.assertIn("No code is approved for reuse", self.text)
        for name in ["plugins", "practice-c", "practice-cpp", "practice-go", "practice-python", "Premium-blogger-templates"]:
            self.assertIn(name, self.text)

if __name__ == "__main__":
    unittest.main()
