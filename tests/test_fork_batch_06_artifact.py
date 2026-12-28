from pathlib import Path
import re
import unittest

BATCH = Path(__file__).resolve().parents[1] / "batches" / "BATCH-06-FORKS-101-120-LICENSE-README-VERIFICATION.md"


class ForkBatch06ArtifactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = BATCH.read_text(encoding="utf-8")

    def test_exactly_twenty_sequential_public_records(self):
        records = re.findall(r"^### (\d{3}) — TRTT-VOYAGE/", self.text, re.MULTILINE)
        self.assertEqual(records, [str(n) for n in range(101, 121)])

    def test_each_record_has_provenance_license_and_readme_evidence(self):
        sections = re.split(r"^### \d{3} — ", self.text, flags=re.MULTILINE)[1:]
        self.assertEqual(len(sections), 20)
        for section in sections:
            with self.subTest(record=section.splitlines()[0]):
                self.assertIn("**Original owner / upstream:**", section)
                self.assertIn("**Metadata:**", section)
                self.assertIn("**Current fork HEAD:**", section)
                self.assertIn("**License evidence:**", section)
                self.assertIn("**README:**", section)
                self.assertIn("**Lane:** UNASSIGNED", section)

    def test_parent_privacy_and_next_seed_are_present(self):
        self.assertIn("TRTT-LOOP-BOSS-CORE/pull/682", self.text)
        self.assertIn("NEXT SEED", self.text)
        self.assertIn("records **121–140**", self.text)
        self.assertIn("No private repository name", self.text)
        self.assertIn("No upstream issue, PR", self.text)

    def test_license_deferred_queue_is_explicit(self):
        queue = self.text.split("## Deferred queue", 1)[1].split("## Privacy and safety", 1)[0]
        self.assertEqual(len(re.findall(r"^\d+\. ", queue, re.MULTILINE)), 6)
        self.assertIn("DEFERRED does not mean removed", queue)


if __name__ == "__main__":
    unittest.main()
