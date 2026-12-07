# SPEC-006 — Deposit dataplane: one-way metadata model and multi-repository deposits

**Status:** DRAFT · **Date:** 2026-12-05 · **Branch:** `spec/deposit-dataplane` · **Supersedes:** nothing · **Touches:** `package.json`, `CITATION.cff` derivation, `scripts/tasks/citation.ts`, new `scripts/deposit/`, CI trigger

## 1. Motivation

Zenodo is the primary, officially supported deposit channel and stays untouched (§3, D-2) [13]. Long-term resilience argues for mirroring each release to additional public repositories without adding manual steps per release. This spec (a) fixes the raw-data ownership model so exactly two files are hand-edited, (b) defines the one-way derivation flow that all deposit payloads — Zenodo's and mirrors' — consume, and (c) phases the mirror rollout with a concrete automation trigger.

## 2. Findings (current state, evidence from the family repos)

### 2.1 Raw-data ownership today

| File | Hand-edited? | Mutated by build? | Role |
|---|---|---|---|
| `citation.csl.json` | yes | never (`csl:check` gate only) | bibliography raw — pure |
| `package.json` | yes | `version` by release-it bumper | identity raw — partial |
| `CITATION.cff` | yes (initially) | **yes — parsed and rewritten** by `citation.ts:syncCff` (`:207–319`), plus bumper writes `version` | semi-raw: keeps `authors`/`message`/`type`, rewrites `version`, `date-released`, `title`, `abstract`, `keywords`, `doi`, `references` |
| `.zenodo.json` | never | deleted in cleanup, regenerated (`:132–146`) | fully derived |
| `src/bibliography.bib`, README selfcite regions | never | regenerated | fully derived |

The identity of a work is therefore split across two files, and `CITATION.cff` is simultaneously a source (self-citation generator reads it: `selfcitations.ts:124–162`; GitHub also parses it [85]) and a build target. That is the ownership mixing this spec removes: after Phase 0 the CFF carries no hand-edited field at all, so the self-citation read became a forward edge over a derived file — documented in §5, guarded by `identity-parity` — rather than a second ownership root.

### 2.2 Field-level drift (confirmed)

- `package.json` `repository.url` = `…/06-law-instrument.git`; `CITATION.cff` `repository-code` = `…/06-law-instrument` (no `.git`). **No code path synchronizes them** — `syncCff` copies `description→title`, `metadata.abstract→abstract`, `keywords→keywords`, `metadata.doi→doi`, but not `license`, not `repository`.
- `license` exists independently in both files (`CC-BY-4.0` in each today, by coincidence of hand-editing).
- Hardcoded in `syncZenodo` (`citation.ts:380–384`): `upload_type: 'publication'`, `publication_type: 'preprint'`, `access_right: 'open'`, `language: 'eng'` — these are raw facts of the work buried in code.

### 2.3 `citation.csl.json` does not cover the raw union

CSL-JSON models *references* (validated against the vendored v1.0.2 schema `scripts/schemas/csl-data.json` [81]); it carries no work-level identity (authors-with-ORCID, license, repository, version, deposit type). The union of raw data lives in `package.json` + the hand-kept lines of `CITATION.cff` — exactly the split to be collapsed (§4) [86].

### 2.4 `cffconvert` is not used anywhere

The pipeline is self-baked: `@citation-js` plugins (`csl`, `cff`, `bibtex`, `zenodo`) plus family normalization code in `citation.ts` (449 lines), validated against vendored schemas with `ajv` [72]. `cffconvert` was evaluated in SPEC-001 §4.4 and **rejected by design** — *"a Python CLI would be a* new *runtime dependency in a pnpm pipeline — one more reason to render in-process with the `yaml` package already present"*; its `references`-conversion limitation is documented there [83]. An install of `cffconvert 2.0.0` exists in `01-hilbert-polya/.venv` but is declared in **no** `pyproject.toml` of the family and invoked by no script — an orphan install to be removed, not adopted [83]. No change of course is proposed.

### 2.5 The Zenodo deposition is created by the webhook, not by the build

