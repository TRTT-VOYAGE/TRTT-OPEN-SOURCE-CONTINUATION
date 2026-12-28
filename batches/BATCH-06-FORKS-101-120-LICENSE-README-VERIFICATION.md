# Fork Bridge Batch 06 — Fork records 101–120: license and README verification

**Owner:** Abu Taher / TRTT-VOYAGE  
**Parent / execution ledger:** [CORE Mother #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682)  
**Sequential Bridge predecessor:** [Child PR #26 — records 81–100](https://github.com/TRTT-VOYAGE/TRTT-OPEN-SOURCE-CONTINUATION/pull/26)  
**Batch:** 06 · **Records:** 20 · **Fork sequence:** 101–120 of 332  
**Evidence date:** 2026-12-28  
**Scope:** live fork identity, canonical upstream provenance, current default-branch HEAD, root README comparison and actual license-file evidence. Evidence-only; no code reuse, modification, runtime integration or support-team assignment is approved.

## Batch result

- **20/20** TRTT-VOYAGE repositories re-fetched: public, `fork=true`, not archived.
- **20/20** canonical upstream parents, fork default branches and current fork HEADs recorded.
- **14/20** have license evidence in both fork and upstream with byte-identical license text. This includes the dual-license split in `github/docs` (CC-BY-4.0 for documentation and MIT for code).
- **6/20** remain **DEFERRED / BLOCKED for reuse**: two missing root license files (`docker-ghost-template`, `docker-nuke`), one mixed/custom license mismatch (`dsh-our-free-model`), one missing license file (`erp-cleaner`), one README-only license declaration without an actual license file (`erp-pdf-invoice`), and one missing license file (`ExData_Plotting1`).
- **20/20** fork/upstream README pairs readable: **17 MATCH**, **3 DIFFER** (`dsh-our-free-model`, `ECC`, `element-bend-libs`).
- **0/20** README files contain the complete required prominent original-owner + upstream + respect/attribution block in the first 1,200 characters.
- README differences were classified by byte equality only; line-level authorship/delta analysis is **NOT TESTED**.
- No fork or upstream repository, file, branch, issue, PR, folder, license, README or code was modified. No upstream interaction occurred.

## Method and evidence boundary

1. Re-fetched live GitHub repository metadata for each TRTT fork and canonical upstream.
2. Verified owner `TRTT-VOYAGE`, `fork=true`, public visibility, non-archived state, canonical parent/source, fork default branch and current fork default-branch HEAD.
3. Read the root README from both default branches. MATCH/DIFFER is full-text byte equality, not semantic equivalence.
4. Read actual license files on both sides. A matching license text is evidence of the recorded license document, not legal clearance for a particular use or approval to reuse code.
5. Where license evidence is missing, mixed, custom, or ambiguous, the record remains DEFERRED / BLOCKED. No code copy, adaptation, redistribution or execution is approved by this batch.
6. No attribution repair was attempted. Any future README update must be additive, preserve upstream material, and clearly separate TRTT-authored additions.

## Records 101–120

### 101 — TRTT-VOYAGE/docker-ghost-template
- **Original owner / upstream:** jwasham · https://github.com/jwasham/docker-ghost-template
- **Fork:** https://github.com/TRTT-VOYAGE/docker-ghost-template
- **Metadata:** fork=true; public; not archived; fork/upstream default `master`; GitHub license metadata absent.
- **Current fork HEAD:** `ab9e44695a165b014e2b8d280b1960eb564aa3fe`.
- **License evidence:** no root LICENSE/COPYING/NOTICE file found in checked fork or upstream root listings; no GitHub license metadata. **DEFERRED / BLOCKED**. [Fork](https://github.com/TRTT-VOYAGE/docker-ghost-template) · [Upstream](https://github.com/jwasham/docker-ghost-template).
- **README:** `README.md` readable; MATCH (5,298 bytes). Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** provenance/catalog reference only; no Docker template reuse or deployment approved. **Lane:** UNASSIGNED — support reference only.

### 102 — TRTT-VOYAGE/docker-nuke
- **Original owner / upstream:** jwasham · https://github.com/jwasham/docker-nuke
- **Fork:** https://github.com/TRTT-VOYAGE/docker-nuke
- **Metadata:** fork=true; public; not archived; fork/upstream default `master`; GitHub license metadata absent.
- **Current fork HEAD:** `d84a6fd2386e1ac30688e796479f574e28a841d6`.
- **License evidence:** no root LICENSE/COPYING/NOTICE file found in checked fork or upstream root listings; no GitHub license metadata. **DEFERRED / BLOCKED**. [Fork](https://github.com/TRTT-VOYAGE/docker-nuke) · [Upstream](https://github.com/jwasham/docker-nuke).
- **README:** `README.md` readable; MATCH (323 bytes). Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** identity/provenance reference only. The README describes a destructive Docker cleanup script; do not execute or adopt it. **Lane:** UNASSIGNED — support reference only.

### 103 — TRTT-VOYAGE/docs
- **Original owner / upstream:** github · https://github.com/github/docs
- **Fork:** https://github.com/TRTT-VOYAGE/docs
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license metadata `CC-BY-4.0`.
- **Current fork HEAD:** `7ae9b1aa61cd89ab8b783c48c8aebf71ec4c74a4`.
- **License evidence:** `LICENSE` (CC-BY-4.0, documentation) and `LICENSE-CODE` (MIT, code) both present in fork/upstream and byte-identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/docs/blob/main/LICENSE) · [Upstream LICENSE](https://github.com/github/docs/blob/main/LICENSE) · [Fork LICENSE-CODE](https://github.com/TRTT-VOYAGE/docs/blob/main/LICENSE-CODE) · [Upstream LICENSE-CODE](https://github.com/github/docs/blob/main/LICENSE-CODE).
- **README:** `README.md` readable; MATCH (2,327 bytes). Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** documentation-source provenance/reference only; keep documentation and code license scopes distinct. **Lane:** UNASSIGNED — support reference only.

### 104 — TRTT-VOYAGE/dolibarr
- **Original owner / upstream:** Dolibarr · https://github.com/Dolibarr/dolibarr
- **Fork:** https://github.com/TRTT-VOYAGE/dolibarr
- **Metadata:** fork=true; public; not archived; fork/upstream default `develop`; GitHub license metadata `GPL-3.0`.
- **Current fork HEAD:** `78b789501d6f7f9f6decbcb9231163c75060b8e6`.
- **License evidence:** `COPYING` — GNU GPL v3; fork/upstream text identical. [Fork COPYING](https://github.com/TRTT-VOYAGE/dolibarr/blob/develop/COPYING) · [Upstream COPYING](https://github.com/Dolibarr/dolibarr/blob/develop/COPYING).
- **README:** `README.md` readable; MATCH (13,025 bytes). Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** ERP/CRM project provenance reference only; no code reuse or deployment approved. **Lane:** UNASSIGNED — support reference only.

### 105 — TRTT-VOYAGE/dotfiles
- **Original owner / upstream:** lewagon · https://github.com/lewagon/dotfiles
- **Fork:** https://github.com/TRTT-VOYAGE/dotfiles
- **Metadata:** fork=true; public; not archived; fork/upstream default `master`; GitHub license metadata `MIT`.
- **Current fork HEAD:** `21dccebe27014d3da7a10567d7b5402056c9b15d`.
- **License evidence:** `LICENSE` — MIT; fork/upstream text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/dotfiles/blob/master/LICENSE) · [Upstream LICENSE](https://github.com/lewagon/dotfiles/blob/master/LICENSE).
- **README:** `README.md` readable; MATCH (203 bytes). Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** developer-environment provenance/reference only; no dotfile adoption approved. **Lane:** UNASSIGNED — support reference only.

### 106 — TRTT-VOYAGE/dsh-our-free-model
- **Original owner / upstream:** Ebony-Vinyl · https://github.com/Ebony-Vinyl/dsh-our-free-model
- **Fork:** https://github.com/TRTT-VOYAGE/dsh-our-free-model
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license metadata `NOASSERTION`.
- **Current fork HEAD:** `2e047b6285b4b0b21828977d68654cbff0163d3f`.
- **License evidence:** root `LICENSE` is a mixed license/provenance document with MIT and separate RTK Apache-2.0 terms. Fork and upstream files are NOT byte-identical (fork 14,175 bytes; upstream 82,712 bytes). **DEFERRED / BLOCKED** pending file/path-level rights and provenance mapping. [Fork LICENSE](https://github.com/TRTT-VOYAGE/dsh-our-free-model/blob/main/LICENSE) · [Upstream LICENSE](https://github.com/Ebony-Vinyl/dsh-our-free-model/blob/main/LICENSE).
- **README:** `README.md` readable; DIFFER (48,889 bytes). Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** provenance-only reference; no code reuse, adaptation or execution. **Lane:** UNASSIGNED — support reference only.

### 107 — TRTT-VOYAGE/ECC
- **Original owner / upstream:** affaan-m · https://github.com/affaan-m/ECC
- **Fork:** https://github.com/TRTT-VOYAGE/ECC
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license metadata `MIT`.
- **Current fork HEAD:** `4243eae57b2bf999de157c2e5e75ca01624d1833`.
- **License evidence:** `LICENSE` — MIT; fork/upstream text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/ECC/blob/main/LICENSE) · [Upstream LICENSE](https://github.com/affaan-m/ECC/blob/main/LICENSE).
- **README:** `README.md` readable; DIFFER (118,348 bytes). Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** agent-harness project provenance/reference only; README delta attribution NOT TESTED. **Lane:** UNASSIGNED — support reference only.

### 108 — TRTT-VOYAGE/edgetunnel
- **Original owner / upstream:** zizifn · https://github.com/zizifn/edgetunnel
- **Fork:** https://github.com/TRTT-VOYAGE/edgetunnel
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license metadata `GPL-2.0`.
- **Current fork HEAD:** `dc8e72bf0b1e57b4e6577c7da5618652ea128c3f`.
- **License evidence:** `LICENSE` — GNU GPL v2; fork/upstream text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/edgetunnel/blob/main/LICENSE) · [Upstream LICENSE](https://github.com/zizifn/edgetunnel/blob/main/LICENSE).
- **README:** `README.md` readable (7 bytes, only a separator); MATCH. Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** provenance-only record; no tunnel deployment or code reuse approved. **Lane:** UNASSIGNED — support reference only.

### 109 — TRTT-VOYAGE/element-bend-libs
- **Original owner / upstream:** jonasporto · https://github.com/jonasporto/element-bend-libs
- **Fork:** https://github.com/TRTT-VOYAGE/element-bend-libs
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license metadata `NOASSERTION`.
- **Current fork HEAD:** `4a7cee377aee125c2035332a7647688efa9c1e86`.
- **License evidence:** `LICENSE` begins with `SPDX-License-Identifier: Apache-2.0`; fork/upstream text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/element-bend-libs/blob/main/LICENSE) · [Upstream LICENSE](https://github.com/jonasporto/element-bend-libs/blob/main/LICENSE).
- **README:** `README.md` readable; DIFFER (3,219 bytes). Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** Bend library provenance/reference only; no package reuse approved. **Lane:** UNASSIGNED — support reference only.

### 110 — TRTT-VOYAGE/employee-switching
- **Original owner / upstream:** wp-erp · https://github.com/wp-erp/employee-switching
- **Fork:** https://github.com/TRTT-VOYAGE/employee-switching
- **Metadata:** fork=true; public; not archived; fork/upstream default `master`; GitHub license metadata `GPL-2.0`.
- **Current fork HEAD:** `170f7e12b047645ca65357c4eb5a6f4c3acb31cd`.
- **License evidence:** `LICENSE` — GNU GPL v2; fork/upstream text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/employee-switching/blob/master/LICENSE) · [Upstream LICENSE](https://github.com/wp-erp/employee-switching/blob/master/LICENSE).
- **README:** `readme.txt` readable; MATCH (28 bytes). Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** WordPress ERP plugin provenance/reference only; no code reuse approved. **Lane:** UNASSIGNED — support reference only.

### 111 — TRTT-VOYAGE/enums
- **Original owner / upstream:** archtechx · https://github.com/archtechx/enums
- **Fork:** https://github.com/TRTT-VOYAGE/enums
- **Metadata:** fork=true; public; not archived; fork/upstream default `master`; GitHub license metadata `MIT`.
- **Current fork HEAD:** `501d502f3d3504b32aa4849e2c5b3b4511122c56`.
- **License evidence:** `LICENSE` — MIT; fork/upstream text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/enums/blob/master/LICENSE) · [Upstream LICENSE](https://github.com/archtechx/enums/blob/master/LICENSE).
- **README:** `README.md` readable; MATCH (11,864 bytes). Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** PHP enum-helper provenance/reference only; no package reuse approved. **Lane:** UNASSIGNED — support reference only.

### 112 — TRTT-VOYAGE/erp-api
- **Original owner / upstream:** wp-erp · https://github.com/wp-erp/erp-api
- **Fork:** https://github.com/TRTT-VOYAGE/erp-api
- **Metadata:** fork=true; public; not archived; fork/upstream default `master`; GitHub license metadata `GPL-2.0`.
- **Current fork HEAD:** `6a6e3c39476ceeb5e9ea939399999813d2296a5d`.
- **License evidence:** `LICENSE` — GNU GPL v2; fork/upstream text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/erp-api/blob/master/LICENSE) · [Upstream LICENSE](https://github.com/wp-erp/erp-api/blob/master/LICENSE).
- **README:** `README.md` readable; MATCH (104 bytes). Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** ERP API documentation provenance only; no code reuse or API integration approved. **Lane:** UNASSIGNED — support reference only.

### 113 — TRTT-VOYAGE/erp-cleaner
- **Original owner / upstream:** wp-erp · https://github.com/wp-erp/erp-cleaner
- **Fork:** https://github.com/TRTT-VOYAGE/erp-cleaner
- **Metadata:** fork=true; public; not archived; fork/upstream default `master`; GitHub license metadata `NOASSERTION`.
- **Current fork HEAD:** `dea9ba366b5468a1dbb3bfcc6650d18bddf89c01`.
- **License evidence:** no root LICENSE/COPYING/NOTICE file found in checked fork or upstream root listings; no GitHub license metadata. **DEFERRED / BLOCKED**. [Fork](https://github.com/TRTT-VOYAGE/erp-cleaner) · [Upstream](https://github.com/wp-erp/erp-cleaner).
- **README:** `readme.md` readable; MATCH (270 bytes). It describes deleting data created by WP ERP; no execution or adoption approved. Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** identity/provenance reference only; do not execute destructive behavior. **Lane:** UNASSIGNED — support reference only.

### 114 — TRTT-VOYAGE/erp-pdf-invoice
- **Original owner / upstream:** wp-erp · https://github.com/wp-erp/erp-pdf-invoice
- **Fork:** https://github.com/TRTT-VOYAGE/erp-pdf-invoice
- **Metadata:** fork=true; public; not archived; fork/upstream default `master`; GitHub license metadata absent.
- **Current fork HEAD:** `089053499050ce08e8d6c7285787e39721c4c276`.
- **License evidence:** no root LICENSE/COPYING/NOTICE file found in checked fork or upstream root listings. README contains a GPLv2 / GPLv2-or-later declaration, but README text is not an actual license file. **DEFERRED / BLOCKED** pending license document verification. [Fork](https://github.com/TRTT-VOYAGE/erp-pdf-invoice) · [Upstream](https://github.com/wp-erp/erp-pdf-invoice).
- **README:** `readme.txt` readable; MATCH (1,634 bytes). Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** WordPress ERP invoice plugin provenance only; no code reuse or distribution approved. **Lane:** UNASSIGNED — support reference only.

### 115 — TRTT-VOYAGE/erp-utils
- **Original owner / upstream:** wp-erp · https://github.com/wp-erp/erp-utils
- **Fork:** https://github.com/TRTT-VOYAGE/erp-utils
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license metadata `GPL-2.0`.
- **Current fork HEAD:** `c432bbcedc07d7196b3859abbd7ce476bdba9aec`.
- **License evidence:** `LICENSE` — GNU GPL v2; fork/upstream text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/erp-utils/blob/main/LICENSE) · [Upstream LICENSE](https://github.com/wp-erp/erp-utils/blob/main/LICENSE).
- **README:** `README.md` readable; MATCH (65 bytes). Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** WP ERP utility provenance/reference only; no code reuse approved. **Lane:** UNASSIGNED — support reference only.

### 116 — TRTT-VOYAGE/erpnext
- **Original owner / upstream:** frappe · https://github.com/frappe/erpnext
- **Fork:** https://github.com/TRTT-VOYAGE/erpnext
- **Metadata:** fork=true; public; not archived; fork/upstream default `develop`; GitHub license metadata `GPL-3.0`.
- **Current fork HEAD:** `2cce4ceeff4392923bebb037510b827dc22993de`.
- **License evidence:** `license.txt` — GNU GPL v3; fork/upstream text identical. [Fork license.txt](https://github.com/TRTT-VOYAGE/erpnext/blob/develop/license.txt) · [Upstream license.txt](https://github.com/frappe/erpnext/blob/develop/license.txt).
- **README:** `README.md` readable; MATCH (7,438 bytes). Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** ERPNext provenance/reference only; no ERP platform reuse or production deployment approved. **Lane:** UNASSIGNED — support reference only.

### 117 — TRTT-VOYAGE/espocrm
- **Original owner / upstream:** espocrm · https://github.com/espocrm/espocrm
- **Fork:** https://github.com/TRTT-VOYAGE/espocrm
- **Metadata:** fork=true; public; not archived; fork/upstream default `master`; GitHub license metadata `AGPL-3.0`.
- **Current fork HEAD:** `996bc143343677c1858d81c6d5302ea925d97629`.
- **License evidence:** `LICENSE.txt` — GNU AGPL v3; fork/upstream text identical. [Fork LICENSE.txt](https://github.com/TRTT-VOYAGE/espocrm/blob/master/LICENSE.txt) · [Upstream LICENSE.txt](https://github.com/espocrm/espocrm/blob/master/LICENSE.txt).
- **README:** `README.md` readable; MATCH (5,293 bytes). Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** CRM platform provenance/reference only; AGPL obligations require separate use-scope review before any future adaptation. **Lane:** UNASSIGNED — support reference only.

### 118 — TRTT-VOYAGE/eu-air-traffic
- **Original owner / upstream:** swadhinbiswas · https://github.com/swadhinbiswas/eu-air-traffic
- **Fork:** https://github.com/TRTT-VOYAGE/eu-air-traffic
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license metadata `MIT`.
- **Current fork HEAD:** `49481e0c6074d4bcdb5682691767c0a801316eb4`.
- **License evidence:** `LICENSE` — MIT; fork/upstream text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/eu-air-traffic/blob/main/LICENSE) · [Upstream LICENSE](https://github.com/swadhinbiswas/eu-air-traffic/blob/main/LICENSE).
- **README:** `README.md` readable; MATCH (21,330 bytes). Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** EU air-traffic data pipeline provenance/reference only; no external data connection, collection or deployment approved. **Lane:** UNASSIGNED — support reference only.

### 119 — TRTT-VOYAGE/ExData_Plotting1
- **Original owner / upstream:** rdpeng · https://github.com/rdpeng/ExData_Plotting1
- **Fork:** https://github.com/TRTT-VOYAGE/ExData_Plotting1
- **Metadata:** fork=true; public; not archived; fork/upstream default `master`; GitHub license metadata absent.
- **Current fork HEAD:** `73fe5c675a2db951b302bfd68524bf7a56094d46`.
- **License evidence:** no root LICENSE/COPYING/NOTICE file found in checked fork or upstream root listings; no GitHub license metadata. **DEFERRED / BLOCKED**. [Fork](https://github.com/TRTT-VOYAGE/ExData_Plotting1) · [Upstream](https://github.com/rdpeng/ExData_Plotting1).
- **README:** `README.md` readable; MATCH (4,254 bytes). Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** course-assignment provenance reference only; no data/code reuse approved. **Lane:** UNASSIGNED — support reference only.

### 120 — TRTT-VOYAGE/financial-services
- **Original owner / upstream:** anthropics · https://github.com/anthropics/financial-services
- **Fork:** https://github.com/TRTT-VOYAGE/financial-services
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license metadata `Apache-2.0`.
- **Current fork HEAD:** `69007c749e988d71fe690fbab86ad46eb5664d7e`.
- **License evidence:** `LICENSE` — Apache License 2.0; fork/upstream text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/financial-services/blob/main/LICENSE) · [Upstream LICENSE](https://github.com/anthropics/financial-services/blob/main/LICENSE).
- **README:** `README.md` readable; MATCH (15,781 bytes). Required top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** financial-services agent/connector reference only; no financial data access, tool execution, code reuse or production use approved. **Lane:** UNASSIGNED — support reference only.

## Deferred queue — continue independently; do not remove from denominator

1. **docker-ghost-template** — no actual license file or GitHub license metadata.
2. **docker-nuke** — no actual license file or GitHub license metadata.
3. **dsh-our-free-model** — mixed license/provenance file differs substantially between fork and upstream; path-level mapping required.
4. **erp-cleaner** — no actual license file or GitHub license metadata.
5. **erp-pdf-invoice** — README declares GPLv2-or-later, but no actual license document found.
6. **ExData_Plotting1** — no actual license file or GitHub license metadata.

All six remain within the 332-fork denominator. DEFERRED does not mean removed, rejected or reuse-approved. Keep them for a separate end-of-wave rights batch.

## Privacy and safety

- This public batch contains only 20 repositories independently re-fetched as public. No private repository name, URL, identifier, content or metadata is included.
- Upstream repositories were read-only provenance sources. No upstream issue, PR, branch, commit, discussion or maintainer contact occurred.
- No fork or upstream file was modified. No repository, folder, file, license, README, branch or historical record was deleted.
- All entries remain in the separate Fork camp with support lane `UNASSIGNED`; no Hub/Team/Kismis/Saffron membership is implied.

## NEXT SEED — same Fork Bridge Wave 1

- **Task:** verify fork records **121–140**.
- **Target:** `TRTT-VOYAGE/TRTT-OPEN-SOURCE-CONTINUATION`.
- **Reason:** records 101–120 are documented as one 20-fork Child batch. Continue sequentially; keep unknown/custom rights deferred and proceed with independently verified records.
- **Parent:** CORE Mother #682.
- **Merge boundary:** squash merge only after exact-head verification, the batch artifact CI validation, and all applicable GitHub-enforced gates pass. Missing, skipped, pending, failed or zero-check evidence is not PASS.
