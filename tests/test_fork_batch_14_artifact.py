from pathlib import Path
import unittest

ARTIFACT = Path(__file__).resolve().parents[1] / "batches" / "BATCH-14-FORKS-261-276.md"
EXPECTED = [
    "santa-tracker-web", "scientist", "scikit-learn", "Scrapling", "ScrewFast",
    "security-audit-skill", "seeder", "sentiment-classifier-service", "sherlock",
    "simple-java-maven-app", "skills", "SmartThingsPublic", "solid_cable",
    "SoulPlayer", "spark", "spring-boot",
    "santa-tracker-web", "scientist", "scikit-learn", "Scrapling",
    "ScrewFast", "security-audit-skill", "seeder",
    "sentiment-classifier-service", "sherlock", "simple-java-maven-app",
    "skills", "SmartThingsPublic", "solid_cable", "SoulPlayer", "spark",
    "spring-boot",
]

class ForkBatch14Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = ARTIFACT.read_text(encoding="utf-8")

    def test_exact_segment_order_and_sixteen(self):
    def test_exact_registry_order_and_sixteen_outstanding_records(self):
        rows = [line for line in self.text.splitlines() if line.startswith("| ") and line.split("|")[1].strip().isdigit()]
        self.assertEqual([int(line.split("|")[1].strip()) for line in rows], list(range(261, 277)))
        actual_names = [line.split("|")[2].split("`")[1] for line in rows]
        self.assertEqual(actual_names, EXPECTED)

    def test_license_deferred_and_readme_counts(self):
        self.assertIn("**10/16**", self.text)
        self.assertIn("**1/16**", self.text)
        self.assertIn("**5/16 DEFERRED", self.text)
        self.assertIn("**10 MATCH / 5 DIFFER / 1 UNAVAILABLE**", self.text)
        self.assertIn("**15/15 available READMEs**", self.text)

    def test_owner_amendment_and_parent_privacy(self):
        self.assertIn("3ca6109d6c85227dcf6fb937641fb05032484ccd", self.text)
        self.assertIn("TRTT-LOOP-BOSS-CORE/pull/682", self.text)
        self.assertIn("Records 277–332", self.text)
        self.assertIn("No private repository name", self.text)
        self.assertIn("Mother #682 remains OPEN / DRAFT / UNMERGED", self.text)

    def test_per_record_governance_fields(self):
        for phrase in ["Original owner", "Support lane", "Why retain", "Intended TRTT use", "Remaining NOT VERIFIED", "DEFERRED"]:
            self.assertIn(phrase, self.text)
        for name in ["seeder", "sentiment-classifier-service", "skills", "SmartThingsPublic", "spark"]:
            self.assertIn(name, self.text)
        self.assertIn("logical segment is **221–276** (56 records)", self.text)
        self.assertIn("Records **221–240** were already merged", self.text)
        self.assertIn("records **241–260** were already merged", self.text)
        self.assertIn("Together with #34 and #35, the logical segment reaches **56/56**", self.text)

    def test_license_evidence_and_deferred_count(self):
        self.assertIn("**10/16**", self.text)
        self.assertIn("**6/16 DEFERRED**", self.text)
        self.assertIn("DEFERRED: 6/16", self.text)
        for name in ("sentiment-classifier-service", "skills", "SmartThingsPublic", "solid_cable", "spark", "spring-boot"):
            self.assertIn(name, self.text)

    def test_readme_comparison_and_attribution_gaps(self):
        self.assertIn("**10 MATCH / 5 DIFFER / 1 UNAVAILABLE**", self.text)
        self.assertIn("**15/15 available root README files lack both**", self.text)
        self.assertIn("no root README in either fork or canonical source", self.text)

    def test_parent_privacy_and_next_seed(self):
        self.assertIn("TRTT-LOOP-BOSS-CORE/pull/682", self.text)
        self.assertIn("NEXT SEED", self.text)
        self.assertIn("No private repository name", self.text)
        self.assertIn("No upstream issue/PR/fix", self.text)
        self.assertIn("Mother #682 remains OPEN / DRAFT / UNMERGED", self.text)

    def test_no_reuse_and_provenance_edge_cases(self):
        self.assertIn("no code reuse, modification", self.text)
        self.assertIn("parent lineage is `jonasporto/solid_cable`", self.text)
        self.assertIn("metadata reports `NOASSERTION`", self.text)
        self.assertIn("all four inspected root license/notice documents differ", self.text)


if __name__ == "__main__":
    unittest.main()