Verified: **zero** network calls to `zenodo.org` in any family `scripts/` (the only hit is a badge URL string, `selfcitations.ts:215`); **no** `.github/` directory exists; `.env` holds only `GITHUB_TOKEN`. The actual chain: `pnpm run release` → `release-it` (`.release-it.ts`) → `after:bump` runs `scripts/build.ts` → `syncCitationMetadata` regenerates `CITATION.cff` + `.zenodo.json` → commit/tag/push → GitHub release with assets → **Zenodo's official GitHub integration** ingests the published release and reads `.zenodo.json` from the tag [13][24]. One manual step exists (linking the repo once); every subsequent release is automatic. D-2 keeps this path verbatim.

## 3. Design decisions (recorded, not open)

- **D-1 — SWORD via dependency.** Any SWORD target (HAL, Dataverse-SWORD) uses an existing client — `sword2` [75] against the SWORD v2 Profile [74] — never hand-rolled AtomPub [33]. Python is already a first-class runtime in these repos (`uv`, `verify:py`).
- **D-2 — Zenodo stays official.** Webhook + committed `.zenodo.json`; no migration to the Zenodo REST deposit API [13]. `.zenodo.json` remains committed *because the official channel reads it from the repo* [23].
- **D-3 — Stack stays TypeScript.** The functional requirement decides: the metadata pipeline, release tooling and validation gates are already TS (`citation-js`, `release-it` [16], `ajv`, `tsx`). Python appears only where already present (figures, tests, and D-1's client). Language is not revisited as an open question.
- **D-4 — Two raw files, one-way flow.** `package.json` is the single raw home of *work identity* (extended schema, §4.2); `citation.csl.json` stays the single raw home of *references*. `CITATION.cff` and `.zenodo.json` become **fully derived** (never hand-edited — already family law for `.bib`/`.zenodo.json`, now extended to every field of the CFF) [24].

## 4. Target data model

### 4.1 Raw sources (exactly two files)

```
package.json            work identity: title, abstract, authors, keywords, license,
                        repository, version, doi, deposit type/language/access
citation.csl.json       bibliography: CSL-JSON records (vendored schema gate)
```

### 4.2 `package.json` `metadata` schema (new)

npm documents the standard fields it consumes (`description`, `keywords`, `license`, `repository`, `version`) [87]; the family's `metadata` block is an extension (npm consumes only the fields it documents [87]) and is validated by a **new vendored JSON Schema** `scripts/schemas/package-metadata.schema.json` (compiled with the `ajv` already in `devDependencies`, same pattern as `cff-schema.json`/`zenodo-schema.json`).

| Field | Status | Maps to CFF / Zenodo |
|---|---|---|
| `metadata.citationKey` | exists | README selfcite anchor |
| `metadata.abstract` | exists | `abstract` / `description` |
| `metadata.doi` | exists (concept DOI) | `doi` |
| `metadata.keywordsPrinted` | exists | printed PDF keywords |
| `metadata.authors[]` | **new — the missing raw block** | `authors` / `creators` |
| `metadata.language` | **new** (was hardcoded `citation.ts:384`) | `language` |
| `metadata.resourceType` | **new** (was hardcoded `:380–381`) | `upload_type`/`publication_type` |
| `metadata.accessRight` | **new** (was hardcoded `:382`) | `access_right` |
| `license` (top-level) | exists — now **synchronized** into CFF | `license` |
| `repository.url` (top-level) | exists — now **synchronized** (strip `.git`) | `repository-code` |

The authorship vocabulary inside `metadata.authors[]` replicates **CFF 1.2 field names** (`family-names`, `given-names`, `orcid`, `affiliation`) [86], so the projection `package.json → CITATION.cff` is a deterministic field copy, not a translation — extending the standard (CFF's shape) into an instantiation the build can regenerate correctly. `message` and `cff-version` become generator constants; `version`, `date-released`, `references` stay derived.

### 4.3 Derived artifacts (regenerated every build; never hand-edited)

`CITATION.cff` (GitHub's citation widget parses it [85]; Zenodo falls back to it [23]) · `.zenodo.json` (webhook input [24]) · `src/bibliography.bib` · README selfcite regions · **mirror payloads (new, not committed)**.

### 4.4 In-memory IR

`syncCitationMetadata` already builds the pieces; Phase 0 formalizes a single typed `ReleaseMetadata` object (TS interface) assembled **only** from the two raw files, from which every derived artifact and every deposit payload is rendered. No adapter reads another adapter's output.

## 5. One-way flow

```
HAND-EDITED (raw)
  package.json ────────────┐
  citation.csl.json ───────┤
                           ▼
              IR: ReleaseMetadata  (in memory, typed, schema-validated)
                           │
     ┌─────────────┬───────┴────────┬─────────────────┐
     ▼             ▼                ▼                 ▼
 CITATION.cff  .zenodo.json   bibliography.bib   mirror payloads
 (committed)   (committed)    README regions     (Figshare/Dataverse JSON,
                                                  validated, not committed)
     │             │
     ▼             ▼
 pnpm run release (release-it: bump → build → commit → tag → push → GitHub release)
     │                                │
     ▼                                ▼
 Zenodo official webhook        GH Action · release:published  (§7)
 (D-2, unchanged)               deposit script + GH Secrets
     │                                │
     └──────────────► deposits.json ◄─┘   (state; §7)
```

Invariant: raw files are never written by the build (except `version` by the bumper); the derivation graph is a DAG rooted in the two raw files — no derived file feeds back into a raw file or into its own regeneration; secrets never enter the repo. Two forward edges within the DAG exist and are documented rather than forbidden: `selfcitations` renders the README regions from the freshly-regenerated `CITATION.cff` (its `year` derives from the build-stamped `date-released`, which has no raw home — see §10), and `checksums` hashes the rendered PDF. The CFF edge cannot silently drift: `identity-parity` (§8) fails the build if the CFF disagrees with its `package.json` projection.

## 6. Deposit targets and phases

| Phase | Target | Transport | Typing source |
|---|---|---|---|
| 0 | data model refactor (§4) | — | new `package-metadata.schema.json` + existing vendored schemas |
| 1 | Zenodo (no change) | official webhook [13] | `.zenodo.json` schema (vendored) |
| 2 | Figshare (first mirror; UK public server, REST) | HTTPS REST, personal token | Figshare OpenAPI `swagger.json` [42] → generated types |
| 3 | Dataverse | native JSON API [30] + runtime `datasetSchema` validation | instance's own JSON Schema (dynamic endpoint) |
| 4 | SWORD-only targets *if eligible* (e.g. HAL [33]) | `sword2` (D-1) | SWORD v2 Profile [74] + HAL XSD pinned as repo artifact |

Eligibility of Phase-4 targets (institutional affiliation requirements, moderation) is verified per target before scheduling; no gated-garden targets (arXiv SWORD requires prior arrangements [2], preprint servers moderate submissions before indexing [6]) are adopted [43]. Mirror candidates that require credentials we cannot obtain are dropped, not worked around [35].

## 7. Automation trigger and secrets

**Recommendation: GitHub Action on `release: published` as primary; `pnpm run deposit` as the identical local entry point for manual replay.** The precedent family is established: Figshare ships an official GitHub-upload action [19][41] and Dataverse an uploader action [17]. Three maintained Zenodo actions exist [36][37]. No `release-it-*` plugin exists for any of these targets [60][61].

| | GH Action (recommended) | release-it `after:release` hook |
|---|---|---|
| Failure isolation | mirror failure never affects the release (already cut) | a dead network can fail the release run after tagging |
| Retries | workflow re-run, no local state | re-run `pnpm run release` — impossible post-tag |
| Secrets | GH Secrets, one place, per-repo | `.env` per machine, drifts across machines |
| Infra | one workflow file (none exists today) | none |

Both runners execute the same `scripts/deposit/` module: render payloads from the IR (Phase 0 extracts `pnpm run metadata` so CI can generate payloads **without** LaTeX), validate against the target's schema, POST, record. Secrets: `FIGSHARE_TOKEN` / `DATAVERSE_API_KEY` in GH Secrets for the Action; mirrored in local `.env` (alongside the existing `GITHUB_TOKEN`) for manual replay [20]. No secret is ever committed.

**`deposits.json`:** append-only state (target, version, deposit id, DOI, timestamp). The Action writes it as a workflow artifact and posts it to the release summary — **no automated push back to `main`** (avoids machine→repo commits and trigger loops); the authoritative record is recoverable by querying each target for the concept DOI as related identifier. A locally replayed deposit commits it through the normal human flow.

## 8. Validation gates (added to `pnpm run validate`)

1. `package-metadata.schema.json` on `package.json.metadata` (new).
2. Identity parity test (extends the `keywords-parity` pattern): CFF `license`/`repository-code` are *equal to* the projection from `package.json` — drift becomes a build failure, not a coincidence.
3. Existing gates unchanged: CFF schema, `.zenodo.json` schema, CSL schema, selfcitations `--check`.
4. Mirror payloads: schema-validated before any network call; a payload that fails validation deposits nothing (all-or-nothing per target).

## 9. Acceptance criteria

- [x] `grep` audit: exactly two hand-edited raw files; `CITATION.cff` fully regenerable from a clean checkout (delete → `pnpm run metadata` → identical bytes **modulo the date fields** when regrown off-release-day; byte-identical same-day — `date-released`/`publication_date` stamp `todayInProjectZone()` on every build, existing behaviour). **Verified 2026-12-05:** `citation.ts` reads only `package.json` + `citation.csl.json` (+ schemas); delete → `metadata` → sha256 identical; second run identical (idempotent).
- [x] Two consecutive builds: `sha256sum CITATION.cff .zenodo.json` stable, `git diff` empty. **Verified 2026-12-05:** two consecutive `pnpm run build` → identical `git status --porcelain` digest and identical artifact hashes; `pnpm run validate` exit 0 (33 tests, incl. `identity-parity`).
- [x] `license`/`repository-code` drift impossible (gate 8.2 passes only when synchronized). **Verified 2026-12-05:** induced drift (`license: MIT` in `package.json`) → `identity-parity` fails naming the field and the owner; restore → passes.
- [x] `pnpm run metadata` emits all payloads with no LaTeX toolchain present. **Verified 2026-12-05:** `scripts/metadata.ts` imports only `fs` + `citation.ts`; no LaTeX/docker invocation on the path (the only `compile` hits are `ajv.compile`); run succeeds emitting CFF + `.zenodo.json` + `.bib`.
- [ ] Zenodo path byte-identical behavior: webhook still creates the deposition; concept DOI unchanged. *(Local half verified — `.zenodo.json` differs only in `publication_date`; the webhook half needs a real release, Phase 2.)*
- [ ] One mirror (Figshare) deposits automatically on release with zero manual steps; local replay reproduces it. *(Phase 2.)*

## 10. Decisions and open questions

**Resolved (2026-12-05, author):**

1. **The work is a preprint — `preprint` is the canonical raw value.** `metadata.resourceType: "preprint"` lives in the raw file in canonical vocabulary; each target adapter maps it (Zenodo: `upload_type: publication` + `publication_type: preprint`, byte-equivalent to today's output [24]; Figshare later: its preprint `defined_type` [42]). Two facts recorded with the decision:
   - **Structural tension — carry into the first deposit report (Phase 2):** the CFF 1.2 root `type` enum is `software|dataset` only (vendored `scripts/schemas/cff-schema.json`), so `type: preprint` is *not expressable* [86]; `CITATION.cff` must keep `type: software` while the deposition says preprint, and GitHub's citation widget renders from the CFF [85]. The divergence is schema-forced, not drift — a report should state it once rather than rediscover it.
   - **History — why the raw value must be schema-gated:** the family flip-flopped the Zenodo type in three same-day commits on 2026-07-28/29 — `set upload_type to software for Zenodo` → `remove invalid publication_type from .zenodo.json` (Zenodo accepts `publication_type` only when `upload_type` is `publication`, the pairing the vendored `ZenodoDepositionMetadata` types document as *"Mandatory if upload_type is 'publication'"*) → `set Zenodo upload_type to publication/preprint`. Identical trail in 01 (`51d2a88`, `79bc9d4`, `33b920e`), 02, 03 and 04; 05/06 were scaffolded after the fix. Type errors used to surface only at deposit time — Phase 0's schema gate moves them to build time. **Obligation:** the first report that lands a deposit restates this tension and history if still pertinent then.
2. **Figshare account: personal** [20] — token provisioning enters GH Secrets (Action) and `.env` (local replay) in Phase 2.

**Open:**

3. **Phase-4 eligibility** (HAL affiliation requirements) — verify per target; drop if gated.
4. **`date-released` has no raw home.** The README self-citation `year` (and Zenodo's `publication_date`) come from `todayInProjectZone()` stamped at build time, so `selfcitations` must read the freshly-regenerated `CITATION.cff` — the one documented forward edge of §5. If the family ever wants the release date to be a hand-edited fact (e.g. a fixed preprint submission date instead of "today"), it becomes a third raw field in `package.json.metadata` and the edge disappears. Deferred: current behaviour predates the spec and is byte-stable.

## Sources

[2] https://info.arxiv.org/help/submit_sword.html — arXiv SWORD/APP Deposit API User's Manual
[6] https://asapbio.org/preprint-servers — ASAPbio Preprint Server Directory
[13] https://help.zenodo.org/docs/github/enable-repository — Zenodo Help — Enable a repository (GitHub integration)
[16] https://github.com/webpro/release-it — release-it README (hooks/plugins)
[17] https://github.com/marketplace/actions/dataverse-uploader-action — Dataverse Uploader Action (GitHub Marketplace)
[19] https://github.com/figshare/github-upload-action — figshare/github-upload-action (official Figshare GH Action)
[20] https://info.figshare.com/user-guide/how-to-connect-figshare-with-your-github-account — Figshare — GitHub Upload Action
[23] https://help.zenodo.org/docs/github/describe-software/citation-file — Zenodo Help — CITATION.cff file (precedence note)
[24] https://help.zenodo.org/docs/github/describe-software/zenodo-json — Zenodo Help — Zenodo JSON file (.zenodo.json)
[30] https://guides.dataverse.org/en/latest/api/native.html — Dataverse Native API
[33] https://api.archives-ouvertes.fr/docs/sword — HAL API — Import SWORD
[35] https://help.osf.io/article/691-preprint-moderation-policies — OSF — Preprint moderation policies
[36] https://github.com/zenodraft/action — zenodraft/action (GH Action para Zenodo)
[37] https://github.com/nmfs-opensci/zenodo-gha — nmfs-opensci/zenodo-gha (GH Action Zenodo sin webhooks)
[41] https://github.com/marketplace/actions/figshare-upload-action — Figshare upload action (Marketplace)
[42] https://docs.figshare.com/swagger.json — Figshare swagger.json (item_type 12 = Preprint)
[43] https://doapr.coar-repositories.org/repositories — COAR DOAPR — Directory of Open Access Preprint Repositories
[60] https://registry.npmjs.org/release-it-figshare — npm registry — release-it-figshare (404)
[61] https://registry.npmjs.org/release-it-dataverse — npm registry — release-it-dataverse (404)
[72] https://github.com/citation-file-format/cffconvert — cffconvert (valida/conviete CFF → zenodo, codemeta…)
[74] https://swordapp.github.io/SWORDv2-Profile/SWORDProfile.html — SWORD 2.0 Profile (spec oficial)
[75] https://pypi.org/project/sword2 — sword2 — cliente Python SWORDv2 (PyPI)
[81] https://raw.githubusercontent.com/citation-style-language/schema/master/schemas/input/csl-data.json — CSL-JSON data schema (csl-data.json)
[83] https://raw.githubusercontent.com/citation-file-format/cffconvert/master/README.md — cffconvert README (formatos de salida)
[85] https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files — GitHub Docs — About CITATION files
[86] https://citation-file-format.github.io — Citation File Format (CFF) — landing page oficial
[87] https://docs.npmjs.com/cli/v11/configuring-npm/package-json — npm Docs — package.json
