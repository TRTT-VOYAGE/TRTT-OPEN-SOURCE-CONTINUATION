# Fork Registry Data Dictionary

The machine-readable register is [`data/fork-registry.csv`](../data/fork-registry.csv). It is a dated evidence snapshot, not a live API mirror.

| Field | Meaning |
|---|---|
| repo_full_name | Canonical TRTT-VOYAGE fork identity |
| fork_url | Owner-held fork URL |
| upstream_full_name / upstream_url | Original source; NOT VERIFIED when not evidenced |
| original_owner | Verified original owner/maintainer; otherwise NOT VERIFIED |
| visibility / archived | Last verified repository state; otherwise NOT VERIFIED |
| license_id | Exact recorded license label, UNVERIFIED, or NOT VERIFIED |
| license_status | RECORDED_NOT_REAUDITED, NOT_VERIFIED, or BLOCKED |
| license_evidence_ref | Source reference for recorded license assertion |
| spider_web_status | LIVE, WAITING, or BLOCKED from Mother v3 snapshot |
| child_node_pr_url | Documentation-only node PR URL for LIVE rows |
| parent_node_pr_url | Parent/lineage PR URL when source row contains it |
| care_status | Separate care lifecycle: NOT STARTED, IN PROGRESS, DONE, BLOCKED |
| last_verified_utc | Source snapshot date; not proof every field was re-audited |
| evidence_source | Exact Mother v3 source branch/file |
| notes | Blocker or caveat; never put secrets here |

## Interpretation rules
- RECORDED_NOT_REAUDITED means a license label exists in the Mother snapshot but the source license was not reopened in this registry refresh. It is not approval for code reuse.
- NOT_VERIFIED means the source snapshot lacks sufficient evidence.
- BLOCKED is a hard stop until evidence and Owner direction are obtained.
- LIVE means only that a documentation node PR is recorded in the source snapshot.
- Blank parent PR means no parent link was present in that captured row; it does not mean no lineage exists.
- Never replace unknown values with guesses. Append dated corrections with evidence.


## Independent-build tracking fields

These fields are appended to the CSV and are separate from Spider Web node state.

| Field | Meaning |
|---|---|
| build_track | Eligibility assessment state; all imported snapshot rows start `UNASSESSED` |
| implementation_mode | Default proposal; `CLEAN_ROOM_PREFERRED` does not authorize code use |
| build_status | Work lifecycle; all rows start `NOT_STARTED` |
| design_spec_ref | Link to an approved module specification; blank until one exists |
| source_code_origin | Whether third-party code was imported; initial value `NOT_ASSESSED` means source origin has not been audited |
| license_gate | Rights gate for any proposed code/asset use; initial value `NOT_VERIFIED` |
| independent_review_status | Review state for TRTT-authored implementation; initially `NOT_REVIEWED` |
| release_status | Release lifecycle; initially `NOT_RELEASED` |
| last_build_verified_utc | Date of the last evidence-backed build verification; blank until performed |

Do not treat default values as completed audits. No row is automatically eligible, approved, implemented, verified or released.


## Five mandatory canonical dimensions

Every CSV row carries these five summary columns. The offline validator ensures they mirror the detailed evidence fields; do not edit the summary independently.

| Canonical field | Source / meaning |
|---|---|
| `UPSTREAM_REFERENCE` | `upstream_full_name` or `upstream_url`; otherwise `NOT VERIFIED` |
| `LICENSE_REVIEW` | Mirrors `license_status`; not a license grant |
| `INDEPENDENT_BUILD` | `build_track / build_status`; initially `UNASSESSED / NOT_STARTED` |
| `CHILD_PR` | Mirrors `child_node_pr_url`; otherwise `NOT_RECORDED` |
| `LIVE_STATUS` | Mirrors `spider_web_status`; LIVE is not build readiness |

See [Owner Decision](OWNER-DECISION-INDEPENDENT-ECOSYSTEM.md) for the binding operating rules.
