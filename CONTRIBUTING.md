# Contributing to this Hub

Thanks for helping improve the Open Source Contribution workspace.

## Before changing this repository

1. Read the [README](README.md), [Blueprint](docs/BLUEPRINT.md), [Workflow](docs/WORKFLOW.md), and [Security Policy](SECURITY.md).
2. Open or locate the relevant issue/task and check for duplicate work.
3. Keep the change focused on this hub's purpose.
4. Use a feature branch; do not push directly to `main`.
5. Add evidence and update the contribution ledger when the change affects tracked work.

## Before contributing to an upstream repository

Complete the repository audit and contribution plan first, then record the exact Owner decision using the [Upstream Authorization Record](templates/UPSTREAM-AUTHORIZATION-RECORD.md):

- Verify the canonical repository and default branch.
- Read its README, CONTRIBUTING guide, Code of Conduct, SECURITY policy, and issue/PR templates where present.
- Verify the license and whether the proposed contribution is permitted.
- Search for existing issues, discussions, and open/closed PRs to avoid duplication.
- Confirm that the proposed task is wanted or appropriately scoped by maintainers.
- Obtain explicit Owner authorization for the specific upstream repository and task.
- Follow the upstream project's own branch, test, formatting, and review requirements.

**No license or unclear reuse rights means BLOCKED.** Do not copy, modify, or submit derivative upstream code until the permission question is resolved. Public visibility alone is not a license.

## Lightweight local preflight

Before opening a Pull Request, run these checks from the repository root:

```bash
git diff --check
git status --short
```

Review the complete diff after the checks. `git diff --check` catches whitespace errors; it does not replace project tests, license review, or maintainer approval.

## Pull request standard

Every PR should explain:

- Why the change is useful and in scope.
- Which files or behavior changed.
- Exact checks that were run and their outcomes.
- Checks not run and why.
- Risks, limitations, and follow-up work.
- Relevant upstream issue or discussion, if applicable.

Keep one coherent PR per coordinated task. Do not claim tests passed unless the output was actually inspected.

## Review and merge

Maintainers decide whether upstream contributions are accepted. For this hub, Abu Taher is the human Owner and final reviewer. AI may prepare changes and evidence but must not self-approve or merge.

## Respect and attribution

Be kind, concise, and specific. Preserve upstream copyright notices, licenses, and contributor attribution. Never misrepresent authorship or imply endorsement by an upstream maintainer.
