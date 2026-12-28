# Fork Bridge Batch 05 — Fork records 81–100: license and README verification

**Owner:** Abu Taher / TRTT-VOYAGE  
**Parent / execution ledger:** [CORE Mother #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682)  
**Bridge law:** [FORK-BRIDGE-LAW.md](../governance/FORK-BRIDGE-LAW.md)  
**Batch:** 05 · **Records:** 20 · **Fork sequence:** 81–100 of 332  
**Evidence date:** 2026-12-28  
**Scope:** live fork identity, upstream provenance, current default-branch HEAD, root README and actual license-file evidence. This is documentation/provenance only; it is not code reuse approval, care work, Hub/Team assignment, or runtime integration.

## Batch result

- **20/20** TRTT-VOYAGE repositories re-fetched: public, active, `fork=true`, not archived.
- **20/20** canonical upstream parents and original owner logins verified from live repository metadata.
- **20/20** fork default branches and current branch HEAD SHAs recorded.
- **17/20** license texts found in both fork and upstream and byte-identical. Fifteen identify standard SPDX licenses; two contain custom/restricted terms and remain reuse-BLOCKED pending scope review.
- **3/20** have no license file/metadata evidence in checked root paths and remain DEFERRED/BLOCKED for reuse.
- **19/20** README pairs readable: **12 MATCH**, **7 DIFFER**, **1 NOT FOUND**. README equality is byte-level; line-level attribution of differences is NOT TESTED.
- **0/19** readable fork READMEs contain the required prominent original-owner/upstream attribution block in the first 1,200 characters.
- No fork or upstream repository, README, license, code, branch, issue, PR, folder, or default branch was modified. No upstream contact or interaction occurred.

## Method and evidence boundary

1. Re-fetched GitHub repository metadata for each TRTT fork and canonical upstream.
2. Verified fork owner, `fork=true`, public visibility, non-archived state, parent/source, fork default branch, and current default-branch commit SHA.
3. Read the root README from both default branches. README equality is full-text byte equality where both files were available.
4. Read actual license text from both sides. “License text identical” means the fetched fork and upstream license-file contents were equal. GitHub's `NOASSERTION` metadata is not treated as a license; actual license text takes precedence for identifying the document, while custom restrictions remain subject to separate rights review.
5. A missing or restrictive license is not permission. All DEFERRED/BLOCKED entries are retained as evidence-only records; do not copy, adapt, redistribute, or execute upstream code on their basis.
6. No README attribution repair was attempted. Any future README work must be a separate additive change, preserving original content and clearly separating TRTT-authored additions.

## Records 81–100

### 81 — TRTT-VOYAGE/Decepticon
- **Original owner / upstream:** BitterSecurity · https://github.com/BitterSecurity/Decepticon
- **Fork:** https://github.com/TRTT-VOYAGE/Decepticon
- **Metadata:** fork=true; public; not archived; fork default `main`; upstream default `main`; GitHub license metadata `Apache-2.0`.
- **Current fork HEAD:** `36a71022d28a3a31ae3441cfa0a2e3628a751a19`.
- **License evidence:** fork/upstream `LICENSE` — Apache License 2.0; text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/Decepticon/blob/main/LICENSE) · [Upstream LICENSE](https://github.com/BitterSecurity/Decepticon/blob/main/LICENSE).
- **README:** `README.md` readable; DIFFER. Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** provenance and security-research catalog reference only; no tool execution, source reuse, or operational deployment approved. **Lane:** UNASSIGNED — support reference only.
- **Rights:** LICENSE TEXT VERIFIED; preserve Apache notices. README delta attribution NOT TESTED.

### 82 — TRTT-VOYAGE/DeepInfer
- **Original owner / upstream:** deepseek-ai · https://github.com/deepseek-ai/DeepInfer
- **Fork:** https://github.com/TRTT-VOYAGE/DeepInfer
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license `Apache-2.0`.
- **Current fork HEAD:** `6b39db8af59bea88d88a5336c12706f9d06d49d3`.
- **License evidence:** fork/upstream `LICENSE` — Apache License 2.0; text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/DeepInfer/blob/main/LICENSE) · [Upstream LICENSE](https://github.com/deepseek-ai/DeepInfer/blob/main/LICENSE).
- **README:** `README.md` readable; MATCH. Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** inference-framework provenance/reference only; no code reuse approved. **Lane:** UNASSIGNED — support reference only.
- **Rights:** LICENSE TEXT VERIFIED; preserve Apache notices.

### 83 — TRTT-VOYAGE/deepseek-harness
- **Original owner / upstream:** deepseek-ai · https://github.com/deepseek-ai/deepseek-harness
- **Fork:** https://github.com/TRTT-VOYAGE/deepseek-harness
- **Metadata:** fork=true; public; not archived; fork/upstream default `master`; GitHub license `MIT`.
- **Current fork HEAD:** `0b20fe53fed25d2ef72e6deb24afe1122605c10c`.
- **License evidence:** fork/upstream `LICENSE` — MIT; text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/deepseek-harness/blob/master/LICENSE) · [Upstream LICENSE](https://github.com/deepseek-ai/deepseek-harness/blob/master/LICENSE).
- **README:** `README.md` readable; MATCH. Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** agent-harness provenance/reference only; safety notice and local scope review required before any future evaluation. **Lane:** UNASSIGNED — support reference only.
- **Rights:** LICENSE TEXT VERIFIED; preserve MIT notice.

### 84 — TRTT-VOYAGE/deepseek-recipe
- **Original owner / upstream:** deepseek-ai · https://github.com/deepseek-ai/deepseek-recipe
- **Fork:** https://github.com/TRTT-VOYAGE/deepseek-recipe
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license `MIT`.
- **Current fork HEAD:** `1d480262d64e2fcda9639c194b99aee6a52c1571`.
- **License evidence:** fork/upstream `LICENSE` — MIT; text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/deepseek-recipe/blob/main/LICENSE) · [Upstream LICENSE](https://github.com/deepseek-ai/deepseek-recipe/blob/main/LICENSE).
- **README:** `README.md` readable; MATCH. Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** API-format and tokenizer-adapter provenance/reference only; no code reuse approved. **Lane:** UNASSIGNED — support reference only.
- **Rights:** LICENSE TEXT VERIFIED; preserve MIT notice.

### 85 — TRTT-VOYAGE/DeepSelect
- **Original owner / upstream:** deepseek-ai · https://github.com/deepseek-ai/DeepSelect
- **Fork:** https://github.com/TRTT-VOYAGE/DeepSelect
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license `MIT`.
- **Current fork HEAD:** `4b7bbe5d74d78badab635f1dc2298699b203be86`.
- **License evidence:** fork/upstream `LICENSE` — MIT; text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/DeepSelect/blob/main/LICENSE) · [Upstream LICENSE](https://github.com/deepseek-ai/DeepSelect/blob/main/LICENSE).
- **README:** `README.md` readable; MATCH. Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** TopK-kernel provenance/reference only; no accelerator execution or code reuse approved. **Lane:** UNASSIGNED — support reference only.
- **Rights:** LICENSE TEXT VERIFIED; preserve MIT notice.

### 86 — TRTT-VOYAGE/DeepTutor
- **Original owner / upstream:** HKUDS · https://github.com/HKUDS/DeepTutor
- **Fork:** https://github.com/TRTT-VOYAGE/DeepTutor
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license `Apache-2.0`.
- **Current fork HEAD:** `6af33240ce0b41331c8970a40cdf7812b0426a33`.
- **License evidence:** fork/upstream `LICENSE` — Apache License 2.0; text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/DeepTutor/blob/main/LICENSE) · [Upstream LICENSE](https://github.com/HKUDS/DeepTutor/blob/main/LICENSE).
- **README:** `README.md` readable; DIFFER. Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** tutoring-system provenance/reference only; README differences need line-level review before any care work. **Lane:** UNASSIGNED — support reference only.
- **Rights:** LICENSE TEXT VERIFIED; preserve Apache notices. README delta attribution NOT TESTED.

### 87 — TRTT-VOYAGE/DefinitelyTyped
- **Original owner / upstream:** DefinitelyTyped · https://github.com/DefinitelyTyped/DefinitelyTyped
- **Fork:** https://github.com/TRTT-VOYAGE/DefinitelyTyped
- **Metadata:** fork=true; public; not archived; fork/upstream default `master`; GitHub license metadata `NOASSERTION`.
- **Current fork HEAD:** `9c1e0ea6eb8eb522b0a6a54002a290d81c8cfb4a`.
- **License evidence:** fork/upstream `LICENSE` — actual text states MIT; text identical. GitHub metadata remains `NOASSERTION`. [Fork LICENSE](https://github.com/TRTT-VOYAGE/DefinitelyTyped/blob/master/LICENSE) · [Upstream LICENSE](https://github.com/DefinitelyTyped/DefinitelyTyped/blob/master/LICENSE).
- **README:** `README.md` readable; DIFFER. Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** TypeScript type-definition provenance/reference only; per-definition contributor notices must remain intact. **Lane:** UNASSIGNED — support reference only.
- **Rights:** LICENSE TEXT VERIFIED as MIT from file text; metadata mismatch recorded; preserve all per-file notices. README delta attribution NOT TESTED.

### 88 — TRTT-VOYAGE/demand
- **Original owner / upstream:** ever-co · https://github.com/ever-co/demand
- **Fork:** https://github.com/TRTT-VOYAGE/demand
- **Metadata:** fork=true; public; not archived; fork/upstream default `develop`; GitHub license `AGPL-3.0`.
- **Current fork HEAD:** `5a8dfa7af308c5961261761f95074dce8277fda7`.
- **License evidence:** fork/upstream `LICENSE` — GNU AGPL v3; text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/demand/blob/develop/LICENSE) · [Upstream LICENSE](https://github.com/ever-co/demand/blob/develop/LICENSE).
- **README:** `README.md` readable; MATCH. Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** open-commerce platform provenance/reference only; AGPL obligations require separate architecture/use review before any integration. **Lane:** UNASSIGNED — support reference only.
- **Rights:** LICENSE TEXT VERIFIED; no reuse decision made.

### 89 — TRTT-VOYAGE/deno
- **Original owner / upstream:** denoland · https://github.com/denoland/deno
- **Fork:** https://github.com/TRTT-VOYAGE/deno
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license `MIT`.
- **Current fork HEAD:** `8096f24dfbcfaf266fba9de891cb02f27e92d69f`.
- **License evidence:** fork/upstream `LICENSE.md` — MIT; text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/deno/blob/main/LICENSE.md) · [Upstream LICENSE](https://github.com/denoland/deno/blob/main/LICENSE.md).
- **README:** `README.md` readable; MATCH. Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** runtime provenance/reference only; no runtime installation or code reuse approved. **Lane:** UNASSIGNED — support reference only.
- **Rights:** LICENSE TEXT VERIFIED; preserve MIT notice.

### 90 — TRTT-VOYAGE/deployment-tracker
- **Original owner / upstream:** github · https://github.com/github/deployment-tracker
- **Fork:** https://github.com/TRTT-VOYAGE/deployment-tracker
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license `MIT`.
- **Current fork HEAD:** `c81e5c877a94d77129c4acdf53e4c454675847c3`.
- **License evidence:** fork/upstream `LICENSE.txt` — MIT; text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/deployment-tracker/blob/main/LICENSE.txt) · [Upstream LICENSE](https://github.com/github/deployment-tracker/blob/main/LICENSE.txt).
- **README:** `README.md` readable; MATCH. Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** deployment metadata-controller provenance/reference only; no deployment or production integration approved. **Lane:** UNASSIGNED — support reference only.
- **Rights:** LICENSE TEXT VERIFIED; preserve MIT notice.

### 91 — TRTT-VOYAGE/DeskcommCRM
- **Original owner / upstream:** melgarafael · https://github.com/melgarafael/DeskcommCRM
- **Fork:** https://github.com/TRTT-VOYAGE/DeskcommCRM
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license `MIT`.
- **Current fork HEAD:** `de900cc9379735b5034cb039ac24b776571deaf5`.
- **License evidence:** fork/upstream `LICENSE` — MIT; text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/DeskcommCRM/blob/main/LICENSE) · [Upstream LICENSE](https://github.com/melgarafael/DeskcommCRM/blob/main/LICENSE).
- **README:** `README.md` readable; DIFFER. Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** CRM product provenance/reference only; README delta needs line-level review before care. **Lane:** UNASSIGNED — support reference only.
- **Rights:** LICENSE TEXT VERIFIED; preserve MIT notice. README delta attribution NOT TESTED.

### 92 — TRTT-VOYAGE/developer-roadmap
- **Original owner / upstream:** nilbuild · https://github.com/nilbuild/developer-roadmap
- **Fork:** https://github.com/TRTT-VOYAGE/developer-roadmap
- **Metadata:** fork=true; public; not archived; fork/upstream default `master`; GitHub license metadata `NOASSERTION`.
- **Current fork HEAD:** `da4bd157ba35bd0c4b9d59bfe1e0062e6f4e46bb`.
- **License evidence:** lowercase root file `license` exists in fork/upstream and text is identical. It permits personal use only and expressly restricts other use/publication; this is not treated as an OSI/open-source grant. [Fork license](https://github.com/TRTT-VOYAGE/developer-roadmap/blob/master/license) · [Upstream license](https://github.com/nilbuild/developer-roadmap/blob/master/license).
- **README:** lowercase `readme.md` readable; DIFFER. Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** read-only provenance and repository-link reference only; no content extraction, copying, publication, adaptation, or integration. **Lane:** UNASSIGNED — support reference only.
- **Rights:** CUSTOM RESTRICTIVE TERMS VERIFIED; REUSE BLOCKED / DEFERRED pending Owner/legal scope decision.

### 93 — TRTT-VOYAGE/device-infra
- **Original owner / upstream:** google · https://github.com/google/device-infra
- **Fork:** https://github.com/TRTT-VOYAGE/device-infra
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license `Apache-2.0`.
- **Current fork HEAD:** `df6884fdfb20755f7781afcd1443e4b29c6ae28c`.
- **License evidence:** fork/upstream `LICENSE` — Apache License 2.0; text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/device-infra/blob/main/LICENSE) · [Upstream LICENSE](https://github.com/google/device-infra/blob/main/LICENSE).
- **README:** `README.md` readable; MATCH. Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** Android Test Station utility provenance/reference only; no source reuse approved. **Lane:** UNASSIGNED — support reference only.
- **Rights:** LICENSE TEXT VERIFIED; preserve Apache notices.

### 94 — TRTT-VOYAGE/diagram-design
- **Original owner / upstream:** cathrynlavery · https://github.com/cathrynlavery/diagram-design
- **Fork:** https://github.com/TRTT-VOYAGE/diagram-design
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license `MIT`.
- **Current fork HEAD:** `0b1caee7cc3fe26c8a927386f5b074cb839c370b`.
- **License evidence:** fork/upstream `LICENSE` — MIT; text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/diagram-design/blob/main/LICENSE) · [Upstream LICENSE](https://github.com/cathrynlavery/diagram-design/blob/main/LICENSE).
- **README:** `README.md` readable; DIFFER (observed description/count divergence; full line-level delta review NOT TESTED). Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** diagram-skill provenance/reference only; no skill execution or code reuse approved. **Lane:** UNASSIGNED — support reference only.
- **Rights:** LICENSE TEXT VERIFIED; preserve MIT notice. README delta attribution NOT TESTED.

### 95 — TRTT-VOYAGE/DietPi
- **Original owner / upstream:** MichaIng · https://github.com/MichaIng/DietPi
- **Fork:** https://github.com/TRTT-VOYAGE/DietPi
- **Metadata:** fork=true; public; not archived; fork/upstream default `dev`; GitHub license `GPL-2.0`.
- **Current fork HEAD:** `2ada755dcb16a2156a4b77b83228502b05d2ecc7`.
- **License evidence:** fork/upstream `LICENSE` — GNU GPL version 2; text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/DietPi/blob/dev/LICENSE) · [Upstream LICENSE](https://github.com/MichaIng/DietPi/blob/dev/LICENSE).
- **README:** `README.md` readable; DIFFER. Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** lightweight OS project provenance/reference only; no code reuse or deployment approved. **Lane:** UNASSIGNED — support reference only.
- **Rights:** LICENSE TEXT VERIFIED; preserve GPL notices and obligations. README delta attribution NOT TESTED.

### 96 — TRTT-VOYAGE/dify
- **Original owner / upstream:** langgenius · https://github.com/langgenius/dify
- **Fork:** https://github.com/TRTT-VOYAGE/dify
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license metadata `NOASSERTION`.
- **Current fork HEAD:** `15b97474347f701ebd851384de640bab3465bb26`.
- **License evidence:** fork/upstream `LICENSE` — identical custom “Open Source License” text describing a modified Apache 2.0 license with additional conditions, including multi-tenant restrictions and frontend logo/copyright conditions. [Fork LICENSE](https://github.com/TRTT-VOYAGE/dify/blob/main/LICENSE) · [Upstream LICENSE](https://github.com/langgenius/dify/blob/main/LICENSE).
- **README:** `README.md` readable; MATCH. Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** read-only provenance/reference only; no multi-tenant, hosted, frontend, or code reuse assumption. **Lane:** UNASSIGNED — support reference only.
- **Rights:** CUSTOM MODIFIED APACHE TERMS VERIFIED; REUSE BLOCKED / DEFERRED pending use-scope and Owner/legal review.

### 97 — TRTT-VOYAGE/digraph-degree-distribution
- **Original owner / upstream:** jwasham · https://github.com/jwasham/digraph-degree-distribution
- **Fork:** https://github.com/TRTT-VOYAGE/digraph-degree-distribution
- **Metadata:** fork=true; public; not archived; fork/upstream default `master`; GitHub license metadata absent.
- **Current fork HEAD:** `642c708362c8f55bd2a32087e4abe55cd839ddb1`.
- **License evidence:** no root `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, or license metadata found in checked fork/upstream root listings.
- **README:** `README.md` readable; MATCH. Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** identity/provenance record only; no copying, adaptation, or code reuse. **Lane:** UNASSIGNED — support reference only.
- **Rights:** DEFERRED / BLOCKED — no license evidence.

### 98 — TRTT-VOYAGE/dio-lab-open-source
- **Original owner / upstream:** digitalinnovationone · https://github.com/digitalinnovationone/dio-lab-open-source
- **Fork:** https://github.com/TRTT-VOYAGE/dio-lab-open-source
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license metadata absent.
- **Current fork HEAD:** `ecd965b50912527e94ecec0b57544239d48133fd`.
- **License evidence:** no root license file or GitHub license metadata found in checked fork/upstream listings.
- **README:** root `README.md` not found/readable in the checked fork/upstream default-branch paths.
- **Retention / intended TRTT use:** identity/provenance record only; no copying, adaptation, or code reuse. **Lane:** UNASSIGNED — support reference only.
- **Rights:** DEFERRED / BLOCKED — license and README evidence absent.

### 99 — TRTT-VOYAGE/django
- **Original owner / upstream:** django · https://github.com/django/django
- **Fork:** https://github.com/TRTT-VOYAGE/django
- **Metadata:** fork=true; public; not archived; fork/upstream default `main`; GitHub license `BSD-3-Clause`.
- **Current fork HEAD:** `8f587c5b80af817f47c32ff303cc2a494ead5407`.
- **License evidence:** fork/upstream `LICENSE` — BSD 3-Clause; text identical. [Fork LICENSE](https://github.com/TRTT-VOYAGE/django/blob/main/LICENSE) · [Upstream LICENSE](https://github.com/django/django/blob/main/LICENSE).
- **README:** `README.rst` readable; MATCH. Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** Django framework provenance/reference only; no framework code reuse or production dependency approved. **Lane:** UNASSIGNED — support reference only.
- **Rights:** LICENSE TEXT VERIFIED; preserve BSD notices.

### 100 — TRTT-VOYAGE/DO180-apps
- **Original owner / upstream:** RedHatTraining · https://github.com/RedHatTraining/DO180-apps
- **Fork:** https://github.com/TRTT-VOYAGE/DO180-apps
- **Metadata:** fork=true; public; not archived; fork/upstream default `master`; GitHub license metadata absent.
- **Current fork HEAD:** `f7cd8963ef353d9173c3a21dcccf402f3616840b`.
- **License evidence:** no root `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, or license metadata found in checked fork/upstream root listings.
- **README:** `README.md` readable; MATCH. Top attribution block: NOT FOUND.
- **Retention / intended TRTT use:** sample-application identity/provenance reference only; no copying, adaptation, or code reuse. **Lane:** UNASSIGNED — support reference only.
- **Rights:** DEFERRED / BLOCKED — no license evidence.

## Deferred queue — do not stall the next verified batch

Keep these five in a separate end-of-wave rights follow-up queue; do not treat them as eligible for reuse or modification:

1. **developer-roadmap** — custom personal-use-only terms; Owner/legal scope decision required.
2. **dify** — modified Apache 2.0 with additional restrictions; use-scope review required.
3. **digraph-degree-distribution** — no license evidence.
4. **dio-lab-open-source** — no license or root README evidence.
5. **DO180-apps** — no license evidence.

All five remain part of the 332-fork denominator. Deferral does not remove or skip an identity.

## Privacy and safety

- This batch contains public fork identities only. No private repository name, URL, identifier, content, or metadata is included.
- Upstream repositories were read-only provenance sources. No upstream issue, PR, branch, commit, discussion, or maintainer contact occurred.
- No fork or upstream file was modified. No repository, folder, file, license, README, branch, or historical record was deleted.
- All entries remain in the separate Fork camp, with support lane `UNASSIGNED`; no Hub/Team/Kismis/Saffron membership is implied.

## NEXT SEED — same Fork Bridge Wave 1

- **Task:** verify fork records **101–120**.
- **Target:** `TRTT-VOYAGE/TRTT-OPEN-SOURCE-CONTINUATION`.
- **Reason:** records 81–100 are documented as one 20-fork Child batch. Continue sequentially; keep unknown/custom rights deferred and move on to independently verifiable records.
- **Parent:** CORE Mother #682.
- **Merge boundary:** squash merge only after exact-head checks and every applicable GitHub-enforced gate permits it. Read back the merge commit and exact stamp/trailer. If a platform gate blocks the merge, record BLOCKED; never bypass it.
