# Fork Bridge Batch 01 — Deferred 15: live license and README verification

**Owner:** Abu Taher / TRTT-VOYAGE  
**Parent / execution ledger:** [CORE Mother #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682)  
**Bridge law:** [FORK-BRIDGE-LAW.md](../governance/FORK-BRIDGE-LAW.md)  
**Batch:** 01 · **Records in this Child PR:** 15 · **Combined first-20 slice:** 5 in Child #21 + 15 here = 20  
**Evidence date:** 2026-12-28  
**Scope:** provenance, license-file and README evidence only. No fork source, README, license, folder, repository, upstream, or default branch was modified.

## Method and admission meaning

- Live repository metadata was checked for each fork: TRTT-VOYAGE owner, `fork=true`, public visibility, `archived=false`, default branch, upstream parent, GitHub license metadata and pushed timestamp.
- The latest repository commit returned by GitHub commit search is recorded as an observed commit reference. This is not a claim that every commit on every branch was audited.
- Fork README and exact upstream README were both read from their default branches. Their blob SHAs are compared below. `MATCH` means identical bytes; `DIFFERS` means the README differs and requires a line-level change review before attributing the difference to TRTT-VOYAGE. No TRTT authorship is inferred from a difference.
- The first 1,200 README characters were checked for a prominent original-owner/upstream attribution block. None of these 15 had a clear top attribution block. No README was edited.
- The actual license file in each fork and upstream was checked, including alternate root names where needed. Identical SHA means the fetched file contents match. A matching file does not automatically clear every component or business-use restriction.
- Unknown or custom terms remain BLOCKED for reuse/modification. No upstream issue, PR, fix, branch, commit or maintainer contact was made.

## Verified live records

### 06 — TRTT-VOYAGE/advisory-database

- **Original owner / upstream:** GitHub, Inc. · https://github.com/github/advisory-database
- **Fork:** https://github.com/TRTT-VOYAGE/advisory-database
- **Metadata:** fork=true; public; not archived; default branch `main`; pushed `2026-12-25T23:59:04Z`; GitHub license metadata `CC-BY-4.0`.
- **Latest observed commit:** `23bbd82caff55e6de7553a54d6c9b4b0ad91fdc8`.
- **License evidence:** `LICENSE.md` exists in fork and upstream; both blob SHA `4ea99c213c5c0c005ae4e80df8e52169d06896ec`; Creative Commons Attribution 4.0 International. The root `LICENSE` filename does not exist. README also states CC-BY 4.0.
- **README:** fork SHA `55953843e49d9e4596d5d4784f2124678618cfdb`; upstream SHA same — MATCH. Top original-owner attribution block: NOT FOUND.
- **Purpose / proposed TRTT use:** GitHub-originated security advisories and CVE/OSV database; reference-only security-advisory data candidate. No ingestion or integration approved.
- **Lane:** UNASSIGNED; separate Fork camp.
- **Rights status:** LICENSE TEXT VERIFIED; attribution duties apply. No source reuse authorized by this record.

### 07 — TRTT-VOYAGE/AFFiNE

- **Original owner / upstream:** ToEverything Pte. Ltd. · https://github.com/toeverything/AFFiNE
- **Fork:** https://github.com/TRTT-VOYAGE/AFFiNE
- **Metadata:** fork=true; public; not archived; default branch `canary`; pushed `2026-12-24T10:07:12Z`; GitHub license metadata `NOASSERTION`.
- **Latest observed commit:** `a1d162e6f613aed9a717cfb45b23da8d988094bc`.
- **License evidence:** root `LICENSE` identical fork/upstream SHA `ee4c98c5f018d7421d7a4a28d24f0710f1705269`; `LICENSE-MIT` identical SHA `017855f5b3ebdf8ab445c363ca5b55a79bfaa967`; `packages/backend/server/LICENSE` identical SHA `053ad06aa04a5c6676ca1d31cfcb53cf8ebc59d3`. Root terms explicitly split backend/native, third-party components, and MIT-covered content.
- **README:** fork SHA `0c01921409b8f52cbb52a0d088227e4456553925`; upstream SHA `344eeb3bf37bb7fca42ef1fc6cda1ec993e8aac1` — DIFFERS. Top original-owner attribution block: NOT FOUND.
- **Purpose / proposed TRTT use:** privacy-first knowledge base/workspace combining planning, sorting and creation; reference only.
- **Lane:** UNASSIGNED; separate Fork camp.
- **Rights status:** BLOCKED for reuse/modification until all path-specific, Enterprise Edition, native and third-party component license conditions are mapped. Root file alone is not blanket permission.

### 08 — TRTT-VOYAGE/agency-agents

- **Original owner / upstream:** Michael Sitarzewski · https://github.com/msitarzewski/agency-agents
- **Fork:** https://github.com/TRTT-VOYAGE/agency-agents
- **Metadata:** fork=true; public; not archived; default branch `main`; pushed `2026-12-25T22:15:22Z`; GitHub license metadata `MIT`.
- **Latest observed commit:** `3e82f746db05f4dcba87d2bd5e23ebae9ecc16cb`.
- **License evidence:** `LICENSE` exists in both. Upstream SHA `3710b176c88358b2848672612f4dd7c1ade9372c`; fork SHA `523078c01624b9b1b1c551e75054b9d3a9f953ab`. The upstream copyright line names Michael Sitarzewski; the fork's line instead says “AgentLand Contributors”. This is a material attribution/provenance discrepancy.
- **README:** fork SHA `5c59c078e3388ec5af5b134ff2137aca42cd7555`; upstream SHA `64a86f5285bd9fb10d3cbb09908f38ac94612b0c` — DIFFERS. Top original-owner attribution block: NOT FOUND.
- **Purpose / proposed TRTT use:** collection of specialized AI-agent roles and workflow deliverables; reference only.
- **Lane:** UNASSIGNED; separate Fork camp.
- **Rights status:** BLOCKED pending attribution/copyright reconciliation. Do not copy, adapt or overwrite the license.

### 09 — TRTT-VOYAGE/agent_skills

- **Original owner / upstream:** Jane Street Group, LLC · https://github.com/janestreet/agent_skills
- **Fork:** https://github.com/TRTT-VOYAGE/agent_skills
- **Metadata:** fork=true; public; not archived; default branch `master`; pushed `2026-12-25T22:15:06Z`; GitHub license metadata `MIT`.
- **Latest observed commit:** `812467ff5db79b206f5384cac1c1d800976c7197`.
- **License evidence:** `LICENSE.md` exists in both; identical SHA `cb7afe58fa6a98b61f7a572e3318b98c28f91955`; MIT, copyright Jane Street Group, LLC. Root `LICENSE` filename does not exist.
- **README:** fork SHA `df114d185c796220f3c21f99307fdb450fa3245b`; upstream SHA same — MATCH. Top original-owner attribution block: NOT FOUND.
- **Purpose / proposed TRTT use:** collection of AI-agent/chatbot skills; reference only.
- **Lane:** UNASSIGNED; separate Fork camp.
- **Rights status:** LICENSE TEXT VERIFIED; preserve Jane Street attribution and MIT notice.

### 10 — TRTT-VOYAGE/agent-browser

- **Original owner / upstream:** Vercel Labs · https://github.com/vercel-labs/agent-browser
- **Fork:** https://github.com/TRTT-VOYAGE/agent-browser
- **Metadata:** fork=true; public; not archived; default branch `main`; pushed `2026-12-26T05:58:18Z`; GitHub license metadata `Apache-2.0`.
- **Latest observed commit:** `91f05317614348d94fbaa8f7c7dd44d230040725`.
- **License evidence:** `LICENSE` exists in both; identical SHA `8226d363f88a734e52cc79ead7a5588cc55e76f7`; Apache License 2.0.
- **README:** fork SHA `a9274711b317ebcc3067f55582787680532f49dd`; upstream SHA `768bc9afd36f9fae971405f6b9fce9cb83f92f2b` — DIFFERS. Top original-owner attribution block: NOT FOUND.
- **Purpose / proposed TRTT use:** browser automation CLI for AI agents; reference only.
- **Lane:** UNASSIGNED; separate Fork camp.
- **Rights status:** LICENSE TEXT VERIFIED; README delta needs line-level review before any TRTT attribution.

### 11 — TRTT-VOYAGE/Agent-Reach

- **Original owner / upstream:** Panniantong · https://github.com/Panniantong/Agent-Reach
- **Fork:** https://github.com/TRTT-VOYAGE/Agent-Reach
- **Metadata:** fork=true; public; not archived; default branch `main`; pushed `2026-12-26T00:22:40Z`; GitHub license metadata `MIT`.
- **Latest observed commit:** `3a99292f0f79294ab0df1b4120fd596a851bdfae`.
- **License evidence:** `LICENSE` exists in both; identical SHA `85cfac9168cbcc87f55dc3939311e7f612e5c648`; MIT, copyright Agent Eyes.
- **README:** fork SHA `044aa0b32a8e4eac86951283f84bc71d0d17486d`; upstream SHA `9e166cbbd3a1555b627639c1b199c49ba2b45507` — DIFFERS. Top original-owner attribution block: NOT FOUND.
- **Purpose / proposed TRTT use:** one CLI for AI agents to read/search several public web platforms; reference only.
- **Lane:** UNASSIGNED; separate Fork camp.
- **Rights status:** LICENSE TEXT VERIFIED; README delta needs line-level review.

### 12 — TRTT-VOYAGE/agentfinder-catalog

- **Original owner / upstream:** GitHub, Inc. · https://github.com/github/agentfinder-catalog
- **Fork:** https://github.com/TRTT-VOYAGE/agentfinder-catalog
- **Metadata:** fork=true; public; not archived; default branch `main`; pushed `2026-12-26T00:00:22Z`; GitHub license metadata `MIT`.
- **Latest observed commit:** `7548fbd1fe5e02b3bb55ef2a5596c708ec84444c`.
- **License evidence:** `LICENSE` exists in both; identical SHA `28a50fa22639e32febe14e4ffc7a732b0ba8c90a`; MIT, copyright GitHub, Inc.
- **README:** fork SHA `d45f951212b0b8fe4f225eebaabcd1ce4d660588`; upstream SHA same — MATCH. Top original-owner attribution block: NOT FOUND.
- **Purpose / proposed TRTT use:** public catalog of resources discoverable by GitHub Copilot Agent Finder; reference only.
- **Lane:** UNASSIGNED; separate Fork camp.
- **Rights status:** LICENSE TEXT VERIFIED; preserve GitHub copyright and MIT notice.

### 13 — TRTT-VOYAGE/akaunting

- **Original owner / upstream:** Akaunting, Inc. · https://github.com/akaunting/akaunting
- **Fork:** https://github.com/TRTT-VOYAGE/akaunting
- **Metadata:** fork=true; public; not archived; default branch `master`; pushed `2026-12-25T22:15:02Z`; GitHub license metadata `NOASSERTION`.
- **Latest observed commit:** `af5810bace724041ae723cbe4af3fc8d74edc683`.
- **License evidence:** `LICENSE.txt` exists in both; identical SHA `5ae8f60a6f51a8add7865c896d4a960afe005095`. It is Business Source License 1.1 text; GitHub metadata does not classify it.
- **README:** fork SHA `ee7fbe044d8c9c9f03ed1fd03765265ca9f383b1`; upstream SHA `de441d0c81e3a4dd5114580f9c97663919390e49` — DIFFERS. Top original-owner attribution block: NOT FOUND.
- **Purpose / proposed TRTT use:** online accounting software; reference only.
- **Lane:** UNASSIGNED; separate Fork camp.
- **Rights status:** BLOCKED for reuse/modification until BSL 1.1 Additional Use Grant, Change Date and Change License terms are checked against the intended use. No permission inferred from the file's presence.

### 14 — TRTT-VOYAGE/analytics

- **Original owner / upstream:** Gökay Gürcan · https://github.com/jwasham/analytics
- **Fork:** https://github.com/TRTT-VOYAGE/analytics
- **Metadata:** fork=true; public; not archived; default branch `master`; pushed `2026-12-26T00:06:43Z`; GitHub license metadata `MIT`.
- **Latest observed commit:** `35f0027afce4da99de41186fb7da00155d10cb0a`.
- **License evidence:** `LICENSE` exists in both; identical SHA `8cdcbf31b964f0021448b4cb9aeb9a54b5584551`; MIT, copyright Gökay Gürcan.
- **README:** fork SHA `45a1a2de1ab539e8b2844e3742ec36ae1afb59ca`; upstream SHA same — MATCH. Top original-owner attribution block: NOT FOUND.
- **Purpose / proposed TRTT use:** general-purpose analytics beacon; reference only.
- **Lane:** UNASSIGNED; separate Fork camp.
- **Rights status:** LICENSE TEXT VERIFIED; preserve original copyright and MIT notice.

### 15 — TRTT-VOYAGE/angular

- **Original owner / upstream:** Angular / Google LLC · https://github.com/angular/angular
- **Fork:** https://github.com/TRTT-VOYAGE/angular
- **Metadata:** fork=true; public; not archived; default branch `main`; pushed `2026-12-25T22:11:37Z`; GitHub license metadata `MIT`.
- **Latest observed commit:** `225e13a2dadc304039ecc3a81961b4469ff991b6`.
- **License evidence:** `LICENSE` exists in both; identical SHA `5ec8e26b9eec0aa26838c4bfd32a260108524ad5`; MIT, copyright Google LLC.
- **README:** fork SHA `c1528944d08b5be8e2997e46a842b35fd998a11f`; upstream SHA same — MATCH. Top original-owner attribution block: NOT FOUND.
- **Purpose / proposed TRTT use:** web application development platform; reference only.
- **Lane:** UNASSIGNED; separate Fork camp.
- **Rights status:** LICENSE TEXT VERIFIED; preserve Google copyright and MIT notice.

### 16 — TRTT-VOYAGE/ant-design

- **Original owner / upstream:** Ant UED / Ant Design · https://github.com/ant-design/ant-design
- **Fork:** https://github.com/TRTT-VOYAGE/ant-design
- **Metadata:** fork=true; public; not archived; default branch `master`; pushed `2026-12-25T22:11:31Z`; GitHub license metadata `MIT`.
- **Latest observed commit:** `808e5de347b6db3a1bb63e34bf3026fe97582f79`.
- **License evidence:** `LICENSE` exists in both; identical SHA `9b563deb0073e49fbbba1067fb2cbdd5ad3453a4`; MIT, copyright Ant UED.
- **README:** fork SHA `fcb30914bd448cfdd7dbacadbc041509be1fe4f6`; upstream SHA `ee4de47750d788dd1e720a5d5967f6580b314116` — DIFFERS. Top original-owner attribution block: NOT FOUND.
- **Purpose / proposed TRTT use:** enterprise UI design language and React UI library; reference only.
- **Lane:** UNASSIGNED; separate Fork camp.
- **Rights status:** LICENSE TEXT VERIFIED; README delta needs line-level review.

### 17 — TRTT-VOYAGE/AntennaPod

- **Original owner / upstream:** AntennaPod contributors · https://github.com/AntennaPod/AntennaPod
- **Fork:** https://github.com/TRTT-VOYAGE/AntennaPod
- **Metadata:** fork=true; public; not archived; default branch `develop`; pushed `2026-12-25T22:16:27Z`; GitHub license metadata `GPL-3.0`.
- **Latest observed commit:** `b30d25c43cdea0c66a92b209f745baca371bfe26`.
- **License evidence:** `LICENSE` exists in both; identical SHA `0c780f71ed85dbd7605d1946312e2dc3fb36cf90`; GNU GPL v3.0.
- **README:** fork SHA `3d28694efa261cf98ad6bf24e8a9fad40f47731f`; upstream SHA same — MATCH. Top original-owner attribution block: NOT FOUND.
- **Purpose / proposed TRTT use:** podcast manager for Android; reference only.
- **Lane:** UNASSIGNED; separate Fork camp.
- **Rights status:** LICENSE TEXT VERIFIED; any distribution or derivative must follow GPL-3.0 obligations.

### 18 — TRTT-VOYAGE/app-store-compliance

- **Original owner / upstream:** mjmirza · https://github.com/mjmirza/app-store-compliance
- **Fork:** https://github.com/TRTT-VOYAGE/app-store-compliance
- **Metadata:** fork=true; public; not archived; default branch `main`; pushed `2026-12-26T05:52:57Z`; GitHub license metadata `NOASSERTION`.
- **Latest observed commit:** `550029386a27264bbbc9d46d0de5953af2f7568f`.
- **License evidence:** `LICENSE` exists in both; identical SHA `730face2d4869364421ce76ef1e128751f01a75b`; custom `OpenRoots Agent License 2.3`, LicenseRef-OpenRoots-ORA-2.3.
- **README:** fork SHA `d35d62a49db3b3755ba22c53a60817e87f2452db`; upstream SHA `2d3814fea763a04e3ea1482d9d23f52c28153419` — DIFFERS. Top original-owner attribution block: NOT FOUND.
- **Purpose / proposed TRTT use:** App Store and Google Play compliance playbook; reference only.
- **Lane:** UNASSIGNED; separate Fork camp.
- **Rights status:** BLOCKED pending review of the complete custom license terms and intended-use compatibility.

### 19 — TRTT-VOYAGE/ARTEX

- **Original owner / upstream:** BaaRai · https://github.com/BaaRai/ARTEX
- **Fork:** https://github.com/TRTT-VOYAGE/ARTEX
- **Metadata:** fork=true; public; not archived; default branch `main`; pushed `2026-12-26T05:56:21Z`; GitHub license metadata `AGPL-3.0`.
- **Latest observed commit:** `b3c19946daeb1b6c5e94cd46624340560ff80a5b`.
- **License evidence:** `LICENSE` exists in both; identical SHA `be3f7b28e564e7dd05eaf59d64adba1a4065ac0e`; GNU AGPL v3.0.
- **README:** fork SHA `e59e922a3bc93e8fefed13fcc53e92579dbb398c`; upstream SHA `85cdaae9b45095823d1961cd2111daa279dd1643` — DIFFERS. Top original-owner attribution block: NOT FOUND.
- **Purpose / proposed TRTT use:** autonomous penetration-testing system; reference only. No operational execution, integration or deployment is approved by this inventory.
- **Lane:** UNASSIGNED; separate Fork camp.
- **Rights status:** LICENSE TEXT VERIFIED; AGPL obligations apply. README delta needs line-level review.

### 20 — TRTT-VOYAGE/assembly-and-c

- **Original owner / upstream:** John Washam · https://github.com/jwasham/assembly-and-c
- **Fork:** https://github.com/TRTT-VOYAGE/assembly-and-c
- **Metadata:** fork=true; public; not archived; default branch `master`; pushed `2026-12-24T10:05:05Z`; GitHub license metadata is null.
- **Latest observed commit:** `02e3f28e864659d0710cfa5a37b217a74dbfd6be`.
- **License evidence:** root `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` and `COPYING.md` were not found in either fork or upstream. No license metadata. README presence is not a license grant.
- **README:** fork SHA `17c5a5baf4e0cd1f60db12d9b106d4651a05b8b7`; upstream SHA same — MATCH. Top original-owner attribution block: NOT FOUND.
- **Purpose / proposed TRTT use:** low-level programming / Assembly and C learning notes; reference only.
- **Lane:** UNASSIGNED; separate Fork camp.
- **Rights status:** BLOCKED — no license evidence. Do not copy, adapt or redistribute upstream material until rights are established.

## Batch 01 reconciliation

- **Child #21:** five verified Google ADK fork records, merged at `4af79d5040f625af2ad0655a5cd2bc065ceedd83`.
- **This Child PR:** 15 additional first-slice records, completing the first 20 identities in the 332-fork denominator.
- **Total first-slice identities documented:** 20/20 (5 + 15). This is documentation/provenance accounting, not technical integration or code-care completion.
- **README present:** 15/15 fork + upstream pairs readable.
- **README byte-identical to upstream:** 7/15. README differs: 8/15; line-level differences have not been attributed and remain NOT TESTED.
- **Prominent original-owner attribution at top:** not found in the inspected first 1,200 characters of all 15 fork READMEs. No README was edited.
- **License file evidence:** 14/15 have a license text file in both fork and upstream; 13 are byte-identical, 1 has a copyright-holder discrepancy (agency-agents), and 1 has no discovered license file or metadata (`assembly-and-c`). Of the identical files, AFFiNE is multi-component/custom, akaunting is Business Source License 1.1, and app-store-compliance is OpenRoots Agent License 2.3; all three remain BLOCKED for reuse until their full terms are reviewed.
- **No fork was modified; no upstream interaction occurred.**
- **No repository, folder, file, license or README was deleted or overwritten.**
- **Admission / care:** all 15 are identity/provenance records only. No one is assigned to a Hub/Team, Kismis or Saffron; no fork is marked code-care complete.

## NEXT SEED — same Fork Bridge wave

- **Next task:** begin the next 20-fork identity slice (fork records 21–40) only after this Child PR merges; repeat live metadata, exact parent, current default branch/commit evidence, README attribution and actual license-file checks.
- **Target repository:** `TRTT-VOYAGE/TRTT-OPEN-SOURCE-CONTINUATION`.
- **Why:** first 20 fork identities now have a Bridge ledger split across Child #21 and this Child PR; continue sequentially without mixing fork camp with the 106 native repositories.
- **Wave:** Fork Bridge Wave 1. Keep unclear rights BLOCKED and upstream read-only.
