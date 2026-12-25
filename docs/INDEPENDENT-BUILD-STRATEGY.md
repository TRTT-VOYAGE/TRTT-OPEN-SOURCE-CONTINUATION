# TRTT Independent Build Strategy

## Decision

TRTT-VOYAGE will develop its own software ecosystem. Upstream repositories remain historical provenance and optional reference material; they are not the default development dependency or the source of copied implementation code.

**Default direction: specify the capability, design a TRTT-owned architecture, and implement it independently.**

This strategy does not erase fork history, transfer intellectual-property rights, or declare any repository license-cleared.

## 1. Two separate tracks

| Track | Purpose | Rule |
|---|---|---|
| Fork / provenance registry | Preserve fork identity, original source, license evidence, Spider Web node and PR history | Historical and compliance record; never silently rewrite |
| TRTT Independent Build | Build TRTT-owned modules, services, interfaces, tests and release artifacts | New specifications and independently authored implementation |

A repository can remain recorded as a LIVE Spider Web documentation node while its independent-build status is UNASSESSED or NOT STARTED. These are separate dimensions.

## 2. Implementation modes

1. **GREENFIELD** — preferred. Start from TRTT requirements and a new design; write original code.
2. **CLEAN-ROOM REIMPLEMENTATION** — implement required behavior from independently written requirements or public interface specifications. Do not copy source code, comments, tests, distinctive structure, assets or documentation from an upstream project.
3. **LICENSED ADAPTATION** — allowed only after the exact source files, license scope, notices, attribution, obligations and compatibility have been reviewed and recorded. This is an exception, not the default.

If license scope or rights are unclear, do not import or adapt code. Keep the task blocked until evidence and human approval exist. This is an operational safeguard, not legal advice.

## 3. Build lifecycle and gates

| Gate | Required evidence | Exit condition |
|---|---|---|
| G0 — Idea | User need, problem statement, intended users | Owner accepts the problem |
| G1 — Specification | Scope, acceptance criteria, non-goals, API/data contracts | Spec reviewed |
| G2 — Architecture | Module boundaries, dependencies, threat model, data ownership | Architecture reviewed |
| G3 — Rights & provenance | Source-code origin, third-party assets/dependencies, license review | No unresolved rights blocker |
| G4 — Implementation | TRTT-owned branch, small commits, code review | Feature complete |
| G5 — Verification | Tests, static analysis, security checks, dependency/SBOM review | Required checks pass |
| G6 — Release | Version, changelog, rollback plan, release evidence | Human Owner authorizes release |

A gate is not passed because a document exists. Record only evidence actually inspected or checks actually run.

## 4. Module design standard

Every module must have:
- A unique module ID and accountable owner.
- A problem statement, scope, non-goals and acceptance criteria.
- A documented interface and explicit dependencies.
- A data model and migration/retention rules where relevant.
- Tests that cover normal, boundary and failure behavior.
- Security and privacy considerations appropriate to its function.
- A source-origin statement and third-party dependency/license record.
- A dedicated feature branch and Child PR.
- A human review decision and a release/rollback record.

Prefer small, independently testable modules. Avoid coupling every repository to a single runtime or deployment. Shared libraries must have explicit versioning and compatibility contracts.

## 5. Spider Web relationship

LOOP BOSS CORE remains the topology and orchestration record. The Fork Registry remains the provenance and rights ledger. Independent Build records link to both, but do not change Mother #703's historical node state.

Suggested flow:

```text
TRTT requirements
      |
      v
Independent module specification
      |
      v
Architecture + rights gate
      |
      v
TRTT-owned implementation branch
      |
      v
Child PR + automated checks
      |
      v
Human review and merge decision
      |
      v
Versioned release + evidence
      |
      +----> Registry build record
      +----> LOOP BOSS / Spider Web reference
```

## 6. Non-negotiable safeguards

- Human Owner has final authority. AI may prepare and verify work but never merges a PR.
- No direct writes to `main`; use feature branches and PRs.
- No upstream PRs or upstream modifications under this strategy.
- Do not copy code or assets merely because a repository is a fork or public.
- Preserve original fork lineage and license evidence even when TRTT later replaces a component with an independent implementation.
- HOLD / WAITING 33 and BLOCKED 13 remain untouched until the Owner explicitly authorizes a separate review.
- Mother v3 #703 remains OPEN / UNMERGED.
- No secrets, tokens or personal data in repository records.
- Never claim tests, license reviews, security checks or releases that were not performed.

## 7. Initial rollout

1. Keep the existing 332-row provenance snapshot intact and extend it with independent-build tracking fields.
2. Do not auto-promote any repository to a build candidate.
3. Select a small TRTT-owned, low-risk capability for the first greenfield module after the Owner confirms its priority.
4. Write the specification before implementation.
5. Establish CI, tests, dependency/license inventory and review evidence.
6. Expand by small Child PRs only after the first module demonstrates a repeatable pattern.

## 8. Registry status vocabulary

- `UNASSESSED`: no independent-build eligibility review recorded.
- `NOT_STARTED`: no implementation work started.
- `IN_SPECIFICATION`, `IN_DESIGN`, `IN_PROGRESS`: work in the named stage, with linked evidence.
- `BLOCKED`: an explicit blocker prevents progress.
- `IMPLEMENTED`: code exists; this does not imply tests passed.
- `VERIFIED`: defined checks passed and evidence is linked.
- `RELEASED`: a versioned release exists and is linked.

Never infer build readiness from Spider Web LIVE status.
