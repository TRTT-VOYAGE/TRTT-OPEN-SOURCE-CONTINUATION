# Mother ↔ Fork Registry Sync Contract

## Source authority
- Spider Web topology and node status: [LOOP BOSS CORE Mother v3 #703](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/703).
- Fork identity and care history: this repository's `data/fork-registry.csv` and `docs/FORK-LEDGER.md`.

Mother v3 #703 remains OPEN / UNMERGED permanently. Its branch is versioned evidence, not an instruction to merge.

## Exchange protocol
1. Read the exact Mother v3 branch and capture its snapshot date.
2. Reconcile by canonical `TRTT-VOYAGE/<repo>` key and reject duplicates.
3. Preserve Mother-owned node status and child/parent PR references.
4. Preserve Registry-owned provenance, license evidence, and care history.
5. If records disagree, do not silently overwrite either; record the conflict and stop for review.
6. Prepare changes on a feature branch and submit a PR for human review.
7. Record source branch/commit and reconciliation date after an accepted update.

## No false live-sync claims
This design does not create an API integration, webhook, scheduled job, credential exchange, or automatic two-way synchronization. Repository links are navigation, not data transport. Exchange is currently versioned, evidence-backed, and PR-based.

Any future automation requires separate design, least-privilege permissions, threat modeling, tests, explicit Owner authorization, and rollback. It must never merge PRs or write to upstream repositories.

## Initial reconciliation
Source: `TRTT-LOOP-BOSS-CORE` branch `docs/spider-web-index-mother-v3-successor-20261225`  
Date: 2026-12-25 UTC · Unique Forks: 332 · LIVE: 286 · WAITING: 33 · BLOCKED: 13  
Arithmetic: 286 + 33 + 13 = 332
