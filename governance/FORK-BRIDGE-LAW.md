# Fork Bridge Law — Owner Amendment

**Owner:** Abu Taher · **Operator:** DIAMOND KING  
**Effective:** 2026-12-28 · **Bridge:** `TRTT-VOYAGE/TRTT-OPEN-SOURCE-CONTINUATION`  
**Execution ledger:** [CORE Mother #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682)  
**Baseline:** 332 public fork candidates in the Owner-confirmed 436-identity snapshot (104 non-forks + 332 fork candidates); each row requires live re-verification.

> 🔥🦅👑💎🤖🦅🔥 **HUMAN LEADS. AI ASSISTS. GITHUB PROVES. NO CHEATING.**

## 1. Separate Fork camp

The 332 fork candidates form a separate Fork camp. A fork is not admitted to the 104 native TRTT-VOYAGE repositories, any Hub, any Team, Kismis, or Saffron. A support-Team/lane field is a reference label only; it is not membership and does not take a Hub position. The Fork camp has its own inventory, evidence, work history, and Child PR sequence. No repository, folder, file, or historical record may be deleted to manipulate counts.

## 2. Bridge admission — no record, no admission

Every fork must first receive an evidence-backed record in this Bridge repository through a Child PR. The standing limit is **at most 20 distinct forks per batch**. Owner-approved temporary exception for the final two logical segments of Fork Bridge Wave 1 only: segment **221–276** (56 records) and segment **277–332** (56 records) may each contain up to 56 distinct records. This is a bounded exception, not a general cap change. Records already admitted by earlier merged Child PRs are counted as completed within their logical segment and must not be duplicated; specifically, records 221–260 remain valid through merged Child PRs #34 and #35, so the remaining work for segment 221–276 is records 261–276 only. Once records 332/332 are reconciled and Wave 1 is closed, the batch limit automatically returns to **20** unless the Owner issues a new ruling.

Every fork record must include:
1. Exact TRTT-VOYAGE fork repository name and URL.
2. Verified original owner and canonical upstream repository/link.
3. Exact license identifier, license-file/evidence link, and review state.
4. Why the fork is retained in the TRTT Fork camp.
5. Intended TRTT-side use or independent-build purpose.
6. Supporting Team/lane or `UNASSIGNED`, explicitly marked **support reference only — not Hub/Team membership**.
7. README attribution status and whether an additive TRTT section exists.
8. Fork care status, dated change summary, affected paths/commit/PR where work occurred.
9. Evidence timestamp and remaining `NOT VERIFIED` fields.

Unknown owner, upstream, or license values remain `NOT VERIFIED`. Missing, unclear, incompatible, or unverified license means **BLOCKED** for code reuse or modification. No assumption from repository name, public visibility, or old snapshots is allowed. A fork without a Bridge record is **NOT ADMITTED** to the active Fork work queue. A Bridge record is not a Hub assignment, code-quality certification, or runtime integration claim.

## 3. Upstream is read-only provenance — no upstream work or contact

The Owner's correction explicitly cancels the former upstream-contribution rule. No upstream issue creation or comments. No upstream pull requests, patches, fixes, branches, commits, discussions, or review requests. No upstream maintainer contact or permission requests. No automated or manual work inside upstream repositories. No claims of upstream review, acceptance, or endorsement.

Upstream metadata, README, license, and source links may be inspected only to establish provenance, authorship, and rights. All implementation and customization occurs only in the TRTT-VOYAGE-owned fork, after the license gate passes.

**This correction supersedes and removes the former Rule 5 requiring upstream issue/PR/fix activity.** There is no upstream contribution workflow under this law.

## 4. Original owner, license, README, and code attribution

Original owners and contributors retain their authorship and rights. For each fork where the license and evidence permit an additive change:
- Preserve the original license file and all copyright, license, patent, and contributor notices. Never delete or rewrite the upstream license.
- Preserve the original README body and attribution. Do not remove, replace, or misrepresent original-owner content.
- Add a prominent attribution block at the very top of the fork README naming the original owner, linking the canonical upstream, and stating a clear respect/attribution line.
- Immediately below it, add a clearly separated **TRTT-VOYAGE additions and modifications** section describing only TRTT-authored additions, changes, reasons, and dates.
- Keep upstream-origin code and TRTT-authored code distinguishable in paths, headers, commits, and documentation. Do not claim upstream code as TRTT's own or TRTT additions as upstream work.
- Prefer clearly separated additive files/directories for TRTT code. When an existing file must be edited, preserve unrelated upstream content and document the exact delta.
- Never delete a repository, folder, file, or original content. Use additive changes or carefully scoped edits.

Attribution is not a license. If the license is absent, unclear, or does not permit the proposed modification/redistribution, mark the fork **BLOCKED** and do not modify source code or copy upstream material. Keep the evidence record only.

## 5. License and provenance gate

Before customization: re-fetch fork metadata and verify `fork=true`, owner `TRTT-VOYAGE`, canonical parent, default branch, visibility, archive state, and current HEAD; re-fetch upstream identity; inspect license metadata and actual license file; record exact SPDX identifier where available; read README and relevant local safety instructions; confirm proposed TRTT-side use is consistent with license obligations. If rights are unclear, BLOCKED. This is a provenance and rights check, not legal advice or a guarantee of compatibility. Public visibility and attribution do not grant rights.

## 6. Batch and Child PR accounting

- Default: one Bridge Child PR records no more than 20 forks. Temporary Wave 1 exception: only the two logical segments 221–276 and 277–332 may contain up to 56 records each. Previously merged records inside a segment are counted, not repeated; the outstanding portion of 221–276 is 261–276 because 221–260 were already merged in Child PRs #34 and #35. At Wave 1 completion (332/332), the 20-record default resumes automatically unless the Owner issues a new ruling.
- Each Child PR links Parent [CORE Mother #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682), names batch/range, evidence, blockers, and a **NEXT SEED** (next task, target repository, reason).
- After actual merge, read back the merge commit and exact stamp/trailer. Only then open the next same-wave batch Child PR.
- After every batch, post one concise accounting comment to CORE Mother #682 with Bridge PR number/link, verified count, blocked/unknown count, result, and next seed. Mother #682 is the execution ledger; the assistant never merges or closes it.
- Stop and issue an Owner Report after five consecutive Child PR tasks or at a wave boundary.
- No empty, duplicate, speculative, or count-only PRs. For the temporary 56-record segments, include only outstanding records and never duplicate prior merged records. If any fork cannot be fully evidenced, record its rights state as DEFERRED (or BLOCKED where the gate requires it), explain the missing evidence, and keep it in the denominator.

## 7. Merge stamp and read-back law

Every ChatGPT squash merge in this sequence must have:
- First line beginning with the exact symbols followed by task name: `🔥🦅👑💎🤖🦅🔥 Fork Bridge — [task name]`
- A blank line and exact final trailer: `Co-authored-by: Abu Taher <112194363+TRTT-VOYAGE@users.noreply.github.com>`

After merge, fetch the resulting commit from GitHub and verify both first line and exact trailer. If either is absent, report **LAW VIOLATION**. The stamp never bypasses required checks, GitHub-enforced reviews, permissions, or security/licensing gates.

## 8. Owner delegation and platform boundary

The Owner's 2026-12-28 instruction delegates routine Fork Bridge Child PR creation, correction, validation, and eligible non-Mother squash merges to DIAMOND KING. No separate per-PR Owner prompt is required inside this exact scope. This delegation excludes CORE Mother #682. Required GitHub status checks, platform-enforced human reviews, repository permissions, and security controls remain mandatory. Never self-approve, bypass, disable, or weaken them. No direct default-branch write, branch deletion, force-push, repository deletion, folder deletion, release, deployment, or upstream interaction is authorized. Failed, pending, skipped, cancelled, stale, or missing required checks are not PASS. If a platform gate blocks merge, record BLOCKED in Mother #682; do not route around it.

## 9. Supersession

This is the current Owner-approved Fork Bridge Law. It supersedes conflicting older Fork Bridge wording in README, CONTRIBUTING, Blueprint, Workflow, Fork Ledger, and local Mother Ledger. Historical snapshots remain preserved as historical evidence; current work follows this law.
