# Contributing to the Fork Bridge

Read the [Owner Fork Bridge Law](governance/FORK-BRIDGE-LAW.md) before any fork record or care task. It supersedes older upstream-contribution wording.

## Scope and separation
- Work only in a TRTT-VOYAGE-owned fork or this Bridge repository.
- Forks remain a separate camp; they do not join the 104 native repositories, a Hub, a Team, Kismis, or Saffron.
- Record every fork in a Bridge Child PR before starting care work. The default cap is 20; only the two Owner-approved final Wave 1 logical ranges 221–276 and 277–332 may contain up to 56 records. Previously merged records 221–260 count as complete and must not be duplicated; the remaining first-range records are 261–276. At 332/332, the cap returns to 20 unless the Owner issues a new ruling.
- Each record identifies the original owner, canonical upstream, exact license evidence, reason to retain, intended TRTT use, and support-lane reference only (not membership).

## Upstream boundary
Upstream is read-only provenance. Do not create upstream issues, comments, pull requests, patches, fixes, branches, commits, discussions, or maintainer requests. Do not contact upstream maintainers or perform work inside upstream repositories.

## License, README, and authorship
- Verify the exact license and actual license file before copying, modifying, or redistributing upstream-origin material. Missing, unclear, or incompatible license means BLOCKED.
- Preserve the original license file, README body, copyright notices, and contributor attribution.
- On eligible forks, add a prominent original-owner/upstream attribution block at the top of README. Below it, add a separate TRTT-VOYAGE additions/modifications section.
- Keep original upstream code distinct from TRTT-authored additions. Never claim upstream code as TRTT's own.
- Do not delete repositories, folders, files, or original material.

## Pull requests and checks
- Use feature branches; never write directly to a default branch.
- One coherent batch per Bridge Child PR. Default maximum: 20 records; temporary exception only for Wave 1 logical ranges 221–276 and 277–332 (maximum 56), with already-merged records counted but not repeated. The 20-record cap resumes after Wave 1.
- Every Child PR links Parent CORE Mother #682, states evidence and blockers, and includes a NEXT SEED.
- Run `git diff --check`, relevant repository tests, and applicable workflows. Report only checks actually run.
- DIAMOND KING may merge eligible non-Mother Child PRs under the Owner's explicit delegation after exact-head checks, platform-enforced reviews, permissions, and license/security gates pass. Never self-approve or bypass protections.
- Every squash merge starts with `🔥🦅👑💎🤖🦅🔥 Fork Bridge — [task]` and ends with the exact trailer `Co-authored-by: Abu Taher <112194363+TRTT-VOYAGE@users.noreply.github.com>`. Read back and verify both.

## Evidence
Use PASS / FAIL / NOT TESTED / NOT VERIFIED / BLOCKED accurately. A Bridge record is not proof of runtime integration, code quality, deployment, or upstream endorsement.
