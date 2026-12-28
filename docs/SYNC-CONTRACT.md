# Mother ↔ Fork Registry Sync Contract

## Source authority

- **Permanent execution ledger and portfolio authority:** [TRTT-LOOP-BOSS-CORE Mother PR #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682). Mother #682 is the single permanent Mother reference for execution lineage, Owner decisions, task accounting and the current approved Spider Web topology/evidence links. It remains OPEN / DRAFT / UNMERGED.
- **Fork identity, provenance, licence evidence and care history:** this repository's \`data/fork-registry.csv\` and \`docs/FORK-LEDGER.md\`.
- **Current state snapshots:** use the exact dated, versioned evidence linked from Mother #682 and the Bridge registry. Record the source commit/branch and snapshot date for each reconciliation. A historical snapshot is evidence of what was recorded then; it is not a second Mother or a live source of current status.

Mother #682 is the sole permanent Mother and execution ledger. Do not create, refer to, or rely on another Mother number as an alternate command center. Any legacy topology snapshot retained in Git history is archival evidence only and must not supersede #682.

## Exchange protocol

1. Read Mother #682's current operating contract and the exact dated topology/evidence snapshot linked from it; capture its source commit and snapshot date.
2. Reconcile by canonical \`TRTT-VOYAGE/<repo>\` key and reject duplicates.
3. Preserve CORE-owned node status, task lineage and Child/Parent PR references as recorded through Mother #682.
4. Preserve Registry-owned provenance, licence evidence, attribution and care history in this Bridge repository.
5. If records disagree, do not silently overwrite either; record the conflict, identify both source commits and stop the affected reconciliation for Owner review.
6. Prepare changes on a feature branch and submit a Child PR with direct Parent lineage to Mother #682 for review under the applicable Bridge law.
7. Record source commit, reconciliation date, changed records and exact validation evidence after an accepted update.
8. For each Bridge batch, process at most 20 distinct fork records unless the Owner issues a new explicit amendment. No old temporary exception is active.

## Authority and merge boundary

- DIAMOND KING may merge eligible non-Mother Child PRs **only within this Fork Registry Bridge repository**, and only after all Fork Bridge Law and GitHub-enforced gates pass.
- Native Hub and CRM PR merges are Owner-only; this Bridge contract does not delegate those merges.
- Mother #682 is permanently OPEN / DRAFT / UNMERGED and is never merged or closed by DIAMOND KING.
- No self-approval, review/check bypass, protection weakening, direct default-branch writes, upstream modifications, deployment or release.

## No false live-sync claims

This design does not create an API integration, webhook, scheduled job, credential exchange, or automatic two-way synchronization. Repository links are navigation, not data transport. Exchange is currently versioned, evidence-backed, and PR-based.

Any future automation requires separate design, least-privilege permissions, threat modeling, tests, explicit Owner authorization, and rollback. It must never merge PRs or write to upstream repositories.

## Initial reconciliation — historical snapshot

Recorded snapshot: 2025-12-25 UTC · Unique Forks: 332 · LIVE: 286 · WAITING: 33 · BLOCKED: 13  
Arithmetic: 286 + 33 + 13 = 332

This is a historical imported snapshot, not a current verification of the 332 repositories. Each fork record requires live re-verification before any care, code reuse or modification. The current source of execution authority remains Mother #682.
