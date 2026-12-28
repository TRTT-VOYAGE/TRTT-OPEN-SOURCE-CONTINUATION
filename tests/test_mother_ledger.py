"""Contract tests for the permanent Open Source Mother ledger.

These checks validate the text and ordering of the governance record only.
They do not verify repository state, license rights, permissions, or runtime.
"""
from pathlib import Path
import unittest


LEDGER = Path(__file__).resolve().parents[1] / "MOTHER-LEDGER.md"


class MotherLedgerContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = LEDGER.read_text(encoding="utf-8")

    def test_permanent_mother_record_is_present(self):
        self.assertIn("# TRTT Open Source — Permanent Mother Ledger", self.text)
        self.assertIn("PERMANENT CONTROL RECORD", self.text)
        self.assertIn("KEEP THIS PULL REQUEST OPEN / UNMERGED", self.text)

    def test_104_scope_precedes_fork_continuation(self):
        scope = self.text.index("104-repository Spider Web / Loop scope")
        fork = self.text.index("process eligible Fork repositories")
        self.assertLess(scope, fork)

    def test_owner_controls_merges_and_upstream_changes(self):
        self.assertIn("DIAMOND KING may merge eligible non-Mother Bridge Child PRs", self.text)
        self.assertIn("CORE Mother #682 remains Owner-only", self.text)
        self.assertIn("Upstream is read-only provenance", self.text)
        self.assertIn("No upstream issue, PR, fix, branch, commit, discussion, maintainer contact", self.text)

    def test_uncertain_states_are_not_inferred(self):
        for state in ("VERIFIED", "NOT VERIFIED", "WAITING", "BLOCKED", "OWNER DECISION REQUIRED"):
            self.assertIn(state, self.text)
        self.assertIn("Never infer a merge, approval, license clearance, test pass, runtime state, or deployment", self.text)

    def test_append_only_record_types_are_documented(self):
        for record_type in ("IDEA_LOG", "DECISION_LOG", "BATCH_LOG", "CHILD_PR_LOG", "LICENSE_LOG", "BLOCKER_LOG", "CHANGE_LOG"):
            self.assertIn(record_type, self.text)
        self.assertIn("Corrections must be new dated entries", self.text)


if __name__ == "__main__":
    unittest.main()
