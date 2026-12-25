# Owner Decision — TRTT Independent Software Ecosystem

**Decision:** YES  
**Decision owner:** Abu Taher — HUMAN OWNER ONLY  
**Recorded:** 2026-12-25  
**Scope:** TRTT-VOYAGE Fork Registry and Independent Build Track

TRTT will grow as an **Independent Software Ecosystem**, not only a Fork Collection.

## Binding rules

1. Preserve all 332 existing records. Delete nothing.
2. Start a new Independent Build Track in the registry.
3. Every record must retain the five canonical dimensions: `UPSTREAM_REFERENCE`, `LICENSE_REVIEW`, `INDEPENDENT_BUILD`, `CHILD_PR`, and `LIVE_STATUS`.
4. Independent means TRTT builds its own layer with respect to the source. It does not erase license obligations.
5. TRTT claims only work it actually built. Upstream code remains credited to its original authors.
6. One Child PR per unit of work. No bulk merge.
7. Merge authority belongs to Abu Taher, HUMAN OWNER ONLY. AI must never merge.

## Registry implementation

The five canonical CSV columns are summary fields. The detailed fields remain preserved and authoritative for their respective evidence:

- `UPSTREAM_REFERENCE` summarizes `upstream_full_name` / `upstream_url`; unknown remains `NOT VERIFIED`.
- `LICENSE_REVIEW` mirrors `license_status`; `RECORDED_NOT_REAUDITED` is not license clearance.
- `INDEPENDENT_BUILD` summarizes `build_track` and `build_status`; initial state is `UNASSESSED / NOT_STARTED`.
- `CHILD_PR` mirrors `child_node_pr_url`; absence is `NOT_RECORDED`, not an invented PR.
- `LIVE_STATUS` mirrors `spider_web_status`; it is not a build-readiness signal.

Canonical fields must remain synchronized with their detailed source fields. The offline validator checks this consistency.

## Boundaries

- Historical fork identity, lineage, source attribution and license records are preserved.
- No upstream code or asset may be copied or adapted without a documented rights review.
- GREENFIELD and clean-room implementation are preferred; clean-room work must use independently authored requirements and must not copy protected expression.
- Licensed adaptation is an exception and must satisfy the applicable license obligations, notices, attribution and compatibility review.
- No existing record is automatically promoted to build candidate, approved, implemented, verified or released.
- Existing WAITING 33 and BLOCKED 13 remain on hold unless separately authorized.
- Mother v3 #703 remains OPEN / UNMERGED.
- All work proceeds through separate Child PRs; no bulk merge or direct write to main.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES. NO CHEATING.**
