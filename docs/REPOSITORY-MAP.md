# TRTT VOYAGE — Connected Repository Map

**Hub:** [TRTT-VOYAGE-OPEN-SOURCE-CONTRIBUTION](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-OPEN-SOURCE-CONTRIBUTION)  
**Owner:** Abu Taher / TRTT-VOYAGE  
**Model:** HUMAN LEADS. AI ASSISTS. GITHUB PROVES.  
**Last checked:** 2026-12-15

This page is the central navigation and evidence index for repositories explicitly brought into this Open Source Contribution workspace. It connects projects through canonical links, documentation, issues, pull requests, and audit records.

> **Important:** “Everything in one place” means the Hub centralizes the map, project summaries, audit findings, contribution plans, evidence links, and outcomes. It does not copy or mirror other repositories' source code. Each source repository remains authoritative for its own code and history.

## Connection graph

```text
TRTT-VOYAGE-OPEN-SOURCE-CONTRIBUTION (this Hub)
  ├── Repository Map (this page)
  ├── Contribution Ledger
  ├── OSCI-0001 · intern-backend-practise
  │     └── TRTT-VOYAGE fork / merged documentation PR #3
  └── OSCI-0002 · BeepAssignment
        └── Original public repository: zaaves/BeepAssignment
              ├── README / assessment brief
              ├── Python job-feed implementation and tests
              └── Fork / upstream contribution: NOT CREATED
```

## Connected repositories

### OSCI-0001 — Intern Backend Practice

