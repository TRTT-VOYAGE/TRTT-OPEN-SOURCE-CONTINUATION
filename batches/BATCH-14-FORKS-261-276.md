# Fork Bridge Wave 1 — remaining segment 221–276 — records 261–276

**Owner:** Abu Taher · **Parent:** [CORE Mother #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682)  
**Previous Child:** [#35 — records 241–260](https://github.com/TRTT-VOYAGE/TRTT-OPEN-SOURCE-CONTINUATION/pull/35)  
**Owner amendment:** [commit 3ca6109 — temporary 56-record segment cap](https://github.com/TRTT-VOYAGE/TRTT-OPEN-SOURCE-CONTINUATION/commit/3ca6109d6c85227dcf6fb937641fb05032484ccd)  
**Logical segment:** 221–276 (56 max); records 221–260 were already admitted through merged Child PRs #34 and #35. This Child covers only the remaining **16 records 261–276**.  
**Evidence date:** 2026-12-28 (date-level timestamp; exact per-request time not recorded).

## Segment accounting

- **16/16** identities live-verified as public TRTT-owned forks: `fork=true`, not archived.
- **16/16** canonical source, default branch and current fork HEAD recorded.
- **10/16** license documents byte-identical to upstream.
- **1/16** (`spring-boot`) license text matches Apache-2.0 terms except the upstream copy has one trailing newline; not byte-identical.
- **5/16 DEFERRED/BLOCKED:** seeder (fork license has no upstream counterpart), sentiment-classifier-service (no license), skills (no license), SmartThingsPublic (no license), spark (LICENSE and NOTICE differ).
- README comparison: **10 MATCH / 5 DIFFER / 1 UNAVAILABLE**.
- **15/15 available READMEs** lack a prominent original-owner/upstream attribution block at the top and lack a TRTT-VOYAGE additions/modifications section. `sherlock` has no root README; N/A.
- README authorship/delta review is NOT TESTED. A README text difference is not proof of TRTT authorship.
- No code reuse, copying, source modification, or upstream interaction is authorized by this evidence record.

## Record schema and operating status

Each record below includes identity, original owner/canonical source, license evidence/review state, README attribution status, reason retained, intended TRTT use, support-lane reference, care state, affected paths/commit/PR, and remaining unknowns.

| # | TRTT fork | Original owner · canonical upstream | Fork branch · current HEAD | License evidence | Rights state | README / attribution | Parent lineage | Support lane | Why retain | Intended TRTT use | Care / affected paths | Remaining NOT VERIFIED |
|---:|---|---|---|---|---|---|---|---|---|---|---|
| 261 | [`santa-tracker-web`](https://github.com/TRTT-VOYAGE/santa-tracker-web) | google · [google/santa-tracker-web](https://github.com/google/santa-tracker-web) | `main` · `22f0542eeb855f8a41d2dab47ab66579ffc2e638` | Apache-2.0 (non-media) + CC-BY (images/audio); root LICENSE byte-identical · [`LICENSE`](https://github.com/TRTT-VOYAGE/santa-tracker-web/blob/main/LICENSE) | MATCH | DIFFER; No top original-owner/upstream attribution block; no TRTT additions/modifications section | same as canonical source | UNASSIGNED — support reference only; not membership | Google Santa Tracker educational web experience; retained as provenance and frontend/visualization reference. | Reference-only architecture review; no copying of code or media. | NOT STARTED; 2026-12-28 evidence capture only; no fork edits; affected paths/commit/PR: none | Media asset file-level rights and README authorship delta not reviewed. |
| 262 | [`scientist`](https://github.com/TRTT-VOYAGE/scientist) | github · [github/scientist](https://github.com/github/scientist) | `main` · `9266b96f4e6cc1ae6f3ec921ae598f4189119675` | MIT; LICENSE.txt byte-identical · [`LICENSE.txt`](https://github.com/TRTT-VOYAGE/scientist/blob/main/LICENSE.txt) | MATCH | MATCH; No top original-owner/upstream attribution block; no TRTT additions/modifications section | same as canonical source | UNASSIGNED — support reference only; not membership | GitHub Scientist Ruby refactoring experiment library; retained as testing/refactoring reference. | Reference-only evaluation of experiment-based validation patterns. | NOT STARTED; 2026-12-28 evidence capture only; no fork edits; affected paths/commit/PR: none | README authorship delta and source-code delta review not tested. |
| 263 | [`scikit-learn`](https://github.com/TRTT-VOYAGE/scikit-learn) | scikit-learn · [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn) | `main` · `d08a3b7a7a4a3ca4ccc761f1675b9d8b3818c30b` | BSD-3-Clause; COPYING byte-identical · [`COPYING`](https://github.com/TRTT-VOYAGE/scikit-learn/blob/main/COPYING) | MATCH | DIFFER; No top original-owner/upstream attribution block; no TRTT additions/modifications section | same as canonical source | UNASSIGNED — support reference only; not membership | Scikit-learn machine-learning library; retained for ecosystem and API provenance. | Reference-only ML capability/compatibility assessment; no code import. | NOT STARTED; 2026-12-28 evidence capture only; no fork edits; affected paths/commit/PR: none | README authorship delta and file-level third-party inventory not reviewed. |
| 264 | [`Scrapling`](https://github.com/TRTT-VOYAGE/Scrapling) | D4Vinci · [D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling) | `main` · `fae1fd7f11222331c2143d213cbcc8a2fd7fdda8` | BSD-3-Clause; LICENSE byte-identical · [`LICENSE`](https://github.com/TRTT-VOYAGE/Scrapling/blob/main/LICENSE) | MATCH | MATCH; No top original-owner/upstream attribution block; no TRTT additions/modifications section | same as canonical source | UNASSIGNED — support reference only; not membership | Scrapling web-scraping framework; retained as scraping architecture reference. | Reference-only evaluation of independent scraping workflows. | NOT STARTED; 2026-12-28 evidence capture only; no fork edits; affected paths/commit/PR: none | README authorship delta and source-code delta review not tested. |
| 265 | [`ScrewFast`](https://github.com/TRTT-VOYAGE/ScrewFast) | mearashadowfax · [mearashadowfax/ScrewFast](https://github.com/mearashadowfax/ScrewFast) | `main` · `cb06e78441fb913a3a8084368184dcb0aa1962d8` | MIT; LICENSE byte-identical · [`LICENSE`](https://github.com/TRTT-VOYAGE/ScrewFast/blob/main/LICENSE) | MATCH | DIFFER; No top original-owner/upstream attribution block; no TRTT additions/modifications section | same as canonical source | UNASSIGNED — support reference only; not membership | ScrewFast Astro website template; retained as publishing/template provenance. | Reference-only review for independent TRTT publishing design. | NOT STARTED; 2026-12-28 evidence capture only; no fork edits; affected paths/commit/PR: none | README authorship delta and source-code delta review not tested. |
| 266 | [`security-audit-skill`](https://github.com/TRTT-VOYAGE/security-audit-skill) | cloudflare · [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | `main` · `b3e46581a627a5ac833280931a42865c5c675b38` | MIT; LICENSE byte-identical · [`LICENSE`](https://github.com/TRTT-VOYAGE/security-audit-skill/blob/main/LICENSE) | MATCH | DIFFER; No top original-owner/upstream attribution block; no TRTT additions/modifications section | same as canonical source | UNASSIGNED — support reference only; not membership | Cloudflare security-audit skill; retained as security workflow research reference. | Reference-only review of audit orchestration; no code reuse. | NOT STARTED; 2026-12-28 evidence capture only; no fork edits; affected paths/commit/PR: none | README authorship delta and source-code delta review not tested. |
| 267 | [`seeder`](https://github.com/TRTT-VOYAGE/seeder) | wp-erp · [wp-erp/seeder](https://github.com/wp-erp/seeder) | `master` · `0351e0193289e5d407de01c480acf009fd2e9e86` | DEFERRED — fork LICENSE says GPL-2.0-or-later; upstream LICENSE absent · [`LICENSE`](https://github.com/TRTT-VOYAGE/seeder/blob/master/LICENSE) | DEFERRED | MATCH; No top original-owner/upstream attribution block; no TRTT additions/modifications section | same as canonical source | UNASSIGNED — support reference only; not membership | WordPress ERP dummy-data generator; retained as test-data workflow reference. | Reference-only evaluation blocked until fork-side license provenance is confirmed. | NOT STARTED; 2026-12-28 evidence capture only; no fork edits; affected paths/commit/PR: none | Upstream license provenance unresolved; README authorship delta not reviewed. |
| 268 | [`sentiment-classifier-service`](https://github.com/TRTT-VOYAGE/sentiment-classifier-service) | jwasham · [jwasham/sentiment-classifier-service](https://github.com/jwasham/sentiment-classifier-service) | `master` · `0dc03af87de67924b36f6dafefcccd62080658b8` | DEFERRED — no GitHub license metadata or root license file · No root license file | DEFERRED | MATCH; No top original-owner/upstream attribution block; no TRTT additions/modifications section | same as canonical source | UNASSIGNED — support reference only; not membership | NLTK sentiment-classification service sample; retained as ML-service architecture reference. | Reference-only review; no code reuse while rights are unknown. | NOT STARTED; 2026-12-28 evidence capture only; no fork edits; affected paths/commit/PR: none | License rights unresolved; README authorship delta not reviewed. |
| 269 | [`sherlock`](https://github.com/TRTT-VOYAGE/sherlock) | sherlock-project · [sherlock-project/sherlock](https://github.com/sherlock-project/sherlock) | `master` · `95a10037b8392daf55a834ac8977ebd25ac26acc` | MIT; LICENSE byte-identical · [`LICENSE`](https://github.com/TRTT-VOYAGE/sherlock/blob/master/LICENSE) | MATCH | UNAVAILABLE; README absent; attribution N/A; TRTT section N/A | same as canonical source | UNASSIGNED — support reference only; not membership | Sherlock OSINT username-search project; retained as provenance/discovery reference. | Reference-only assessment; README unavailable in repository root. | NOT STARTED; 2026-12-28 evidence capture only; no fork edits; affected paths/commit/PR: none | Root README unavailable; README attribution and authorship delta not testable. |
| 270 | [`simple-java-maven-app`](https://github.com/TRTT-VOYAGE/simple-java-maven-app) | jenkins-docs · [jenkins-docs/simple-java-maven-app](https://github.com/jenkins-docs/simple-java-maven-app) | `master` · `c5eba0cfb3ed159c09003758b8778057bb7ffcb7` | MIT; LICENSE.txt byte-identical · [`LICENSE.txt`](https://github.com/TRTT-VOYAGE/simple-java-maven-app/blob/master/LICENSE.txt) | MATCH | MATCH; No top original-owner/upstream attribution block; no TRTT additions/modifications section | same as canonical source | UNASSIGNED — support reference only; not membership | Jenkins Java/Maven tutorial sample; retained as CI/build reference. | Reference-only evaluation of Java build and test workflow. | NOT STARTED; 2026-12-28 evidence capture only; no fork edits; affected paths/commit/PR: none | README authorship delta and source-code delta review not tested. |
| 271 | [`skills`](https://github.com/TRTT-VOYAGE/skills) | anthropics · [anthropics/skills](https://github.com/anthropics/skills) | `main` · `c5eb55706e944fa31a0b3056c97fd7fd3343c244` | DEFERRED — no GitHub license metadata or root license file · No root license file; THIRD_PARTY_NOTICES.md present | DEFERRED | MATCH; No top original-owner/upstream attribution block; no TRTT additions/modifications section | same as canonical source | UNASSIGNED — support reference only; not membership | Anthropic skills catalogue; retained as agent-skill format/provenance reference. | Reference-only review; no skill/script copying while rights are unknown. | NOT STARTED; 2026-12-28 evidence capture only; no fork edits; affected paths/commit/PR: none | License rights unresolved; README authorship delta not reviewed. |
| 272 | [`SmartThingsPublic`](https://github.com/TRTT-VOYAGE/SmartThingsPublic) | SmartThingsCommunity · [SmartThingsCommunity/SmartThingsPublic](https://github.com/SmartThingsCommunity/SmartThingsPublic) | `master` · `eb3cee1775bc55148813909aa9e891631de1e2e8` | DEFERRED — no GitHub license metadata or root license file · No root license file | DEFERRED | MATCH; No top original-owner/upstream attribution block; no TRTT additions/modifications section | same as canonical source | UNASSIGNED — support reference only; not membership | SmartThings public SmartApps and device-handler source; retained as integration-provenance reference. | Reference-only evaluation; no code reuse while rights are unknown. | NOT STARTED; 2026-12-28 evidence capture only; no fork edits; affected paths/commit/PR: none | License rights unresolved; README authorship delta not reviewed. |
| 273 | [`solid_cable`](https://github.com/TRTT-VOYAGE/solid_cable) | jonasporto (fork parent) · [rails/solid_cable](https://github.com/rails/solid_cable) | `main` · `41768fde21b961613c0f3e9cc738ae3ceaef3a63` | MIT; MIT-LICENSE byte-identical · [`MIT-LICENSE`](https://github.com/TRTT-VOYAGE/solid_cable/blob/main/MIT-LICENSE) | MATCH | MATCH; No top original-owner/upstream attribution block; no TRTT additions/modifications section | jonasporto/solid_cable | UNASSIGNED — support reference only; not membership | Rails Solid Cable adapter; retained as messaging/storage architecture reference. | Reference-only review for independent Rails deployment options. | NOT STARTED; 2026-12-28 evidence capture only; no fork edits; affected paths/commit/PR: none | Third-party component inventory and README authorship delta not reviewed. |
| 274 | [`SoulPlayer`](https://github.com/TRTT-VOYAGE/SoulPlayer) | rudra00434 · [rudra00434/SoulPlayer](https://github.com/rudra00434/SoulPlayer) | `main` · `796189cb9c6b32c8363c1b1b8c46cdc356cc7c03` | MIT; LICENSE byte-identical · [`LICENSE`](https://github.com/TRTT-VOYAGE/SoulPlayer/blob/main/LICENSE) | MATCH | MATCH; No top original-owner/upstream attribution block; no TRTT additions/modifications section | same as canonical source | UNASSIGNED — support reference only; not membership | SoulPlayer Django music-streaming application; retained as media-app architecture reference. | Reference-only independent-build evaluation; no source reuse. | NOT STARTED; 2026-12-28 evidence capture only; no fork edits; affected paths/commit/PR: none | README authorship delta and source-code delta review not tested. |
| 275 | [`spark`](https://github.com/TRTT-VOYAGE/spark) | apache · [apache/spark](https://github.com/apache/spark) | `master` · `7a85538da9e1fd36f17ca90f5dd4224d5c626c70` | DEFERRED — LICENSE and NOTICE differ from upstream · [`LICENSE`](https://github.com/TRTT-VOYAGE/spark/blob/master/LICENSE); [`NOTICE`](https://github.com/TRTT-VOYAGE/spark/blob/master/NOTICE) | DEFERRED | DIFFER; No top original-owner/upstream attribution block; no TRTT additions/modifications section | same as canonical source | UNASSIGNED — support reference only; not membership | Apache Spark distributed analytics engine; retained as data-platform provenance reference. | Reference-only evaluation blocked until license and notice differences are reconciled. | NOT STARTED; 2026-12-28 evidence capture only; no fork edits; affected paths/commit/PR: none | LICENSE/NOTICE differences and component-license inventory unresolved. |
| 276 | [`spring-boot`](https://github.com/TRTT-VOYAGE/spring-boot) | spring-projects · [spring-projects/spring-boot](https://github.com/spring-projects/spring-boot) | `main` · `b6aff7f2ae9676e9e0656c525a62f1886d9d08a5` | Apache-2.0; text same except one final newline · [`LICENSE.txt`](https://github.com/TRTT-VOYAGE/spring-boot/blob/main/LICENSE.txt) | MATCH | MATCH; No top original-owner/upstream attribution block; no TRTT additions/modifications section | same as canonical source | UNASSIGNED — support reference only; not membership | Spring Boot Java application framework; retained as backend platform provenance. | Reference-only review of independent service architecture. | NOT STARTED; 2026-12-28 evidence capture only; no fork edits; affected paths/commit/PR: none | README authorship delta not reviewed; license text differs by final newline only. |

## Deferred queue — remains inside the 332 denominator

1. `seeder` — fork-side LICENSE declares GPL-2.0-or-later, but upstream root LICENSE was not found; source rights provenance needs reconciliation.
2. `sentiment-classifier-service` — no root license file or GitHub license metadata.
3. `skills` — no root license file or GitHub license metadata; THIRD_PARTY_NOTICES.md is not a repository license.
4. `SmartThingsPublic` — no root license file or GitHub license metadata.
5. `spark` — LICENSE and NOTICE differ from upstream; reconcile before reuse.

All five remain in the denominator. DEFERRED does not mean removed, rejected or reuse-approved. Do not copy or modify upstream-origin material while rights remain unclear.

## Shared evidence and care boundary

- **Evidence checked:** 2026-12-28; exact request-time timestamps are NOT RECORDED.
- **Care status for all 16:** NOT STARTED — provenance record only. No TRTT fork source file, README, license, folder or branch was changed.
- **Affected source paths / source commits / source PRs:** none for all 16.
- **Supporting lane:** UNASSIGNED for all 16 — support reference only, not Hub/Team membership.
- **Reason for retention:** preserve public fork identity and upstream provenance in a separate Fork camp so it can be evaluated without silently admitting it to native TRTT teams.
- **Intended general use:** source discovery and independent-build feasibility research only. No upstream code reuse or modification is approved by this Bridge record.
- **Privacy:** all 16 repositories were verified public. No private repository name, URL, identifier, content or metadata appears here.
- **Upstream boundary:** upstream metadata, README and license were inspected read-only. No upstream issue, PR, branch, commit, discussion or maintainer contact.
- **No deletion:** no repository, folder, file or historical record was deleted.

## NEXT SEED — same Wave 1

**Records 277–332** are the second Owner-approved temporary logical segment (maximum 56 records). Begin with record 277, do not repeat 221–276, and preserve unknown rights as DEFERRED/BLOCKED. The ordinary 20-record cap resumes automatically after 332/332.

## Merge boundary

Merge only after exact-head workflow validation succeeds, every required platform/security check is successful, all GitHub-enforced reviews/conversations are satisfied, and the final diff remains in scope. Missing, skipped, pending, cancelled, failed or zero-check evidence is not PASS. Mother #682 remains OPEN / DRAFT / UNMERGED and is never merged or closed by the assistant.
# Fork Bridge Wave 1 — logical range 221–276 (outstanding records 261–276)

**Owner:** Abu Taher · **Parent:** [CORE Mother #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682)  
**Governance Child:** [#36 — temporary 56-record Wave 1 cap](https://github.com/TRTT-VOYAGE/TRTT-OPEN-SOURCE-CONTINUATION/pull/36)  
**Previously merged within this logical range:** [Child #34 — records 221–240](https://github.com/TRTT-VOYAGE/TRTT-OPEN-SOURCE-CONTINUATION/pull/34) · [Child #35 — records 241–260](https://github.com/TRTT-VOYAGE/TRTT-OPEN-SOURCE-CONTINUATION/pull/35)  
**Range:** 221–276 of 332 public fork candidates · **Outstanding in this Child:** 261–276 (16 records) · **Evidence date:** 2026-12-28  
**Purpose:** provenance, README, license-document and attribution-gap evidence only. No upstream or TRTT fork source files were changed; no code reuse, modification, runtime integration or deployment is approved.

## Logical range accounting

- The Owner-approved logical segment is **221–276** (56 records).
- Records **221–240** were already merged in Child #34; records **241–260** were already merged in Child #35. Both remain valid and are not duplicated here.
- This Child contributes only the outstanding **16 records, 261–276**. Together with #34 and #35, the logical segment reaches **56/56**.
- Previous cumulative portfolio: **260/332**. After this Child merges: **276/332**, with **56** remaining.
- This is not an increase to the general batch cap. The 56-record exception applies only to logical ranges 221–276 and 277–332; after Wave 1 reaches 332/332, the cap returns to 20 unless the Owner rules otherwise.

## Batch result

- **16/16** repositories re-fetched live: public, `fork=true`, not archived.
- **16/16** fork default branches, current fork HEADs, canonical source identities, source default branches and current source HEADs recorded below.
- **10/16** actual root license documents are present and byte-identical to the canonical source document.
- **6/16 DEFERRED** for rights evidence: `sentiment-classifier-service`, `skills`, `SmartThingsPublic`, `solid_cable`, `spark`, and `spring-boot`. Metadata alone does not clear these records. No license assumption is made.
- Santa Tracker and Seeder both return GitHub metadata `NOASSERTION`, but each has an actual root LICENSE document byte-identical to the canonical source. The artifact records file evidence, not an SPDX inference.
- README comparison: **10 MATCH / 5 DIFFER / 1 UNAVAILABLE** by root README blob SHA. A difference does not establish TRTT authorship.
- Attribution audit: **15/15 available root README files lack both** (a) a prominent original-owner/canonical-upstream attribution block at the top and (b) a distinct TRTT-VOYAGE additions/modifications section. Sherlock has no root README in either fork or canonical source; therefore it is **UNAVAILABLE**, not a pass.
- No upstream issue, PR, branch, commit, discussion or maintainer contact occurred. No fork/upstream files were modified.

## Evidence method and limitations

For every row, GitHub repository metadata verified the TRTT fork identity, public visibility, `fork=true`, not archived, parent lineage, canonical source, and default branches. Current fork and canonical-source branch HEAD SHAs were fetched live. Root file listings supplied blob SHAs for license and README comparisons. A matching license SHA establishes byte identity of that named document only; it is not legal advice and does not prove component-level compatibility. Missing or differing license documents remain DEFERRED. README byte equality is a comparison only. Attribution review checked the full available root README for the required attribution/additions phrases; it did not establish the authorship of other README differences.

## Records 261–276

| # | TRTT fork | Original owner · parent lineage · canonical upstream | Fork branch · current HEAD | Canonical source branch · current HEAD | Root license evidence | Rights state | README comparison |
|---:|---|---|---|---|---|---|---|
| 261 | [`santa-tracker-web`](https://github.com/TRTT-VOYAGE/santa-tracker-web) | google · `google/santa-tracker-web` · [google/santa-tracker-web](https://github.com/google/santa-tracker-web) | `main` · `22f0542eeb855f8a41d2dab47ab66579ffc2e638` | `main` · `3e17e148c06c83b65cfee36ba8b8258c802f6472` | `LICENSE` SHA identical (`a09917c0715e2f31a7dc7b49e38bde602adbced5`); metadata NOASSERTION | MATCH — actual file evidence | DIFFER |
| 262 | [`scientist`](https://github.com/TRTT-VOYAGE/scientist) | github · `github/scientist` · [github/scientist](https://github.com/github/scientist) | `main` · `9266b96f4e6cc1ae6f3ec921ae598f4189119675` | `main` · `2cd5c16210a4f4c938f48395b2860ebe0ccf56e7` | `LICENSE.txt` SHA identical (`d07aa95194e604f3c90765bb2a08818e2177792a`); MIT | MATCH | MATCH |
| 263 | [`scikit-learn`](https://github.com/TRTT-VOYAGE/scikit-learn) | scikit-learn · `scikit-learn/scikit-learn` · [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn) | `main` · `d08a3b7a7a4a3ca4ccc761f1675b9d8b3818c30b` | `main` · `d7914e80432c3d0ae44911ab67b4aeb0e3c2d391` | `COPYING` SHA identical (`3d7ee432c15b685eaa654b6abe8f8e3ea8126a8d`); BSD-3-Clause | MATCH | DIFFER |
| 264 | [`Scrapling`](https://github.com/TRTT-VOYAGE/Scrapling) | D4Vinci · `D4Vinci/Scrapling` · [D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling) | `main` · `fae1fd7f11222331c2143d213cbcc8a2fd7fdda8` | `main` · `5ada7ab81b4e82423b78b95f71a716182730f8b8` | `LICENSE` SHA identical (`41615aad07eb42df7f09997f207950098e853a68`); BSD-3-Clause | MATCH | MATCH |
| 265 | [`ScrewFast`](https://github.com/TRTT-VOYAGE/ScrewFast) | mearashadowfax · `mearashadowfax/ScrewFast` · [mearashadowfax/ScrewFast](https://github.com/mearashadowfax/ScrewFast) | `main` · `cb06e78441fb913a3a8084368184dcb0aa1962d8` | `main` · `63cd511257d868728d249b0b390f46170be84d40` | `LICENSE` SHA identical (`8cc6751512602e8e782604056c94fa0c799035c7`); MIT | MATCH | DIFFER |
| 266 | [`security-audit-skill`](https://github.com/TRTT-VOYAGE/security-audit-skill) | cloudflare · `cloudflare/security-audit-skill` · [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | `main` · `b3e46581a627a5ac833280931a42865c5c675b38` | `main` · `ff8913ca900023b4b50b7d0db54fb9c321d7d29f` | `LICENSE` SHA identical (`6dbc9ecb3a5b9080e95b962869e8c7ab16cfdc20`); MIT | MATCH | DIFFER |
| 267 | [`seeder`](https://github.com/TRTT-VOYAGE/seeder) | wp-erp · `wp-erp/seeder` · [wp-erp/seeder](https://github.com/wp-erp/seeder) | `master` · `0351e0193289e5d407de01c480acf009fd2e9e86` | `master` · `005458284a3460077b4793ebcd8f11647237d310` | `LICENSE` SHA identical (`ae6353a3cdacf43f2f0fddbf94c050ce5bd6e4fa`); metadata NOASSERTION | MATCH — actual file evidence | MATCH |
| 268 | [`sentiment-classifier-service`](https://github.com/TRTT-VOYAGE/sentiment-classifier-service) | jwasham · `jwasham/sentiment-classifier-service` · [jwasham/sentiment-classifier-service](https://github.com/jwasham/sentiment-classifier-service) | `master` · `0dc03af87de67924b36f6dafefcccd62080658b8` | `master` · `580e5bb0a27914105e0ef84db8d2fe3b28594334` | No root license document; no SPDX metadata | DEFERRED | MATCH |
| 269 | [`sherlock`](https://github.com/TRTT-VOYAGE/sherlock) | sherlock-project · `sherlock-project/sherlock` · [sherlock-project/sherlock](https://github.com/sherlock-project/sherlock) | `master` · `95a10037b8392daf55a834ac8977ebd25ac26acc` | `master` · `d6e51463ba69a6f6c9f97fe3054e689f8e3b1a3a` | `LICENSE` SHA identical (`68306590d99e5c1e91fdb33d87228174b42b9558`); MIT | MATCH | UNAVAILABLE — no root README in fork or source |
| 270 | [`simple-java-maven-app`](https://github.com/TRTT-VOYAGE/simple-java-maven-app) | jenkins-docs · `jenkins-docs/simple-java-maven-app` · [jenkins-docs/simple-java-maven-app](https://github.com/jenkins-docs/simple-java-maven-app) | `master` · `c5eba0cfb3ed159c09003758b8778057bb7ffcb7` | `master` · `d8c45db560796d68a6f4a0906c0b0fcfd81ab75e` | `LICENSE.txt` SHA identical (`92e26ecb4623eaf902fd168483c89f4ef0d6a6f4`); MIT | MATCH | MATCH |
| 271 | [`skills`](https://github.com/TRTT-VOYAGE/skills) | anthropics · `anthropics/skills` · [anthropics/skills](https://github.com/anthropics/skills) | `main` · `c5eb55706e944fa31a0b3056c97fd7fd3343c244` | `main` · `719bc4d770751e89b8937629f83a2f87bcdef070` | No root license document; no SPDX metadata | DEFERRED | MATCH |
| 272 | [`SmartThingsPublic`](https://github.com/TRTT-VOYAGE/SmartThingsPublic) | SmartThingsCommunity · `SmartThingsCommunity/SmartThingsPublic` · [SmartThingsCommunity/SmartThingsPublic](https://github.com/SmartThingsCommunity/SmartThingsPublic) | `master` · `eb3cee1775bc55148813909aa9e891631de1e2e8` | `master` · `eb3cee1775bc55148813909aa9e891631de1e2e8` | No root license document; no SPDX metadata | DEFERRED | MATCH |
| 273 | [`solid_cable`](https://github.com/TRTT-VOYAGE/solid_cable) | parent lineage `jonasporto/solid_cable`; canonical owner/source [rails/solid_cable](https://github.com/rails/solid_cable) | `main` · `41768fde21b961613c0f3e9cc738ae3ceaef3a63` | `main` · `0fff49e06509b6ded3ab2d28e3fb27abc9766780` | No root license document; metadata MIT is not a substitute for the license file | DEFERRED | MATCH |
| 274 | [`SoulPlayer`](https://github.com/TRTT-VOYAGE/SoulPlayer) | rudra00434 · `rudra00434/SoulPlayer` · [rudra00434/SoulPlayer](https://github.com/rudra00434/SoulPlayer) | `main` · `796189cb9c6b32c8363c1b1b8c46cdc356cc7c03` | `main` · `d24a90a380a6dedc97645586d236d6f6abb0e6fa` | `LICENSE` SHA identical (`66fd570e0da3f21ab08b268f3310b95ab0e675fb`); MIT | MATCH | MATCH |
| 275 | [`spark`](https://github.com/TRTT-VOYAGE/spark) | apache · `apache/spark` · [apache/spark](https://github.com/apache/spark) | `master` · `7a85538da9e1fd36f17ca90f5dd4224d5c626c70` | `master` · `027a50d063acc379587c63fdd8a1b5a5505e63dd` | `LICENSE`, `LICENSE-binary`, `NOTICE`, `NOTICE-binary` all differ from canonical source | DEFERRED | DIFFER |
| 276 | [`spring-boot`](https://github.com/TRTT-VOYAGE/spring-boot) | spring-projects · `spring-projects/spring-boot` · [spring-projects/spring-boot](https://github.com/spring-projects/spring-boot) | `main` · `b6aff7f2ae9676e9e0656c525a62f1886d9d08a5` | `main` · `f92bec5ab820fa1a8792bcae369f93748d67206e` | Fork `LICENSE.txt` differs from source `LICENSE`; source `NOTICE` has no fork counterpart | DEFERRED | MATCH |

## Record-specific provenance and rights notes

- **261 — santa-tracker-web:** GitHub metadata reports `NOASSERTION`, but fork and canonical source root `LICENSE` blob SHAs are identical. Rights state is based on that actual file evidence, not metadata.
- **267 — seeder:** metadata reports `NOASSERTION`, but the root `LICENSE` file is present in both and byte-identical.
- **268, 271, 272:** no root license file and no SPDX metadata. Keep DEFERRED; do not copy, modify or redistribute upstream-origin material.
- **269 — sherlock:** root `LICENSE` matches; neither repository exposes a root README, so README comparison and attribution cannot be inferred.
- **273 — solid_cable:** fork parent lineage is `jonasporto/solid_cable`, while GitHub's canonical `source` is `rails/solid_cable`. Preserve both identities; metadata MIT alone does not replace the missing root license document.
- **275 — spark:** GitHub metadata says Apache-2.0, but all four inspected root license/notice documents differ by blob SHA from canonical source. DEFERRED pending file-level reconciliation.
- **276 — spring-boot:** GitHub metadata says Apache-2.0, but the fork's `LICENSE.txt` differs from canonical source `LICENSE`, and canonical source `NOTICE` has no fork counterpart. DEFERRED pending license/notice reconciliation.
- **Attribution gap:** each of the 15 available root READMEs lacks the required top attribution block and TRTT additions/modifications section. No attribution-compliance claim is made.

## Deferred queue — remains inside the 332 denominator

1. `sentiment-classifier-service` — no root license document or SPDX metadata.
2. `skills` — no root license document or SPDX metadata.
3. `SmartThingsPublic` — no root license document or SPDX metadata.
4. `solid_cable` — no root license document; metadata MIT alone is insufficient.
5. `spark` — root LICENSE and all associated NOTICE/license files differ from canonical source.
6. `spring-boot` — fork LICENSE differs and canonical NOTICE is missing from fork.

**DEFERRED: 6/16.** DEFERRED does not mean removed, rejected or reuse-approved. Preserve all six for rights review.

## Privacy and upstream boundary

- This public batch contains only 16 identities verified as public. No private repository name, URL, identifier, content or metadata is included.
- Upstream was read-only provenance inspection. No upstream issue/PR/fix, branch, commit, discussion, maintainer contact or permission request occurred.
- No TRTT-owned fork or canonical source files were changed. No repository, folder or file was deleted.
- No source-code reuse, modification, integration, runtime, release or deployment is claimed.
- Parent CORE Mother #682 remains OPEN / DRAFT / UNMERGED and Owner-only.

## Merge stamp and next seed

After the required exact-head checks pass, the squash merge must begin with:
`🔥🦅👑💎🤖🦅🔥 Fork Bridge — Batch 14 logical range 221–276 (records 261–276)`

The exact final trailer must be:
`Co-authored-by: Abu Taher <112194363+TRTT-VOYAGE@users.noreply.github.com>`

**NEXT SEED:** Fork Bridge Wave 1 logical range **277–332**, records 277–332 only, after this Child is merged and read back.
