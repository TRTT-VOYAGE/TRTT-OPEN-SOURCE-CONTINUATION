# Upstream Repository Audit

- **Local ID:**
- **Repository:** owner/name
- **Canonical URL:**
- **Checked at (UTC):**
- **Visibility:** PUBLIC / PRIVATE / NOT VERIFIED
- **Default branch:**
- **Default-branch HEAD commit (short SHA):**
- **Archived / disabled:**
- **Maintainer activity evidence:**

## Required policy checks

| Check | Result | Evidence / notes |
|---|---|---|
| README reviewed | PASS / FAIL / NOT TESTED | |
| CONTRIBUTING reviewed | PASS / FAIL / NOT FOUND | |
| Code of Conduct reviewed | PASS / FAIL / NOT FOUND | |
| SECURITY policy reviewed | PASS / FAIL / NOT FOUND | |
| License identified | PASS / BLOCKED / NOT VERIFIED | |
| Issue/PR overlap checked | PASS / NOT TESTED | |
| Tests and CI inspected | PASS / NOT TESTED | |
| Scope appears maintainer-wanted | PASS / NOT VERIFIED | |

## Evidence freshness gate

Record the date and source URL for every policy-sensitive finding. Before creating or updating an upstream branch, commit, or PR:

1. Re-fetch the canonical repository metadata and confirm the repository is not archived or disabled.
2. Re-check the current default branch and HEAD commit; record the short SHA above.
3. Re-open the current license, contribution guide, Code of Conduct, and security policy (or record that each is not found).
4. Re-run the issue and PR overlap search for the exact proposed change.
5. Update the checked-at timestamp and evidence links. Do not rely on a prior audit if a policy file, default branch, maintainer instruction, or relevant issue/PR has changed.
6. If the audit is more than 30 days old at the time work is proposed, treat it as **STALE — RECHECK REQUIRED** until these checks are refreshed.

| Evidence item | Source URL | Last checked (UTC) | Finding / change since prior check |
|---|---|---|---|
| Repository metadata / default branch | | | |
| License | | | |
| CONTRIBUTING | | | |
| Code of Conduct | | | |
| SECURITY | | | |
| Relevant issues / PRs | | | |

**Freshness decision:** CURRENT / STALE — RECHECK REQUIRED / NOT VERIFIED

## License gate

- **License identifier:**
- **License file / metadata URL:**
- **Does it permit the intended contribution/reuse?**
- **Decision:** PASS / BLOCKED — LICENSE UNVERIFIED
- **Reason:**

## Existing work and risks

- Relevant open issues:
- Relevant open PRs:
- Similar closed work:
- Security/privacy concerns:
- Dependency/provenance concerns:
- Maintainer guidance:

## Audit conclusion

- **Recommended task:**
- **Smallest useful next step:**
- **Authorization:** WAITING FOR OWNER
- **Overall status:** PASS / BLOCKED / NOT VERIFIED