| Field | Verified information |
|---|---|
| TRTT-VOYAGE repository | [TRTT-VOYAGE/intern-backend-practise](https://github.com/TRTT-VOYAGE/intern-backend-practise) |
| Original upstream | [shiuly-28/intern-backend-practise](https://github.com/shiuly-28/intern-backend-practise) |
| Relationship | Public fork; GitHub identifies the TRTT repository as forked from the original |
| Default branch | `main` |
| Project type | TypeScript REST API practice project |
| Stack stated in README | Express 5, Prisma 7, PostgreSQL, Redis, pnpm |
| Local project README | [README.md](https://github.com/TRTT-VOYAGE/intern-backend-practise/blob/main/README.md) |
| Wiki home | [docs/wiki/Home.md](https://github.com/TRTT-VOYAGE/intern-backend-practise/blob/main/docs/wiki/Home.md) |
| API reference | [docs/wiki/API-Reference.md](https://github.com/TRTT-VOYAGE/intern-backend-practise/blob/main/docs/wiki/API-Reference.md) |
| Known limitations | [docs/wiki/Known-Limitations.md](https://github.com/TRTT-VOYAGE/intern-backend-practise/blob/main/docs/wiki/Known-Limitations.md) |
| OpenAPI definition | [openApi/index.yaml](https://github.com/TRTT-VOYAGE/intern-backend-practise/blob/main/openApi/index.yaml) |
| Pull requests | [All pull requests](https://github.com/TRTT-VOYAGE/intern-backend-practise/pulls) |
| Actions | [GitHub Actions](https://github.com/TRTT-VOYAGE/intern-backend-practise/actions) |
| Relevant merged PR | [PR #3 — docs: refresh README and add project wiki](https://github.com/TRTT-VOYAGE/intern-backend-practise/pull/3) |
| PR #3 merge commit | `c4054103c38751b7e21daa1adbe5fa150ce07918` |
| Original upstream license | **NOT FOUND** at root during this audit |
| Fork root license | **NOT FOUND** at root during this audit |
| Contribution/security guides | Root `CONTRIBUTING.md` and `SECURITY.md` **NOT FOUND** during this audit |
| Source reuse / derivative contribution gate | **BLOCKED — LICENSE UNVERIFIED** |
| Hub indexing permission | **PASS** — public links and audit record are recorded here |
| Backend modifications in this task | **0** |

### Audit notes

- The TRTT fork's README describes the project as practice code, not production-ready.
- The README reports incomplete authentication and Redis-demo behavior and states that automated tests are not configured.
- The package manifest's `license: ISC` field was observed, but there is no repository-level license file in either checked repository root. Do not treat package metadata as sufficient proof of rights to reuse the whole fork or upstream source.
- PR #3 is verified as merged on 2026-12-14. Its description says the work was documentation-only; build, automated tests, API requests, and service integrations were **NOT TESTED**.
- This Hub entry is an index/audit record, not a security certification, production-readiness approval, or license grant.

### OSCI-0002 — BeepAssignment (public candidate registration)

| Field | Verified information |
|---|---|
| Original repository | [zaaves/BeepAssignment](https://github.com/zaaves/BeepAssignment) |
| Owner / visibility | `zaaves` / public |
| Default branch | `main` |
| Project type | Python job-feed hiring/practice assessment |
| Project summary | Cleans a supplied fictional job-post dataset into a fresher-focused feed; repository also contains search and a small HTTP JSON API implementation. |
| Assessment brief | [ISSUE.md](https://github.com/zaaves/BeepAssignment/blob/main/ISSUE.md) |
| README | [README.md](https://github.com/zaaves/BeepAssignment/blob/main/README.md) |
| Implementation notes | [NOTES.md](https://github.com/zaaves/BeepAssignment/blob/main/NOTES.md) |
| Feed implementation | [jobfeed/feed.py](https://github.com/zaaves/BeepAssignment/blob/main/jobfeed/feed.py) |
| HTTP server | [server.py](https://github.com/zaaves/BeepAssignment/blob/main/server.py) |
| Tests | [tests/](https://github.com/zaaves/BeepAssignment/tree/main/tests) |
| Pull requests | [All pull requests](https://github.com/zaaves/BeepAssignment/pulls) |
| Issues | [All issues](https://github.com/zaaves/BeepAssignment/issues) |
| Actions | [GitHub Actions](https://github.com/zaaves/BeepAssignment/actions) |
| Root license | **NOT FOUND** during this audit |
| Contribution / security policy | **NOT VERIFIED**; no root guide was confirmed in this intake |
| Existing work observed | README still says three tests fail; NOTES and current source describe fixes, search support, and the HTTP endpoint. |
| Test execution | **NOT TESTED** — source and test files were inspected; pytest was not run. |
| Public deployment | **NOT DONE**, according to NOTES.md |
| Upstream fork / branch / PR | **NOT CREATED** |
| Source reuse / derivative contribution gate | **BLOCKED — LICENSE UNVERIFIED** |
| Hub registration | **PASS** — link-only candidate record; no upstream files changed |

#### Audit notes and safe next step

- Static inspection found fresher filtering, city normalization/deduplication, a `search()` function, and a `GET /jobs` endpoint in the current repository snapshot. This is not a test result.
- The README's “Three tests fail today” statement appears stale relative to NOTES.md and the current implementation; propose a README status clarification only after maintainer expectations and license/permission are clear.
- No claim is made that tests pass, the service is deployed, or the project is production-ready.
- The target repository's current GitHub connection grants read access only; no upstream branch or PR was created.
- This registration does not assert that the repository owner is among the Hub Owner's followed accounts.

## How to use this spider web

1. Start at the Hub README.
2. Open the Repository Map to find the connected project.
3. Use each repository's canonical README/wiki/API/Actions/PR links for source-of-truth details.
4. Use the Contribution Ledger for audit status, authorization, blockers, work history, and next actions.
5. Before proposing any source contribution, resolve the license gate, inspect current issues/PRs, and obtain explicit authorization for the exact task.

## Connection policy

- Add repositories one at a time after verifying their identity and public status.
- Keep each repository's code and Git history in its own repository.
- Store only useful project metadata, public links, and audit evidence here.
- Never import private repositories, secrets, private data, or unlicensed source code.
- Record reverse links only when the target repository's rules and license permit the change and the Owner has authorized that exact edit.
- Keep the ledger factual and append-only; do not imply that a planned link or audit is a completed contribution.

---

**TRTT VOYAGE · TRUTH · CODE · RESPECT · CONTRIBUTION**
