# Fork Bridge Batch 11 — records 201–220

**Owner:** Abu Taher · **Parent:** [CORE Mother #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682)  
**Previous Child:** [#31 — records 181–200](https://github.com/TRTT-VOYAGE/TRTT-OPEN-SOURCE-CONTINUATION/pull/31)  
**Range:** 201–220 of 332 public fork candidates · **Evidence date:** 2026-12-28  
**Purpose:** provenance and license evidence only. No upstream or TRTT fork source files were changed; no code reuse, modification, runtime integration or deployment is approved.

## Registry-order correction

**Correction to merged Child #32:** the same 20 public identities and evidence were included, but the row numbers were not in the canonical order of `data/fork-registry.csv`. This corrective Child restores exact registry order and renumbers the same 20 identities 201–220. No repository identity was added or removed; the prior merge and evidence are retained in history.

## Batch result

- **20/20** TRTT repositories re-fetched live: public, `fork=true`, not archived.
- **20/20** canonical source, default branch and current fork HEAD recorded.
- **17/20** root license documents are byte-identical between fork and upstream. This is a document-comparison result only, not a legal determination.
- **5/20 DEFERRED / BLOCKED for rights review:**
  - `nocobase`: GitHub metadata is NOASSERTION; root `LICENSE.txt` is a custom NocoBase License Agreement and `LICENSE-APACHE.txt` is also present. Component and use scope must be mapped.
  - `node`: metadata NOASSERTION; root LICENSE text differs from upstream (154,598 vs 157,060 characters), so bundled license/notice inventory needs reconciliation.
  - `octocat.github.io`: no root README, license file or GitHub license metadata found.
  - `OpenMausBot`: Apache-2.0 LICENSE matches, but NOTICE differs (fork credits Milind Soni / OpenMausBot contributors; upstream credits Supamaus Software / OpenMausBot contributors). Attribution and provenance require review.
  - `n8n`: metadata NOASSERTION; LICENSE.md describes a mixed Sustainable Use / enterprise / third-party licensing structure. No blanket reuse approval.
- `odoo` metadata is NOASSERTION, but root LICENSE text is identical and identifies LGPL-3.0; component/add-on scope still requires file-level review.
- `models` metadata is NOASSERTION; LICENSE includes Google terms and directory-specific licensing. Per-directory license review remains necessary.
- README: **12 MATCH / 7 DIFFER / 1 UNAVAILABLE** by full-text byte equality. Difference does not establish TRTT authorship. Line-level authorship/delta review is NOT TESTED.
- **19/19** available fork READMEs lack the required prominent original-owner/upstream/respect attribution block in the first 1,200 characters and **19/19** lack a TRTT additions/modifications section. `octocat.github.io` has no root README to assess.
- All entries remain in the separate Fork camp, support lane `UNASSIGNED` (reference only; no Hub/Team membership).

## Evidence method and limitations

For each identity, live GitHub repository metadata verified public visibility, `fork=true`, not archived, canonical source, default branch and current fork HEAD. Fork/upstream README and actual root license files were read from both default branches where present. License status records document presence and byte equality only; they do not prove all file-level rights, permissions, or compatibility. Missing, mismatched or unclear licensing remains deferred. No upstream issue, PR, branch, commit, discussion or maintainer contact occurred.

## Records 201–220

| # | TRTT fork | Original owner · canonical upstream | Fork branch · current HEAD | License evidence | Rights state | README comparison |
|---:|---|---|---|---|---|---|
| 201 | [`models`](https://github.com/TRTT-VOYAGE/models) | tensorflow · [tensorflow/models](https://github.com/tensorflow/models) | `master` · `8f3b2e48fff92a7fa8d504908b51a6eb51e868a0` | NOASSERTION; LICENSE contains Google terms + directory-specific licensing · [`LICENSE`](https://github.com/TRTT-VOYAGE/models/blob/master/LICENSE) | MATCH | MATCH |
| 202 | [`monica`](https://github.com/TRTT-VOYAGE/monica) | monicahq · [monicahq/monica](https://github.com/monicahq/monica) | `main` · `a17e2a88505b849210a39352bd8ca99247666ab8` | AGPL-3.0 · [`LICENSE.md`](https://github.com/TRTT-VOYAGE/monica/blob/main/LICENSE.md) | MATCH | MATCH |
| 203 | [`MoonTV`](https://github.com/TRTT-VOYAGE/MoonTV) | samqin123 · [samqin123/MoonTV](https://github.com/samqin123/MoonTV) | `main` · `2554ae05c03d377c9533db409d1cdb5fa1eccd18` | MIT · [`LICENSE`](https://github.com/TRTT-VOYAGE/MoonTV/blob/main/LICENSE) | MATCH | MATCH |
| 204 | [`n8n`](https://github.com/TRTT-VOYAGE/n8n) | n8n-io · [n8n-io/n8n](https://github.com/n8n-io/n8n) | `master` · `fb1aec9c267dcf5684ef1820c65635141666a4ca` | NOASSERTION; mixed Sustainable Use / enterprise / third-party terms · [`LICENSE.md`](https://github.com/TRTT-VOYAGE/n8n/blob/master/LICENSE.md); [`LICENSE_EE.md`](https://github.com/TRTT-VOYAGE/n8n/blob/master/LICENSE_EE.md) | DEFERRED | MATCH |
| 205 | [`nanoclaw`](https://github.com/TRTT-VOYAGE/nanoclaw) | nanocoai · [nanocoai/nanoclaw](https://github.com/nanocoai/nanoclaw) | `main` · `df349a9c49b51e0ff548650d17c62105f5abd6b4` | MIT · [`LICENSE`](https://github.com/TRTT-VOYAGE/nanoclaw/blob/main/LICENSE) | MATCH | DIFFER |
| 206 | [`newspaper-bot-tg`](https://github.com/TRTT-VOYAGE/newspaper-bot-tg) | MS-Jahan · [MS-Jahan/newspaper-bot-tg](https://github.com/MS-Jahan/newspaper-bot-tg) | `main` · `3437606f70f557e9516939b7bc93779a1665499c` | MIT · [`LICENSE`](https://github.com/TRTT-VOYAGE/newspaper-bot-tg/blob/main/LICENSE) | MATCH | MATCH |
| 207 | [`next.js`](https://github.com/TRTT-VOYAGE/next.js) | vercel · [vercel/next.js](https://github.com/vercel/next.js) | `canary` · `8a51b032465eb51291c5f18718c956d274cd8cc3` | MIT · [`license.md`](https://github.com/TRTT-VOYAGE/next.js/blob/canary/license.md) | MATCH | MATCH |
| 208 | [`NextChat`](https://github.com/TRTT-VOYAGE/NextChat) | ChatGPTNextWeb · [ChatGPTNextWeb/NextChat](https://github.com/ChatGPTNextWeb/NextChat) | `main` · `1286d25abd7ceb432e9bbde09a0ae189c80bdcc0` | MIT · [`LICENSE`](https://github.com/TRTT-VOYAGE/NextChat/blob/main/LICENSE) | MATCH | MATCH |
| 209 | [`nginx`](https://github.com/TRTT-VOYAGE/nginx) | nginx · [nginx/nginx](https://github.com/nginx/nginx) | `master` · `0c814005cf7f3f34cd8356495003f633a65b01b9` | BSD-2-Clause · [`LICENSE`](https://github.com/TRTT-VOYAGE/nginx/blob/master/LICENSE) | MATCH | MATCH |
| 210 | [`nocobase`](https://github.com/TRTT-VOYAGE/nocobase) | nocobase · [nocobase/nocobase](https://github.com/nocobase/nocobase) | `v3` · `f8fb39973fa139190428888b1508ba5ff927be6c` | NOASSERTION; LICENSE.txt custom NocoBase License Agreement + LICENSE-APACHE.txt · [`LICENSE.txt`](https://github.com/TRTT-VOYAGE/nocobase/blob/v3/LICENSE.txt); [`LICENSE-APACHE.txt`](https://github.com/TRTT-VOYAGE/nocobase/blob/v3/LICENSE-APACHE.txt) | DEFERRED | MATCH |
| 211 | [`node`](https://github.com/TRTT-VOYAGE/node) | nodejs · [nodejs/node](https://github.com/nodejs/node) | `main` · `184ad3d1de18ad93b0d44a26ae5ddac4e6836482` | NOASSERTION; bundled LICENSE file differs from upstream · [`LICENSE`](https://github.com/TRTT-VOYAGE/node/blob/main/LICENSE) | DEFERRED | DIFFER |
| 212 | [`octocat.github.io`](https://github.com/TRTT-VOYAGE/octocat.github.io) | octocat · [octocat/octocat.github.io](https://github.com/octocat/octocat.github.io) | `master` · `3a9796cf19902af0f7e677391b340f1ae4128433` | NO LICENSE METADATA / NO ROOT LICENSE FILE · No root README or license file found | DEFERRED | UNAVAILABLE |
| 213 | [`odoo`](https://github.com/TRTT-VOYAGE/odoo) | odoo · [odoo/odoo](https://github.com/odoo/odoo) | `20.0` · `d0e9a208301c7d9404c4c1649ff3848a8a01bead` | NOASSERTION; root LICENSE says LGPL-3.0 (component scope caveat) · [`LICENSE`](https://github.com/TRTT-VOYAGE/odoo/blob/20.0/LICENSE) | MATCH | MATCH |
| 214 | [`ollama`](https://github.com/TRTT-VOYAGE/ollama) | ollama · [ollama/ollama](https://github.com/ollama/ollama) | `main` · `b3381462f27d3018fc60d3e955474a3987a6fe3e` | MIT · [`LICENSE`](https://github.com/TRTT-VOYAGE/ollama/blob/main/LICENSE) | MATCH | MATCH |
| 215 | [`open-design`](https://github.com/TRTT-VOYAGE/open-design) | nexu-io · [nexu-io/open-design](https://github.com/nexu-io/open-design) | `main` · `779e30cff5da353edd537db01b21bb0251e36c33` | Apache-2.0 · [`LICENSE`](https://github.com/TRTT-VOYAGE/open-design/blob/main/LICENSE) | MATCH | DIFFER |
| 216 | [`openblocks`](https://github.com/TRTT-VOYAGE/openblocks) | openblocks-dev · [openblocks-dev/openblocks](https://github.com/openblocks-dev/openblocks) | `develop` · `8715df36d18164d95e931e3f8f8afd79eddec4e3` | AGPL-3.0 · [`LICENSE`](https://github.com/TRTT-VOYAGE/openblocks/blob/develop/LICENSE) | MATCH | MATCH |
| 217 | [`openclaw`](https://github.com/TRTT-VOYAGE/openclaw) | openclaw · [openclaw/openclaw](https://github.com/openclaw/openclaw) | `main` · `486953342abb34efa933d37fa9971e5f9eebc509` | MIT · [`LICENSE`](https://github.com/TRTT-VOYAGE/openclaw/blob/main/LICENSE) | MATCH | DIFFER |
| 218 | [`opencode`](https://github.com/TRTT-VOYAGE/opencode) | anomalyco · [anomalyco/opencode](https://github.com/anomalyco/opencode) | `dev` · `5841bc12c1a60125125df71ff2f1fc217c2046d6` | MIT · [`LICENSE`](https://github.com/TRTT-VOYAGE/opencode/blob/dev/LICENSE) | MATCH | DIFFER |
| 219 | [`opencv`](https://github.com/TRTT-VOYAGE/opencv) | opencv · [opencv/opencv](https://github.com/opencv/opencv) | `5.x` · `ad316b04c2beb750f40e0f1fd206db1bd997b768` | Apache-2.0 · [`LICENSE`](https://github.com/TRTT-VOYAGE/opencv/blob/5.x/LICENSE) | MATCH | DIFFER |
| 220 | [`OpenMausBot`](https://github.com/TRTT-VOYAGE/OpenMausBot) | milind-soni · [milind-soni/OpenMausBot](https://github.com/milind-soni/OpenMausBot) | `main` · `2dff736bb77ffd9d3d76e2e2402048133ed9d6a7` | Apache-2.0; NOTICE differs from upstream · [`LICENSE`](https://github.com/TRTT-VOYAGE/OpenMausBot/blob/main/LICENSE); [`NOTICE`](https://github.com/TRTT-VOYAGE/OpenMausBot/blob/main/NOTICE) | DEFERRED | DIFFER |
### Record-specific provenance notes

- **205 — nocobase:** root `LICENSE.txt` is a custom agreement; `LICENSE-APACHE.txt` is also present. The GitHub API reports NOASSERTION. DEFERRED pending component/license scope mapping.
- **206 — node:** root LICENSE file differs byte-for-byte from upstream. DEFERRED pending bundled license and notice reconciliation.
- **207 — octocat.github.io:** root listing contained no README or license file and GitHub metadata had no license. DEFERRED.
- **208 — odoo:** root LICENSE identifies LGPL-3.0 and matches upstream; add-on/module scope is not audited here.
- **215 — OpenMausBot:** LICENSE matches Apache-2.0, but NOTICE differs between fork and upstream. Preserve upstream attribution; DEFERRED pending NOTICE reconciliation.
- **216 — models:** LICENSE is identical but describes Google terms and directory-specific licensing. File/path-level SPDX review is required before any proposed reuse.
- **219 — n8n:** LICENSE.md describes multiple licensing regimes; metadata is NOASSERTION. DEFERRED; no blanket code reuse.

## Retention and intended TRTT use

All 20 are retained as provenance/catalogue records in the separate Fork camp. Intended current use is source discovery, independent-build planning and provenance reference only. **No code is approved for reuse or modification by this record.** Supporting lane for every row: `UNASSIGNED` — support reference only, not membership. Care status: evidence-only; no TRTT fork files changed; no affected source paths, commits or source PRs.

## Deferred queue — remains inside the 332 denominator

1. `nocobase` — custom agreement plus Apache license; scope mapping required.
2. `node` — bundled license text differs from upstream.
3. `octocat.github.io` — no root license file or license metadata.
4. `OpenMausBot` — NOTICE differs from upstream.
5. `n8n` — mixed licensing structure and NOASSERTION metadata.

DEFERRED does not mean removed, rejected or reuse-approved. Preserve all five for the separate end-of-wave rights batch.

## Privacy and upstream boundary

- This public batch contains only 20 identities verified as public. No private repository name, URL, identifier, content or metadata is included.
- Upstream was read-only provenance inspection. No upstream issue/PR/contact or write.
- No fork or upstream repository, file, branch, license, README or folder was modified or deleted. No repository was deleted.

## NEXT SEED — same Fork Bridge Wave 1

**Records 221–240** in `TRTT-VOYAGE/TRTT-OPEN-SOURCE-CONTINUATION`. Continue the same 20-record evidence batch; preserve unknown or mismatched rights as deferred.

## Merge boundary

Merge only after exact-head workflow validation succeeds, every configured required check/security gate is successful, GitHub-enforced reviews/conversations are satisfied, and the final diff remains in scope. Missing, skipped, pending, cancelled, failed or zero-check evidence is not PASS. Mother #682 remains OPEN / DRAFT / UNMERGED and is never merged or closed by the assistant.
