<div align="center">

# TRTT VOYAGE · OPEN SOURCE CONTRIBUTION

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

*Respect upstream. Contribute with evidence. Let maintainers decide.*

</div>

A GitOps-style workspace for Abu Taher / TRTT-VOYAGE to discover worthwhile public open-source tasks, audit upstream rules, prepare focused contributions, and track maintainer outcomes.

## What this repository does

- Audits candidate repositories before work begins.
- Checks licenses, contribution guides, security policies, existing issues, and open PRs.
- Creates a small, evidence-backed contribution plan.
- Tracks authorization, fork/branch/commit/PR links, tests, and maintainer feedback.
- Preserves an append-only history of contribution attempts and outcomes.
- Provides a central, link-based map of Owner-designated repositories and their evidence.

This is an operations and evidence hub—not a mirror of upstream repositories, not a bulk crawler, and not an automatic PR sender. Source code remains in its canonical repository; this hub stores navigation, audit records, contribution plans, and evidence links.

## Operating workflow

`INTAKE → AUDIT → LICENSE/POLICY GATE → BLUEPRINT → OWNER AUTHORIZATION → BRANCH → IMPLEMENT → TEST → DIFF/READ-BACK → PR → MAINTAINER REVIEW → LEDGER UPDATE`

See:
- [Blueprint](docs/BLUEPRINT.md)
- [GitOps workflow](docs/WORKFLOW.md)
- [Repository map — connected project index](docs/REPOSITORY-MAP.md)
- [Contribution ledger](docs/CONTRIBUTION-LEDGER.md)
- [Upstream authorization record template](templates/UPSTREAM-AUTHORIZATION-RECORD.md)
- [Contributing guide](CONTRIBUTING.md)
- [Security policy](SECURITY.md)

## Non-negotiable boundaries

1. **Upstream owners retain control.** Public visibility is not blanket permission to copy, modify, or submit derivative code.
2. **License first.** If the license is absent or unclear, mark the task **BLOCKED — LICENSE UNVERIFIED**. Do not copy or modify upstream code until rights are clear.
3. **Repository-specific authorization.** A general request to build this hub does not authorize changes in every upstream repository. Obtain explicit authorization for each target repository and task.
4. **No duplicate work.** Inspect open issues and PRs before proposing a change; coordinate with maintainers where scope is unclear.
5. **No unsafe automation.** No mass issue/PR creation, credential storage, forced pushes, or hidden background crawling.
6. **Owner-controlled decisions.** AI may prepare evidence and PRs; Abu Taher reviews and decides. Never self-approve or merge on the Owner's behalf.
7. **Truthful reporting.** A plan is not implementation; a PR is not a merge; a merge is not proof of production behavior.

## Status vocabulary

| Status | Meaning |
|---|---|
| PASS | The named check ran and evidence was inspected. |
| FAIL | The named check ran and failed. |
| NOT TESTED | The check was not run. |
| NOT VERIFIED | Reliable evidence is missing. |
| BLOCKED | A specific license, policy, permission, or dependency prevents progress. |
| TODO | Work remains. |
| WAITING FOR OWNER | An explicit Owner decision is required. |
| WAITING FOR MAINTAINER | Upstream review or clarification is pending. |

## Repository map

The [Repository Map](docs/REPOSITORY-MAP.md) is the central navigation layer. It links the original repositories, project documentation, relevant issues/PRs, and recorded audit status. It does not duplicate source code or imply that an unverified project is approved for reuse.

## Hub structure

```text
.github/
  ISSUE_TEMPLATE/
    config.yml
    contribution-intake.yml
  PULL_REQUEST_TEMPLATE.md
docs/
  BLUEPRINT.md
  WORKFLOW.md
  REPOSITORY-MAP.md
  CONTRIBUTION-LEDGER.md
templates/
  REPOSITORY-AUDIT.md
  CONTRIBUTION-PLAN.md
  PR-EVIDENCE.md
README.md
CONTRIBUTING.md
SECURITY.md
```

## Current workspace status

- Repository map: **two candidates indexed; see [REPOSITORY-MAP.md](docs/REPOSITORY-MAP.md)**.
- Upstream source code copied into this hub: **0 files**.
- Upstream repositories modified by this hub change: **0**.
- Hub license: **NOT SET — WAITING FOR OWNER**. No license file is added by this change.
- CI/test execution: **NOT TESTED** unless a specific check is linked in the contribution ledger.

## Start a contribution

1. Add a candidate to the ledger.
2. Complete the [repository audit template](templates/REPOSITORY-AUDIT.md).
3. Complete the [contribution plan](templates/CONTRIBUTION-PLAN.md).
4. Stop if license, maintainer policy, or authorization is unclear.
5. Use a focused branch and PR; record actual checks and the outcome.

---

**TRTT VOYAGE · TRUTH · CODE · RESPECT · CONTRIBUTION**

---

## Public Spider Web Connection

- **Public directory:** [TRTT Voyage Spider Web](https://trtt-voyage.github.io/TRTT-Voyage-Publishing-Website/spider-web.html)
- **Repository role:** Open-source contribution audit and evidence workspace
- **Directory relationship:** Public portfolio listing and navigation only.
- **Technical dependency:** `false` — this listing does not establish runtime, API, shared-data, deployment, or automated workflow integration.
- **Registry source:** [public-spider-web-graph.json](https://github.com/TRTT-VOYAGE/TheRules/blob/main/registry/public-spider-web-graph.json)

The listing is for discovery only. It does not authorize upstream code reuse or contributions to any third-party repository. The directory link is a discovery aid, not a claim of production readiness, external validation, search ranking, or technical integration.
