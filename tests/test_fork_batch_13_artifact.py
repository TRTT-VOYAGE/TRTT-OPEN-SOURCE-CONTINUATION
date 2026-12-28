from pathlib import Path
import unittest

ARTIFACT = Path(__file__).resolve().parents[1] / "batches" / "BATCH-13-FORKS-241-260.md"
EXPECTED = [
    "ProgrammingAssignment2", "project-based-learning",
    "prompt-eng-interactive-tutorial", "proot-distro", "public-apis", "pwt",
    "Python", "Python-100-Days", "pytorch", "qmk_firmware", "rails",
    "rails-jsdom", "rea", "react", "reactionview", "register",
    "remark-mermaid-dataurl", "RepData_PeerAssessment1", "roundhouse",
    "saas-starter",
]

class ForkBatch13Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = ARTIFACT.read_text(encoding="utf-8")

    def test_exact_registry_order_and_twenty(self):
        rows = [line for line in self.text.splitlines() if line.startswith("| ") and line.split("|")[1].strip().isdigit()]
        self.assertEqual([int(line.split("|")[1].strip()) for line in rows], list(range(241, 261)))
        actual_names = [line.split("|")[2].split("`")[1] for line in rows]
        self.assertEqual(actual_names, EXPECTED)

    def test_license_deferred_and_readme_counts(self):
        self.assertIn("**15/20**", self.text)
        self.assertIn("**5/20 DEFERRED", self.text)
        self.assertIn("**11 MATCH / 9 DIFFER**", self.text)

    def test_parent_privacy_and_next_seed(self):
        self.assertIn("TRTT-LOOP-BOSS-CORE/pull/682", self.text)
        self.assertIn("Records 261–280", self.text)
        self.assertIn("No private repository name", self.text)
        self.assertIn("No upstream issue, PR", self.text)
        self.assertIn("Mother #682 remains OPEN / DRAFT / UNMERGED", self.text)

    def test_no_reuse_and_deferred_names(self):
        self.assertIn("No code is approved for reuse", self.text)
        for name in ["ProgrammingAssignment2", "prompt-eng-interactive-tutorial", "Python-100-Days", "pytorch", "RepData_PeerAssessment1"]:
            self.assertIn(name, self.text)

if __name__ == "__main__":
    unittest.main()
