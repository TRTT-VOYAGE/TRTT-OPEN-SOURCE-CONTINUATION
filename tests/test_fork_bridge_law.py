"""Written-contract tests for the Owner Fork Bridge Law (not a rights audit)."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
LAW = ROOT / "governance" / "FORK-BRIDGE-LAW.md"
README = ROOT / "README.md"
CONTRIBUTING = ROOT / "CONTRIBUTING.md"
WORKFLOW = ROOT / "docs" / "WORKFLOW.md"


class ForkBridgeLawTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.law = LAW.read_text(encoding="utf-8")
        cls.readme = README.read_text(encoding="utf-8")
        cls.contributing = CONTRIBUTING.read_text(encoding="utf-8")
        cls.workflow = WORKFLOW.read_text(encoding="utf-8")

    def test_batch_cap_returns_to_twenty_after_wave_one(self):
        for phrase in (
            "at most 20 distinct forks per batch",
            "Wave 1 is closed at **332/332**",
            "No active 56-record exception remains",
            "no more than **20 distinct forks**",
        ):
            self.assertIn(phrase, self.law)
        self.assertNotIn("may each contain up to 56 distinct records", self.law)
        self.assertIn("current cap is **20 distinct records per batch**", self.contributing)
        self.assertIn("20-record cap is active", self.contributing)
        self.assertIn("no more than **20 distinct TRTT-VOYAGE-owned forks per batch**", self.workflow)
        self.assertIn("current cap is **20 distinct records per batch**", self.readme)

    def test_identity_fields_remain_required(self):
        for field in ("original owner", "canonical upstream", "license", "why", "intended", "Team/lane"):
            self.assertIn(field.lower(), self.law.lower())

    def test_upstream_is_read_only(self):
        for phrase in ("No upstream issue creation", "No upstream pull requests", "No upstream maintainer contact"):
            self.assertIn(phrase, self.law)
        self.assertIn("Do not create upstream issues", self.contributing)

    def test_license_and_attribution(self):
        for phrase in ("Preserve the original license file", "Preserve the original README body", "at the very top of the fork readme"):
            self.assertIn(phrase.lower(), self.law.lower())
        self.assertIn("Missing, unclear, incompatible, or unverified license means BLOCKED", self.workflow)

    def test_separate_camp_and_no_deletion(self):
        self.assertIn("separate Fork camp", self.law)
        self.assertIn("Kismis", self.law)
        self.assertIn("Saffron", self.law)
        self.assertIn("No repository, folder, file", self.law)

    def test_parent_seed_and_merge_stamp(self):
        self.assertIn("Mother #682", self.law)
        self.assertIn("NEXT SEED", self.law)
        self.assertIn("🔥🦅👑💎🤖🦅🔥", self.law)
        self.assertIn("Co-authored-by: Abu Taher <112194363+TRTT-VOYAGE@users.noreply.github.com>", self.law)


if __name__ == "__main__":
    unittest.main()
