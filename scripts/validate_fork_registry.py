#!/usr/bin/env python3
"""Offline integrity validator for the TRTT Fork Registry CSV.

This checks data shape and internal consistency only. It does not verify
GitHub's current state, license rights, permissions, tests, runtime, or deploys.
"""
from __future__ import annotations

import argparse
import csv
from collections import Counter
from pathlib import Path
import sys

REQUIRED_COLUMNS = {
    "repo_full_name", "fork_url", "upstream_full_name", "upstream_url",
    "original_owner", "visibility", "archived", "license_id",
    "license_status", "license_evidence_ref", "spider_web_status",
    "child_node_pr_url", "parent_node_pr_url", "care_status",
    "last_verified_utc", "evidence_source", "notes",
    "build_track", "implementation_mode", "build_status", "design_spec_ref",
    "source_code_origin", "license_gate", "independent_review_status",
    "release_status", "last_build_verified_utc",
    "UPSTREAM_REFERENCE", "LICENSE_REVIEW", "INDEPENDENT_BUILD", "CHILD_PR", "LIVE_STATUS",
}
NODE_STATES = {"LIVE", "WAITING", "BLOCKED"}
CARE_STATES = {"NOT STARTED", "IN PROGRESS", "DONE", "BLOCKED"}
LICENSE_STATES = {"RECORDED_NOT_REAUDITED", "NOT_VERIFIED", "BLOCKED"}
BUILD_TRACK_STATES = {"UNASSESSED", "CANDIDATE", "APPROVED", "REJECTED", "BLOCKED"}
IMPLEMENTATION_MODES = {"CLEAN_ROOM_PREFERRED", "GREENFIELD", "CLEAN_ROOM_REIMPLEMENTATION", "LICENSED_ADAPTATION", "UNDECIDED"}
BUILD_STATES = {"NOT_STARTED", "IN_SPECIFICATION", "IN_DESIGN", "IN_PROGRESS", "BLOCKED", "IMPLEMENTED", "VERIFIED", "RELEASED"}
SOURCE_ORIGINS = {"NOT_ASSESSED", "TRTT_AUTHORED", "THIRD_PARTY_IMPORTED", "MIXED", "NOT_APPLICABLE"}
LICENSE_GATES = {"NOT_VERIFIED", "PASS", "BLOCKED", "REVIEW_REQUIRED"}
REVIEW_STATES = {"NOT_REVIEWED", "PENDING", "APPROVED", "CHANGES_REQUESTED"}
RELEASE_STATES = {"NOT_RELEASED", "PRE_RELEASE", "RELEASED", "WITHDRAWN"}


def validate_rows(rows: list[dict[str, str]]) -> list[str]:
    errors: list[str] = []
    if not rows:
        return ["registry contains no data rows"]
    seen: set[str] = set()
    for line, row in enumerate(rows, start=2):
        name = (row.get("repo_full_name") or "").strip()
        if not name.startswith("TRTT-VOYAGE/") or name.count("/") != 1:
            errors.append(f"line {line}: invalid repo_full_name")
        if name in seen:
            errors.append(f"line {line}: duplicate repo_full_name {name}")
        seen.add(name)
        expected_url = f"https://github.com/{name}" if name else ""
        if row.get("fork_url") != expected_url:
            errors.append(f"line {line}: fork_url does not match repo_full_name")
        if row.get("UPSTREAM_REFERENCE") != (row.get("upstream_full_name") if row.get("upstream_full_name") not in {"", "NOT VERIFIED"} else (row.get("upstream_url") if row.get("upstream_url") not in {"", "NOT VERIFIED"} else "NOT VERIFIED")):
            errors.append(f"line {line}: UPSTREAM_REFERENCE does not match detailed provenance fields")
        if row.get("LICENSE_REVIEW") != (row.get("license_status") or "NOT_VERIFIED"):
            errors.append(f"line {line}: LICENSE_REVIEW does not match license_status")
        expected_build = f'{row.get("build_track")} / {row.get("build_status")}'
        if row.get("INDEPENDENT_BUILD") != expected_build:
            errors.append(f"line {line}: INDEPENDENT_BUILD does not match detailed build states")
        expected_child = row.get("child_node_pr_url") or "NOT_RECORDED"
        if row.get("CHILD_PR") != expected_child:
            errors.append(f"line {line}: CHILD_PR does not match child_node_pr_url")
        if row.get("LIVE_STATUS") != row.get("spider_web_status"):
            errors.append(f"line {line}: LIVE_STATUS does not match spider_web_status")
        if row.get("spider_web_status") not in NODE_STATES:
            errors.append(f"line {line}: invalid spider_web_status")
        if row.get("care_status") not in CARE_STATES:
            errors.append(f"line {line}: invalid care_status")
        if row.get("license_status") not in LICENSE_STATES:
            errors.append(f"line {line}: invalid license_status")
        child = (row.get("child_node_pr_url") or "").strip()
        if row.get("spider_web_status") == "LIVE":
            expected_prefix = f"https://github.com/{name}/pull/"
            if not child.startswith(expected_prefix):
                errors.append(f"line {line}: LIVE row must have its own child PR URL")
        elif child:
            errors.append(f"line {line}: non-LIVE row must not claim a child node PR")
        if row.get("spider_web_status") == "BLOCKED":
            if row.get("license_status") != "BLOCKED":
                errors.append(f"line {line}: BLOCKED node must have BLOCKED license_status")
            if not (row.get("notes") or "").strip():
                errors.append(f"line {line}: BLOCKED row must explain its blocker")
        if row.get("build_track") not in BUILD_TRACK_STATES:
            errors.append(f"line {line}: invalid build_track")
        if row.get("implementation_mode") not in IMPLEMENTATION_MODES:
            errors.append(f"line {line}: invalid implementation_mode")
        if row.get("build_status") not in BUILD_STATES:
            errors.append(f"line {line}: invalid build_status")
        if row.get("source_code_origin") not in SOURCE_ORIGINS:
            errors.append(f"line {line}: invalid source_code_origin")
        if row.get("license_gate") not in LICENSE_GATES:
            errors.append(f"line {line}: invalid license_gate")
        if row.get("independent_review_status") not in REVIEW_STATES:
            errors.append(f"line {line}: invalid independent_review_status")
        if row.get("release_status") not in RELEASE_STATES:
            errors.append(f"line {line}: invalid release_status")
        if row.get("license_status") == "RECORDED_NOT_REAUDITED":
            if not (row.get("license_evidence_ref") or "").strip():
                errors.append(f"line {line}: recorded license needs an evidence reference")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_path", nargs="?", default="data/fork-registry.csv")
    args = parser.parse_args()
    path = Path(args.csv_path)
    try:
        with path.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            headers = set(reader.fieldnames or [])
            rows = list(reader)
    except (OSError, csv.Error) as exc:
        print(f"FAIL: cannot read registry: {exc}", file=sys.stderr)
        return 1
    missing = REQUIRED_COLUMNS - headers
    if missing:
        print("FAIL: missing columns: " + ", ".join(sorted(missing)), file=sys.stderr)
        return 1
    errors = validate_rows(rows)
    if errors:
        for error in errors:
            print("FAIL: " + error, file=sys.stderr)
        return 1
    counts = Counter(row["spider_web_status"] for row in rows)
    print(f"PASS: {len(rows)} unique Fork records; " +
          ", ".join(f"{key}={counts.get(key, 0)}" for key in ("LIVE", "WAITING", "BLOCKED")))
    print("License rights, live GitHub state, tests, runtime and deployment: NOT VERIFIED by this validator.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
