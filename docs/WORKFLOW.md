# GitOps Workflow

## Lifecycle

### 1. Intake
Create a candidate record with the upstream URL, problem statement, why it matters, and the expected benefit. Do not create public issues on an upstream project merely to reserve work.

### 2. Repository audit
Inspect the canonical repository, default branch, recent activity, README, contribution instructions, security policy, Code of Conduct, license, tests, existing issues, and open PRs. Record the date and evidence links.

### 3. License and policy gate
- **PASS:** license and project rules permit the intended contribution.
- **BLOCKED:** license is missing/unclear, terms conflict, or intended reuse is not permitted.
- Ask the maintainer for clarification when appropriate. Do not treat silence as permission.

### 4. Evidence freshness gate
An audit is a dated snapshot, not permanent permission. Before any upstream branch, commit, or PR is created or updated:

- Re-check repository identity, visibility, archive status, default branch, and current HEAD commit.
- Re-open the current license, contribution guide, Code of Conduct, and security policy; record missing files explicitly.
- Search current issues and PRs for overlap with the exact proposed change.
- Refresh the audit timestamp and source links. If any policy, maintainer instruction, branch, or relevant issue/PR changed, reassess the plan before proceeding.
- If the audit is more than 30 days old when work is proposed, mark it **STALE — RECHECK REQUIRED** until refreshed.
- If current evidence cannot be obtained, stop and mark **NOT VERIFIED** or **BLOCKED** rather than relying on stale assumptions.

### 5. Contribution blueprint
Define the smallest useful change, affected files, acceptance criteria, tests, risks, rollback, and maintainer expectations. Prefer a documentation or test contribution when it is independently useful and permitted.

### 6. Owner authorization
Obtain explicit authorization for the exact upstream repository and task before making upstream changes. Authorization for this hub does not grant blanket access to third-party repositories.

### 7. Branch and implementation
Use the upstream project's required fork/branch model. Use a descriptive branch name. Never push directly to an upstream default branch. Preserve history and unrelated work.

### 8. Verification
Run only relevant checks that are available and permitted. Record exact commands, outputs, environment limitations, and CI links. Distinguish:
- Static inspection
- Local tests
- Upstream CI
- Maintainer review
- Merge state
- Live/production behavior

### 9. Pull request
Submit one focused PR with context, issue links, change summary, checks, limitations, and attribution. Respect templates and review etiquette. Do not self-approve or merge.

### 10. Follow-up and ledger
Record maintainer feedback, requested changes, final state, and next action with dates. Keep prior events visible; do not erase history to make a result look successful.

## Stop conditions

Stop and mark BLOCKED when:
- The license or permission to create a derivative work is unclear.
- Repository ownership or canonical upstream is uncertain.
- A maintainer explicitly rejects the proposed scope.
- Required credentials, permissions, or test infrastructure are unavailable.
- The task risks exposing secrets, private data, or unpatched vulnerabilities.
- The requested change would violate upstream contribution rules.

Stop and mark NOT VERIFIED when current policy or overlap evidence cannot be re-fetched.

## Status vocabulary

Use the definitions in the README. A successful API write is not a test. An open PR is not a merged contribution. A merged PR is not proof of production behavior.
