# Fork Bridge Batch 01 — Verified Google ADK Forks

**Owner:** Abu Taher / TRTT-VOYAGE  
**Parent / execution ledger:** [CORE Mother #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682)  
**Bridge law:** [FORK-BRIDGE-LAW.md](../governance/FORK-BRIDGE-LAW.md)  
**Batch:** 01 · **Verified records:** 5 · **Batch ceiling:** 20  
**Evidence date:** 2026-12-28  
**Scope:** inventory and provenance only. No fork README, license, source file, folder, repository, upstream, or default branch was changed.

## Admission rule

Only records with live fork metadata, exact parent identity, current default branch/HEAD, readable README, and an actual upstream LICENSE file are included as verified records here. This is a partial first batch because the other 15 candidates did not yet meet the same evidence threshold or have unresolved license/README checks. Unknowns remain NOT VERIFIED; blocked rights do not permit source reuse or customization.

All five included repositories currently report: owner `TRTT-VOYAGE`, `fork=true`, `archived=false`, `visibility=public`. The current HEAD SHAs below were independently read from the latest default-branch commit search. No runtime or Hub/Team integration is claimed.

## Verified fork records

### 01 — TRTT-VOYAGE/adk-go

- **Fork:** https://github.com/TRTT-VOYAGE/adk-go
- **Original owner:** Google LLC (GitHub organization: `google`).
- **Canonical upstream:** https://github.com/google/adk-go
- **Default branch / current HEAD:** `main` · `631f598cb4e8923dd9b6d2729650683f68e5ac72`
- **License:** Apache-2.0. Fork LICENSE and upstream LICENSE both exist; upstream evidence: https://github.com/google/adk-go/blob/HEAD/LICENSE. The README separately identifies `internal/httprr/LICENSE`; that subtree requires its own license review before any use.
- **Why retained:** official Go implementation of the Agent Development Kit; useful as a language-specific reference.
- **Proposed TRTT-side use:** evaluate as a Go agent-orchestration/tooling candidate. No adoption or integration is claimed.
- **Support lane:** UNASSIGNED — reference only, not Hub/Team membership.
- **README attribution:** no prominent original-owner attribution block at the top; no TRTT additions section observed in the inspected README. Full upstream/fork README diff NOT TESTED.
- **Care status:** NOT STARTED. No fork files changed. Existing registry snapshot lists node PR #1; current state of that older node PR NOT REVERIFIED.
- **Evidence:** fork README https://github.com/TRTT-VOYAGE/adk-go/blob/HEAD/README.md · upstream README https://github.com/google/adk-go · upstream LICENSE link above.

### 02 — TRTT-VOYAGE/adk-js

- **Fork:** https://github.com/TRTT-VOYAGE/adk-js
- **Original owner:** Google LLC (GitHub organization: `google`).
- **Canonical upstream:** https://github.com/google/adk-js
- **Default branch / current HEAD:** `main` · `4828f6342874255440a66b95eaf6f5ad9b1bc432`
- **License:** Apache-2.0. Fork LICENSE and upstream LICENSE both exist; upstream evidence: https://github.com/google/adk-js/blob/HEAD/LICENSE.
- **Why retained:** official TypeScript implementation of the Agent Development Kit.
- **Proposed TRTT-side use:** evaluate for TypeScript/Node and web-agent workflow prototypes. No adoption or integration is claimed.
- **Support lane:** UNASSIGNED — reference only, not Hub/Team membership.
- **README attribution:** no prominent original-owner attribution block at the top. TRTT commentary is present near the top but is not clearly separated into a formal additions section; exact delta against upstream NOT VERIFIED.
- **Care status:** NOT STARTED. No fork files changed. Existing registry snapshot lists node PR #1; current state NOT REVERIFIED.
- **Evidence:** fork README https://github.com/TRTT-VOYAGE/adk-js/blob/HEAD/README.md · upstream README https://github.com/google/adk-js · upstream LICENSE link above.

### 03 — TRTT-VOYAGE/adk-kotlin

- **Fork:** https://github.com/TRTT-VOYAGE/adk-kotlin
- **Original owner:** Google LLC (GitHub organization: `google`).
- **Canonical upstream:** https://github.com/google/adk-kotlin
- **Default branch / current HEAD:** `main` · `c9724f9dd427894ef4e4d2c8536703e612aa2f9c`
- **License:** Apache-2.0. Fork LICENSE and upstream LICENSE both exist; upstream evidence: https://github.com/google/adk-kotlin/blob/HEAD/LICENSE.
- **Why retained:** official Kotlin implementation of the Agent Development Kit.
- **Proposed TRTT-side use:** evaluate for Kotlin/JVM and Android-oriented agent workflows. No adoption or integration is claimed.
- **Support lane:** UNASSIGNED — reference only, not Hub/Team membership.
- **README attribution:** no prominent original-owner attribution block at the top. TRTT commentary appears near the top but is not clearly separated into a formal additions section; exact delta against upstream NOT VERIFIED.
- **Care status:** NOT STARTED. No fork files changed. Existing registry snapshot lists node PR #1; current state NOT REVERIFIED.
- **Evidence:** fork README https://github.com/TRTT-VOYAGE/adk-kotlin/blob/HEAD/README.md · upstream README https://github.com/google/adk-kotlin · upstream LICENSE link above.

### 04 — TRTT-VOYAGE/adk-recipes

- **Fork:** https://github.com/TRTT-VOYAGE/adk-recipes
- **Original owner:** Google LLC (GitHub organization: `google`).
- **Canonical upstream:** https://github.com/google/adk-recipes
- **Default branch / current HEAD:** `main` · `d35d50c51e273879af2209f9d5546f01dca0ec6a`
- **License:** Apache-2.0. Fork LICENSE and upstream LICENSE both exist; upstream evidence: https://github.com/google/adk-recipes/blob/HEAD/LICENSE.
- **Why retained:** official collection of runnable ADK recipes and reference patterns.
- **Proposed TRTT-side use:** evaluate as a source of examples and patterns for independently authored agent workflows; do not copy until the exact reuse scope is reviewed.
- **Support lane:** UNASSIGNED — reference only, not Hub/Team membership.
- **README attribution:** no prominent original-owner attribution block at the top; no TRTT additions section observed in the inspected README. Full upstream/fork README diff NOT TESTED.
- **Care status:** NOT STARTED. No fork files changed. Existing registry snapshot lists node PR #1; current state NOT REVERIFIED.
- **Evidence:** fork README https://github.com/TRTT-VOYAGE/adk-recipes/blob/HEAD/README.md · upstream README https://github.com/google/adk-recipes · upstream LICENSE link above.

### 05 — TRTT-VOYAGE/adk-web

- **Fork:** https://github.com/TRTT-VOYAGE/adk-web
- **Original owner:** Google LLC (GitHub organization: `google`).
- **Canonical upstream:** https://github.com/google/adk-web
- **Default branch / current HEAD:** `main` · `17e13a196df058d55bc06aaa60ab0828c51f78e8`
- **License:** Apache-2.0. Fork LICENSE and upstream LICENSE both exist; upstream evidence: https://github.com/google/adk-web/blob/HEAD/LICENSE.
- **Why retained:** official visual workspace for ADK agents.
- **Proposed TRTT-side use:** evaluate as a candidate UI reference for agent lifecycle and fleet visualization; no Hub assignment or runtime integration is implied.
- **Support lane:** UNASSIGNED — reference only, not Hub/Team membership.
- **README attribution:** no prominent original-owner attribution block at the top. TRTT commentary appears near the top but is not clearly separated into a formal additions section; exact delta against upstream NOT VERIFIED.
- **Care status:** NOT STARTED. No fork files changed. Existing registry snapshot lists node PR #1; current state NOT REVERIFIED.
- **Evidence:** fork README https://github.com/TRTT-VOYAGE/adk-web/blob/HEAD/README.md · upstream README https://github.com/google/adk-web · upstream LICENSE link above.

## Deferred first-batch candidates — 15 not admitted in this Child PR

The following 15 candidates are intentionally excluded from the verified-record count. This is not a rejection and does not change the 332-fork denominator.

| Candidate | Current reason not admitted |
|---|---|
| `advisory-database` | GitHub metadata reports CC-BY-4.0, but the upstream `LICENSE` path was not found; exact license-file evidence remains NOT VERIFIED. |
| `AFFiNE` | GitHub metadata is NOASSERTION; upstream LICENSE is a multi-component/custom licensing notice requiring a component-level license map. BLOCKED for reuse/modification. |
| `agency-agents` | Identity and MIT LICENSE evidence were found; README attribution/delta and current HEAD evidence were not completed to the same standard in this batch. |
| `agent_skills` | Metadata reports MIT, but upstream `LICENSE` was not found; exact license-file evidence NOT VERIFIED. |
| `agent-browser` | Identity and Apache-2.0 LICENSE evidence were found; README attribution/delta and current HEAD evidence were not completed to the same standard in this batch. |
| `Agent-Reach` | Identity and MIT LICENSE evidence were found; README attribution/delta and current HEAD evidence were not completed to the same standard in this batch. |
| `agentfinder-catalog` | Identity and MIT LICENSE evidence were found; README attribution/delta and current HEAD evidence were not completed to the same standard in this batch. |
| `akaunting` | GitHub metadata is NOASSERTION and upstream `LICENSE` was not found. BLOCKED pending exact rights evidence. |
| `analytics` | Identity and MIT LICENSE evidence were found; README attribution/delta and current HEAD evidence were not completed to the same standard in this batch. |
| `angular` | Identity and MIT LICENSE evidence were found; README attribution/delta and current HEAD evidence were not completed to the same standard in this batch. |
| `ant-design` | Identity and MIT LICENSE evidence were found; README attribution/delta and current HEAD evidence were not completed to the same standard in this batch. |
| `AntennaPod` | Identity and GPL-3.0 LICENSE evidence were found; README attribution/delta and current HEAD evidence were not completed to the same standard in this batch. |
| `app-store-compliance` | Upstream LICENSE is a custom OpenRoots Agent License 2.3; GitHub metadata is NOASSERTION. BLOCKED pending terms/compatibility review. |
| `ARTEX` | Identity and AGPL-3.0 LICENSE evidence were found; README attribution/delta and current HEAD evidence were not completed to the same standard in this batch. |
| `assembly-and-c` | GitHub license metadata is null and upstream `LICENSE` was not found. BLOCKED pending exact rights evidence. |

## Batch result and next seed

- **Verified records in this Child PR:** 5.
- **Deferred from the requested first-20 slice:** 15.
- **License/provenance blockers identified:** at least 6 candidates in the deferred slice; do not reuse or modify their upstream-origin material.
- **No fork was modified** and no upstream interaction occurred.
- **No repository, folder, file, license, README body, or historical record was deleted.**
- Existing per-fork node PR references in the legacy CSV are historical pointers only; their current lifecycle states were not revalidated here.
- This document is the visible Bridge showroom for Batch 01.

### NEXT SEED — same Fork Bridge wave

- **Next task:** finish evidence verification for the remaining 15 candidates from the requested first-20 slice, then append only fully evidenced records to the next Bridge Child PR.
- **Target repository:** `TRTT-VOYAGE/TRTT-OPEN-SOURCE-CONTINUATION`.
- **Why:** the first Child PR contains five complete Google ADK provenance/license/README records; the remaining candidates need the same live HEAD, README-attribution and license-file checks, with unclear licenses kept BLOCKED.
- **Wave:** Fork Bridge Wave 1. Do not start the next 20-fork range or any fork customization until this batch is merged and read back.
