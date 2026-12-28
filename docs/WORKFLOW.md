# Fork Bridge Workflow

Current authority: [Owner Fork Bridge Law](../governance/FORK-BRIDGE-LAW.md).

## 1. Inventory and identity
Select up to 20 distinct TRTT-VOYAGE-owned forks by default. Only the two final Wave 1 logical ranges 221–276 and 277–332 may temporarily contain up to 56 records; previously merged records 221–260 are not repeated, so outstanding work in the first range is 261–276. Restore the 20-record cap automatically after Wave 1 reaches 332/332. Re-fetch each fork's metadata and verify fork=true, owner, canonical parent/upstream, default branch, visibility, archived state, and current HEAD. Do not rely on stale snapshots.

## 2. License gate
Read GitHub license metadata and the actual upstream license file. Record exact SPDX identifier and evidence URL where available. Missing, unclear, incompatible, or unverified license means BLOCKED for code reuse or modification. Public visibility and attribution do not grant rights.

## 3. Bridge admission
Before care work, add each fork to a Bridge Child PR with fork name/URL, original owner/upstream link, exact license/evidence/status, reason to retain, intended TRTT use, supporting Team/lane or UNASSIGNED (reference only; no membership), README attribution status, and care status. Link Parent CORE Mother #682 and include a same-wave NEXT SEED. Maximum 20 records per PR by default; temporary 56-record exception applies only to Wave 1 logical ranges 221–276 and 277–332. Count prior merged records as complete without duplication. Restore 20 after Wave 1.

## 4. Local fork customization only
No upstream issues, comments, PRs, patches, fixes, branches, commits, discussions, maintainer contact, or other work. Upstream is read-only provenance. After the license gate passes, make changes only in the TRTT-VOYAGE-owned fork. Preserve its original license and README content. Add original-owner/upstream attribution at the top of README; below it, clearly separate TRTT-VOYAGE additions/modifications. Keep code authorship distinguishable. Never delete repositories, folders, files, licenses, or original content.

## 5. Verification and accounting
Run relevant local tests and available exact-head CI. Record actual outcomes, changed paths, commit SHA, PR link, and untested checks. A fork is not admitted to active care until its Bridge record is merged and read back. After each merged batch, post a concise accounting comment to CORE Mother #682 with Bridge PR number/link, verified count, blocked/unknown count, result, and next seed. Never merge Mother #682.

## Stop conditions
Mark BLOCKED when license is missing/unclear/incompatible, canonical upstream/original owner cannot be verified, fork is archived/inaccessible/not TRTT-owned, provenance is unclear, or a proposed change would remove/obscure original notices or README content. No upstream interaction is ever part of this workflow.
