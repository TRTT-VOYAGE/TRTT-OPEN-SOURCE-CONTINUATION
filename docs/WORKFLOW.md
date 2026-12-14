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

### 4. Contribution blueprint
Define the smallest useful change, affected files, acceptance criteria, tests, risks, rollback, and maintainer expectations. Prefer a documentation or test contribution when it is independently useful and permitted.

### 5. Owner authorization
Obtain explicit authorization for the exact upstream repository and task before making upstream changes. Authorization for this hub does not grant blanket access to third-party repositories.

### 6. Branch and implementation
Use the upstream project's required fork/branch model. Use a descriptive branch name. Never push directly to an upstream default branch. Preserve history and unrelated work.

### 7. Verification
Run only relevant checks that are available and permitted. Record exact commands, outputs, environment limitations, and CI links. Distinguish:
- Static inspection
- Local tests
- Upstream CI
- Maintainer review
- Merge state
- Live/production behavior

### 8. Pull request
Submit one focused PR with context, issue links, change summary, checks, limitations, and attribution. Respect templates and review etiquette. Do not self-approve or merge.

### 9. Follow-up and ledger
Record maintainer feedback, requested changes, final state, and next action with dates. Keep prior events visible; do not erase history to make a result look successful.

## Stop conditions

Stop and mark BLOCKED when:
- The license or permission to create a derivative work is unclear.
- Repository ownership or canonical upstream is uncertain.
- A maintainer explicitly rejects the proposed scope.
- Required credentials, permissions, or test infrastructure are unavailable.
- The task risks exposing secrets, private data, or unpatched vulnerabilities.
- The requested change would violate upstream contribution rules.

## Status vocabulary

Use the definitions in the README. A successful API write is not a test. An open PR is not a merged contribution. A merged PR is not proof of production behavior.
