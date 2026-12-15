# Contribution Ledger

This ledger tracks candidate work and verified outcomes. Keep it factual and append dated events rather than deleting earlier history.

## Active queue

| Local ID | Upstream repository | Task / issue | License gate | Authorization | Status | Branch / PR | Last checked |
|---|---|---|---|---|---|---|---|
| OSCI-0001 | [TRTT-VOYAGE/intern-backend-practise](https://github.com/TRTT-VOYAGE/intern-backend-practise) (fork of [shiuly-28/intern-backend-practise](https://github.com/shiuly-28/intern-backend-practise)) | Central repository-map registration; PR #3 documentation refresh is already merged | BLOCKED — LICENSE UNVERIFIED | PASS for Hub indexing only; WAITING FOR OWNER for any further backend changes | BLOCKED — LICENSE UNVERIFIED for source reuse or derivative contribution | [Merged PR #3](https://github.com/TRTT-VOYAGE/intern-backend-practise/pull/3); no new backend PR | 2026-12-15 |
| OSCI-0002 | [zaaves/BeepAssignment](https://github.com/zaaves/BeepAssignment) | Public candidate registration and static intake audit; no upstream code change authorized or created | BLOCKED — LICENSE UNVERIFIED | PASS for this Hub-only link/index PR; no upstream implementation authorization | REGISTERED IN HUB; source contribution BLOCKED | No upstream fork, branch, commit, or PR created | 2026-12-15 |

## OSCI-0001 — Intern Backend Practice repository-map registration

- **Upstream / tracked repository:** [TRTT-VOYAGE/intern-backend-practise](https://github.com/TRTT-VOYAGE/intern-backend-practise)
- **Original upstream:** [shiuly-28/intern-backend-practise](https://github.com/shiuly-28/intern-backend-practise)
- **Canonical tracked repository:** `TRTT-VOYAGE/intern-backend-practise`
- **Default branch / checked at:** `main` / 2026-12-15
- **Relevant merged work:** [PR #3 — docs: refresh README and add project wiki](https://github.com/TRTT-VOYAGE/intern-backend-practise/pull/3)
- **PR #3 outcome:** MERGED on 2026-12-14; merge commit `c4054103c38751b7e21daa1adbe5fa150ce07918`.
- **Project summary:** TypeScript REST API practice project using Express 5, Prisma 7, PostgreSQL, Redis, and pnpm, according to its README.
- **License and evidence:** No root `LICENSE` file was found in the TRTT fork or original upstream during this check. The fork's `package.json` declares `ISC`, but package metadata alone does not establish repository-wide reuse rights.
- **License gate:** **BLOCKED — LICENSE UNVERIFIED** for copying, adapting, or submitting derivative source contributions.
- **Contribution guide / security policy:** Root `CONTRIBUTING.md` and `SECURITY.md` were not found in the fork at the time checked.
- **Known project limitations (README):** login controller incomplete; registration/avatar flow partial; some Redis demo handlers incomplete; automated tests not configured (the current `pnpm test` placeholder exits with an error).
- **Existing PR overlap:** PR #3 is closed and merged; no open PRs were returned by the repository search at intake.
- **Owner authorization:** PASS for adding this repository's public links and audit record to this Hub only. Any further code or documentation changes in the backend repository require separate scope/authorization and a resolved license gate.
- **Branch / commit / PR:** Hub-only integration branch; no backend branch or PR created by this task.
- **Checks actually run:** GitHub repository metadata and selected public files inspected; PR #3 metadata verified; missing license/contribution/security files checked through GitHub contents lookup.
- **Checks not run:** Backend install, build, tests, API requests, database/Redis integrations, security scan, and Hub CI.
- **Maintainer outcome:** PR #3 merged; no claim is made about runtime readiness.
- **Current status:** Repository indexed in the Hub; source reuse/contribution remains **BLOCKED — LICENSE UNVERIFIED**.
- **Next action / owner:** Owner may obtain license clarification from the original maintainer and decide whether to authorize a specific backend task.

### Dated event log

| Date (UTC) | Event | Evidence | Status |
|---|---|---|---|
| 2026-12-14 | Documentation PR #3 merged in the TRTT fork | [PR #3](https://github.com/TRTT-VOYAGE/intern-backend-practise/pull/3) · merge commit `c405410` | MERGED |
| 2026-12-15 | Public repository metadata, README, package metadata, license paths, and PR state inspected | [Repository](https://github.com/TRTT-VOYAGE/intern-backend-practise) · [Original upstream](https://github.com/shiuly-28/intern-backend-practise) | NOT VERIFIED — LICENSE GATE BLOCKED |
| 2026-12-15 | Added central navigation and audit record to this Hub; no backend files changed | [Repository Map](REPOSITORY-MAP.md) | PASS — HUB INDEX ONLY |

## OSCI-0002 — BeepAssignment public candidate registration

- **Original upstream:** [zaaves/BeepAssignment](https://github.com/zaaves/BeepAssignment)
- **Repository identity:** public repository owned by `zaaves`; default branch `main`.
- **Project summary:** Python job-feed assessment using a fictional job-post dataset, fresher filtering, search, and a small HTTP JSON endpoint.
- **Evidence reviewed:** [README](https://github.com/zaaves/BeepAssignment/blob/main/README.md) · [ISSUE.md](https://github.com/zaaves/BeepAssignment/blob/main/ISSUE.md) · [NOTES.md](https://github.com/zaaves/BeepAssignment/blob/main/NOTES.md) · [feed.py](https://github.com/zaaves/BeepAssignment/blob/main/jobfeed/feed.py) · [server.py](https://github.com/zaaves/BeepAssignment/blob/main/server.py) · [tests directory](https://github.com/zaaves/BeepAssignment/tree/main/tests).
- **License:** No root `LICENSE` file was found during this audit. **BLOCKED — LICENSE UNVERIFIED** for copying, adapting, or submitting derivative code.
- **Contribution/security policy:** NOT VERIFIED; no root guide was confirmed in this intake.
- **Existing work / overlap:** README says three tests fail; NOTES.md and current source describe fixes, search support, and an HTTP API. This appears to be a documentation-status mismatch worth confirming with the maintainer before proposing a change.
- **Static source inspection:** Current files contain fresher filtering, city normalization/deduplication, `search()`, and `GET /jobs`. This is a source observation only, not a successful test result.
- **Checks actually run:** GitHub repository metadata and selected public files inspected; root license path checked; current Hub open-PR search returned no open PRs for this task.
- **Checks not run:** `pytest`, installation, server execution, API requests, deployment verification, and security scanning.
- **Test status:** **NOT TESTED**.
- **Deployment status:** **NOT DONE**, according to NOTES.md.
- **Owner authorization:** PASS for this Hub-only registration PR. No permission is implied for changing the upstream repository.
- **Upstream permissions:** Current GitHub connection reports read-only access to `zaaves/BeepAssignment`; no upstream fork, branch, commit, issue, or PR was created.
- **Hub branch / PR:** Recorded by the Hub integration PR that carries this entry; no upstream branch or PR.
- **Current status:** **REGISTERED IN HUB**; any derivative/source contribution remains **BLOCKED — LICENSE UNVERIFIED**.
- **Next action:** If pursuing a contribution, ask the upstream maintainer about licensing and confirm whether a README clarification is wanted. Only then prepare a separate scoped plan.

### Dated event log

| Date (UTC) | Event | Evidence | Status |
|---|---|---|---|
| 2026-12-15 | Public repository metadata and selected README, assessment, notes, implementation, and test files inspected | [zaaves/BeepAssignment](https://github.com/zaaves/BeepAssignment) | PASS — STATIC INTAKE ONLY |
| 2026-12-15 | Root license not found; test suite not executed; no upstream write permission | [Repository](https://github.com/zaaves/BeepAssignment) · [README](https://github.com/zaaves/BeepAssignment/blob/main/README.md) · [NOTES](https://github.com/zaaves/BeepAssignment/blob/main/NOTES.md) | BLOCKED — LICENSE / NOT TESTED |
| 2026-12-15 | Added link-only candidate entry to the Hub on an isolated feature branch | [Repository Map](REPOSITORY-MAP.md) | WAITING FOR OWNER REVIEW |

## Record template

Copy this block for each candidate.

### OSCI-XXXX — Short task title

- **Upstream:** owner/repository
- **Canonical URL:**
- **Default branch / checked at:**
- **Issue or discussion:**
- **License and evidence:**
- **Contribution guide / security policy:**
- **Existing PR/issue overlap:**
- **Problem and user impact:**
- **Proposed smallest change:**
- **Acceptance criteria:**
- **Owner authorization:** WAITING FOR OWNER / PASS (link or date)
- **Branch / commit / PR:**
- **Checks actually run:**
- **Checks not run:**
- **Maintainer outcome:**
- **Current status:**
- **Next action / owner:**

#### Dated event log

| Date (UTC) | Event | Evidence | Status |
|---|---|---|---|
| YYYY-MM-DD | Intake / audit / implementation / review / outcome | URL or commit | TODO |

## Ledger rules

- Do not record secrets, private repository metadata, private messages, or personal data.
- Use canonical public URLs and dated evidence.
- Keep rejected, closed, and abandoned attempts as historical outcomes.
- Do not count stars, commits, or PR volume as contribution quality.
- A task counts as accepted only when the upstream repository's actual merge state is verified.
