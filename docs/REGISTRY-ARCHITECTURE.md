# Fork Registry Control Architecture

## Mission and authority
This repository is the Fork Registry control plane for TRTT-VOYAGE. It complements, but does not replace, [TRTT-LOOP-BOSS-CORE](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE). Mother v3 [#703](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/703) is the authoritative Spider Web topology and node-status source. The registry owns fork identity, provenance, license evidence references, care lifecycle, and reconciliation history.

## Separation of responsibility
| Plane | Owns | Does not claim |
|---|---|---|
| LOOP BOSS CORE | Spider Web topology, node PRs, parent-child lineage, network node status | Code-care completion or blanket license clearance |
| FORK REGISTRY | Fork identity, upstream provenance, license evidence, care history and reconciliation | Runtime control, automatic deployment, permission to modify upstream |

A fork may be LIVE as a Spider Web node while care status remains NOT STARTED. These are separate dimensions.

## Data layers
1. Identity: canonical fork URL and repository full name.
2. Provenance: upstream repository, original owner, parent/source evidence.
3. Rights: exact license identifier, evidence reference, verification state.
4. Spider Web: LIVE / WAITING / BLOCKED, child PR, parent PR, Mother snapshot.
5. Care: NOT STARTED / IN PROGRESS / DONE / BLOCKED, task, date, branch, commit, tests, review.
6. Audit: evidence source, verification date, dated corrections, reconciliation history.

Unknown values must be NOT VERIFIED. Never infer facts from repository names.

## Operating gates
1. Confirm the repository is a fork and identify canonical upstream.
2. Verify original owner and source lineage from GitHub metadata.
3. Inspect the license file and GitHub license metadata. Missing or unclear rights mean BLOCKED.
4. Inspect contribution, security, and maintainer policies before a care task.
5. Check duplicate branches, issues, and PRs.
6. Obtain human Owner authorization for the exact task.
7. Work only in the TRTT-VOYAGE-owned fork unless a separate upstream action is explicitly authorized.
8. Record changed files, reason, tests actually run, PR state, and outcome.
9. Keep an append-only event trail; correct errors with dated corrections.

## Safeguards
- AI never merges. Human Owner only.
- No direct upstream writes or bulk changes across forks.
- No credential exchange or secrets in the data.
- Do not promote the 33 HOLD / WAITING or 13 BLOCKED records without explicit Owner authorization.
- A documentation-only node PR is not code-quality, security, test, or deployment certification.

## Initial snapshot
332 unique Fork records reconciled to Mother v3 #703 as of 2026-12-25 UTC: 286 LIVE, 33 WAITING, 13 BLOCKED. The registry does not fabricate upstream owner, live PR state, or license verification when the source snapshot lacks evidence.


## Independent Build control plane

TRTT Independent Build is a separate development track. It consumes requirements and approved specifications; it does not depend on importing upstream implementation code.

- Default mode: GREENFIELD.
- Alternative: clean-room reimplementation from independently authored requirements.
- Exception: licensed adaptation only after source-file scope, notices, obligations and compatibility are reviewed.
- Each module has a specification, architecture decision, owner, feature branch, Child PR, test evidence, rights record and release status.
- Spider Web LIVE is not build eligibility. The registry tracks these states independently.

See [TRTT Independent Build Strategy](INDEPENDENT-BUILD-STRATEGY.md) and [Independent Module Record](../templates/INDEPENDENT-MODULE.md).
