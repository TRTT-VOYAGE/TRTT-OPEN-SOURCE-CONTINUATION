import unittest

from scripts.validate_fork_registry import validate_rows


def record(name="TRTT-VOYAGE/example", status="LIVE", child="https://github.com/TRTT-VOYAGE/example/pull/1", license_status="RECORDED_NOT_REAUDITED", notes=""):
    return {
        "repo_full_name": name,
        "fork_url": f"https://github.com/{name}",
        "upstream_full_name": "NOT VERIFIED",
        "upstream_url": "NOT VERIFIED",
        "original_owner": "NOT VERIFIED",
        "visibility": "NOT VERIFIED",
        "archived": "NOT VERIFIED",
        "license_id": "MIT",
        "license_status": license_status,
        "license_evidence_ref": "Mother v3 #703 snapshot",
        "spider_web_status": status,
        "child_node_pr_url": child,
        "parent_node_pr_url": "",
        "care_status": "NOT STARTED",
        "last_verified_utc": "2026-12-25",
        "evidence_source": "Mother v3 #703",
        "notes": notes,
        "build_track": "UNASSESSED",
        "implementation_mode": "CLEAN_ROOM_PREFERRED",
        "build_status": "NOT_STARTED",
        "design_spec_ref": "",
        "source_code_origin": "NOT_ASSESSED",
        "license_gate": "NOT_VERIFIED",
        "independent_review_status": "NOT_REVIEWED",
        "release_status": "NOT_RELEASED",
        "last_build_verified_utc": "",
        "UPSTREAM_REFERENCE": "NOT VERIFIED",
        "LICENSE_REVIEW": license_status,
        "INDEPENDENT_BUILD": "UNASSESSED / NOT_STARTED",
        "CHILD_PR": child or "NOT_RECORDED",
        "LIVE_STATUS": status,
    }


class ForkRegistryTests(unittest.TestCase):
    def test_accepts_valid_live_record(self):
        self.assertEqual(validate_rows([record()]), [])

    def test_rejects_duplicate_repository(self):
        errors = validate_rows([record(), record()])
        self.assertTrue(any("duplicate" in error for error in errors))

    def test_rejects_live_without_own_child_pr(self):
        errors = validate_rows([record(child="https://github.com/TRTT-VOYAGE/other/pull/1")])
        self.assertTrue(any("own child PR" in error for error in errors))

    def test_rejects_blocked_without_reason(self):
        blocked = record(status="BLOCKED", child="", license_status="BLOCKED")
        errors = validate_rows([blocked])
        self.assertTrue(any("explain its blocker" in error for error in errors))

    def test_rejects_mismatched_canonical_live_status(self):
        item = record()
        item["LIVE_STATUS"] = "WAITING"
        errors = validate_rows([item])
        self.assertTrue(any("LIVE_STATUS" in error for error in errors))

    def test_rejects_mismatched_canonical_child_pr(self):
        item = record()
        item["CHILD_PR"] = "NOT_RECORDED"
        errors = validate_rows([item])
        self.assertTrue(any("CHILD_PR" in error for error in errors))

    def test_accepts_unassessed_build_defaults(self):
        self.assertEqual(validate_rows([record()]), [])

    def test_rejects_unknown_build_status(self):
        item = record()
        item["build_status"] = "MAGICALLY_DONE"
        errors = validate_rows([item])
        self.assertTrue(any("invalid build_status" in error for error in errors))

    def test_rejects_unverified_source_origin_label(self):
        item = record()
        item["source_code_origin"] = "NO_CODE_IMPORTED"
        errors = validate_rows([item])
        self.assertTrue(any("invalid source_code_origin" in error for error in errors))

    def test_rejects_non_live_with_child_pr(self):
        waiting = record(status="WAITING")
        errors = validate_rows([waiting])
        self.assertTrue(any("non-LIVE" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
