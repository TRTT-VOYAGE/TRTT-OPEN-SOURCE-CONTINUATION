from pathlib import Path
import unittest

ARTIFACT = Path(__file__).resolve().parents[1] / "batches" / "BATCH-14-FORKS-261-280.md"
EXPECTED = [
    "santa-tracker-web", "scientist", "scikit-learn", "Scrapling", "ScrewFast",
    "security-audit-skill", "seeder", "sentiment-classifier-service", "sherlock",
    "simple-java-maven-app", "skills", "SmartThingsPublic", "solid_cable",
    "SoulPlayer", "spark", "spring-boot", "spring-framework",
    "spring-petclinic", "stable-diffusion-webui", "startbootstrap-agency",
]

class ForkBatch14Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = ARTIFACT.read_text(encoding="utf-8")

    def test_exact_registry_order_and_twenty(self):
        rows = [line for line in self.text.splitlines() if line.startswith("| ") and line.split("|")[1].strip().isdigit()]
        self.assertEqual([int(line.split("|")[1].strip()) for line in rows], list(range(261, 281)))
        actual_names = [line.split("|")[2].split("`")[1] for line in rows]
        self.assertEqual(actual_names, EXPECTED)

    def test_license_deferred_and_readme_counts(self):
        self.assertIn("**14/20**", self.text)
        self.assertIn("**1/20**", self.text)
        self.assertIn("**5/20 DEFERRED", self.text)
        self.assertIn("**13 MATCH / 6 DIFFER / 1 UNAVAILABLE**", self.text)

    def test_parent_privacy_and_next_seed(self):
        self.assertIn("TRTT-LOOP-BOSS-CORE/pull/682", self.text)
        self.assertIn("Records 281–300", self.text)
        self.assertIn("No private repository name", self.text)
        self.assertIn("No upstream issue, PR", self.text)
        self.assertIn("Mother #682 remains OPEN / DRAFT / UNMERGED", self.text)

    def test_no_reuse_and_deferred_names(self):
        self.assertIn("No code is approved for reuse", self.text)
        for name in ["seeder", "sentiment-classifier-service", "skills", "SmartThingsPublic", "spark"]:
            self.assertIn(name, self.text)

if __name__ == "__main__":
    unittest.main()
