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
5. **The Dataverse instance is not chosen.** The Phase-3 row of §6 transports through the `native JSON API [30]` against *"instance's own JSON Schema (dynamic endpoint)"*, but no instance survey had been run when this spec was written: a grep of the whole family returns zero candidate instances (Harvard Dataverse, institutional deployments) and [30] is the generic API guide. Unlike Figshare (a managed public server, §6 Phase 2), Dataverse is self-hosted software, so a deposit target requires picking one instance, opening an account there, and obtaining its `DATAVERSE_API_KEY` (§7); the instance's registration and moderation policy is an eligibility question of the same kind as item 3. **Surveyed 2026-12-08 — `docs/reports/20261208_DEP-001_dataverse_and_global_south_deposit_survey.md`:** Harvard Dataverse is the viable frontrunner (open registration, per-user API token, native API + SWORD), Recherche Data Gouv and DataverseNL the backups, ADA and Borealis gated; and no API-deposit route for publications exists in China, Russia or the wider Global South (ChinaXiv, eLibrary, CyberLeninka, Redalyc, AJOL, Shodhganga are web-only or read-only) — OSF Preprints is the single preprint-shaped candidate left to probe. Still open: pick the instance and confirm the dataset-not-preprint mapping before Phase 3 is scheduled. **Updated 2026-12-09:** the instances are chosen and enabled per repository in `package.json` `metadata.deposits.dataverse` — see §10.6, which records the versioned-record design that Phase 3 now ships.

### 10.6 Versioned records

**Status:** resolved 2026-12-09 (author) — implemented in `scripts/deposit/dataverse.ts`, gated by `scripts/tests/deposit.test.ts`, documented in `docs/usage.md` §Deposit and `docs/architecture.md` §Deposit. **Scope:** the Dataverse phase (§6 Phase 3) and its configuration; where §6's Phase-3 row or §7's "the catalog drives the matrix" wording differs from this section, this section is the current one. §4, §8 and the decisions above are untouched.

**The decisions (author; recorded, not open):**

1. **The dataset's `persistentId` is auto-written into `package.json`.** After the first `POST /api/dataverses/{parent}/datasets` the adapter writes `metadata.deposits.dataverse.<ID>.pid` — `JSON.parse` → set the one field → `JSON.stringify(pkg, null, 2)` + newline, the new key placed first in the instance object so the git diff is the pid line and nothing else (every `package.json` of the family round-trips byte-identically through that call) — and logs `✓ pid assigned: doi:… — commit package.json`. The operator commits the file. In CI (`CI` is set) there is nobody to commit: the pid is logged with the same instruction, never written, and never a failure. **From any later release on, a missing pid is a hard, actionable failure**, detected from `deposits.json`, which remembers that the repository has already deposited to that instance: `… already has a deposit in deposits.json but package.json carries no pid — restore metadata.deposits.dataverse.<ID>.pid`. A configured pid the instance does not know fails the same way: `pid doi:… not found on <ID> — fix metadata.deposits.dataverse.<ID>.pid`.
2. **The instance catalog stays in `scripts/deposit/targets.json`; `package.json` declares the ENABLED instances.** `targets.json` is id → `baseUrl` (+ display name) only — `parent` moved out of it, because the collection is a per-repository decision and not a property of the instance's software. `package.json` `metadata.deposits.dataverse` carries `parent` (required), `pid` and `subject` per instance: `05-kkgt` enables all three surveyed instances (`HARVARD` under `omega-pcf` with `pid doi:10.7910/DVN/QUJ92W`, `DATAVERSENL` and `RECHERCHEGOUVFR` under `root`); a repository with no block deposits to no Dataverse instance, and `--target dataverse:<ID>` fails offline naming the field that enables one.
3. **`subject` is an explicit, required field.** `metadata.dataverseSubject` (enum = the 14 controlled-vocabulary values of the standard citation block, verified live against `GET /api/metadatablocks/citation` → `data.fields.subject.controlledVocabularyValues`) with an optional per-instance override `metadata.deposits.dataverse.<ID>.subject`, which wins when present; with neither set the adapter hard-fails before any network call — the schema already requires the base, so this is deliberate double defense. The adapter's `DATAVERSE_SUBJECT` map (`resourceType → subject`) is gone: `resourceType` describes the work, `subject` describes where it is filed, and the two are not derivable from one another.

**The flow** (`depositToDataverse`), with the version state read by one `GET /api/datasets/:persistentId/?persistentId=…` before anything is written:

| `pid` | state | action |
|---|---|---|
| absent | — | create under `parent` → auto-write the pid → upload + publish |
| `doi:…` | HTTP 404 / `ERROR` envelope | hard-fail naming `metadata.deposits.dataverse.<ID>.pid` |
| `doi:…` | `DRAFT` | reuse that draft: upload + publish |
| `doi:…` | `RELEASED` | upload + publish — the upload opens the next draft (verified below) |
| `doi:…` | `IN_REVIEW` | reuse the draft under review, with a warning |
| `doi:…` | anything else | hard-fail rather than guessing what the instance means |

**Endpoint verification (IQSS/dataverse, branch `develop`, read 2026-12-09).** There is **no** `POST /api/datasets/:persistentId/versions`. In `src/main/java/edu/harvard/iq/dataverse/api/Datasets.java` the path `{id}/versions` exists only as GET `listVersions` (line 508) and as PUT `{id}/versions/:draft` — `updateDraftVersion` (line 895), which opens a draft over a released dataset through `ds.getOrCreateEditVersion()` (line 927). The upload endpoint does the same by itself: `POST {id}/add` (Datasets.java line 3231, `addFileToDataset`) → `AddReplaceFileHelper.runAddFileByDataset` → `step_030_createNewFilesViaIngest` → `dataset.getOrCreateEditVersion()` (`src/main/java/edu/harvard/iq/dataverse/datasetutility/AddReplaceFileHelper.java` line 1192) → `Dataset.getOrCreateEditVersion()` (`src/main/java/edu/harvard/iq/dataverse/Dataset.java` lines 410–427: *"if the latest version is released or archived, create a new version for editing"*). The documented `add` call therefore opens the next draft version on its own, and the flow calls no version-create endpoint.

**Publish stays `type=major`** (§6 `PUBLISH_TYPE`): guides.dataverse.org §Dataset Versions — *"If files were added or removed … you must agree to publish the draft as a major version"*.

**Registry.** `deposits.json` entries gained `pid` (the `doi:…` handle exactly as the instance knows it — `doi` stays the family's bare form) and `datasetVersion` (the instance's own `major.minor`, read back after the publish); `version` remains the repository's release version.

**Dry run (§7).** No writes and no state reads: the plan comes from the configuration alone — `create new dataset under {parent}` or `new version on {pid} (version state checked at run time)` — and the workflow matrix is built from the same `metadata.deposits.dataverse` keys (`jq`), so CI and a laptop iterate the identical enabled set.

**Idempotency.** The marker guard (§6 Phase 3) still runs first — an already-recorded `(instance, release)` pair in `deposits.json` skips the target — and stays as the second layer under the pid flow. A draft *we* created is discarded after a failure only when its pid was not recorded: a draft whose pid sits in `package.json` is kept, because re-running reuses it, while a deleted dataset would leave a pid pointing at nothing.

## 11. Zenodo through the REST API (survey; D-2 revisited)

**Status:** surveyed and **deferred** — ruling 2026-12-07: the GitHub integration is depositing again (record 24948557 for `07-rep-wh` landed with v0.2.0), so the API path is shelved while the family concentrates on the merge and on keeping the deposit layer open to other providers; this section stays as the surveyed option, and §6's Phase-1 row and §5's webhook arrow keep describing the current transport until a workflow actually ships · **Date:** 2026-12-07 · **Appended to** the `spec/deposit-dataplane` draft · **Scope:** transport only — §4, §7, §8 and the family's concept-DOI rule are untouched. Every claim below carries either a reproducible command output or a verbatim quote from an official source; anything not backed by one of the two is labelled *(hypothesis)*.

### 11.1 What changes in D-2 — and what does not

D-2 as it stands (§3): *"- **D-2 — Zenodo stays official.** Webhook + committed `.zenodo.json`; no migration to the Zenodo REST deposit API [13]."* This section replaces the **transport half** of that sentence:

| | D-2 today | After this section |
|---|---|---|
| Target | Zenodo, official channel | Zenodo, official channel — unchanged |
| Payload | committed `.zenodo.json` | unchanged (D-4, §4.3) |
| Transport | GitHub integration webhook [13] | REST deposit API [1], called from the §7 GitHub Action |
| Trigger | GitHub release → Zenodo agent | `release: published` → workflow job (§11.6) |
| PDF / `checksums.txt` on the landing page | never — the agent takes the zipball only (§11.5) | uploaded by the job |

Three verified facts force the transport change; none of them can be configured away inside the integration:

1. **It cannot target a record that already exists.** *"It is not possible to link a GitHub repository with an existing Zenodo record. Populating the `doi` field in the Zenodo Metadata File has no effect."* [34] — the family cannot repair, extend or re-shape an existing concept record through it.
2. **Release assets never reach Zenodo.** The agent archives the auto-generated source zip only (family analysis, HANDOFF-002 point 3, citing zenodo/zenodo#1728 — *"creating the release triggers archiving of the Source code files, but not the extra assets"*). Measured today (§11.5): each of the six family records holds **exactly one file**, `omega-pcf/<repo>-<tag>.zip` — hence no preview.
3. **The deposit type cannot outrun the CFF.** The CFF root `type` enum is `software|dataset` (§11.4), while the family's work is a preprint.

What D-2 protects stays protected: Zenodo remains the official channel, `.zenodo.json` stays committed because it *is* the rendered payload, and the family's citation ruling (HANDOFF-002 §D2: *"the ruling (concept/all-versions DOI) stands"*) is unaffected — the API stacks new versions onto the very concept record the integration minted (§11.2.4).

### 11.2 The deposit flow without webhooks

#### 11.2.1 Create a record vs. cut a new version

Two entry points, as officially documented [1]:

| Purpose | Endpoint | Scope | Success |
|---|---|---|---|
| Create a draft (first version of a new concept) | `POST /api/deposit/depositions` | `deposit:write` | `201` |
| Set/replace metadata | `PUT /api/deposit/depositions/:id` | `deposit:write` | `200` |
| Upload files — new files API | `PUT {links.bucket}/{filename}` | `deposit:write` | `200` |
| Upload files — old files API | `POST /api/deposit/depositions/:id/files` | `deposit:write` | `201` |
| Publish | `POST /api/deposit/depositions/:id/actions/publish` | `deposit:actions` | `202` |
| Cut a new version | `POST /api/deposit/depositions/:id/actions/newversion` | `deposit:actions` | `201` |
| Unlock a published record for editing | `POST /api/deposit/depositions/:id/actions/edit` | `deposit:actions` | `201` |

Zenodo's own versioning help says what a new version *is*: *"This is a completely new record with separate metadata, files and persistent identifier, but it is linked to all previous and future versions."* [91] A new record for the identifiers, one chain for the citation — exactly the contract the family needs.

Verbatim semantics (all [1]):

- **Publish** — *"Publish a deposition. Note, once a deposition is published, you can no longer delete it."* → `POST …/actions/publish`, *"Success response — Code: `202 Accepted`"* [1].
- **New version** — *"This action will create a new deposit, which will be a snapshot of the current resouce, inheriting the metadata as well as snapshot of files. The new version deposit will have a state similar to a new, unpublished deposit, most importantly its files will be modifiable as for a new deposit."* [1]
- **Built-in idempotency** — *"Only one unpublished new version deposit can be available at any moment, i.e.: calling new version action multiple times will have no effect, as long as the resulting new version deposit from the first call is not published or deleted."* [1]
- **The identifier trap** — *"NOTES: - The response body of this action is NOT the new version deposit, but the original resource. The new version deposition can be accessed through the `latest_draft` under `links` in the response body. - The `id` used to create this new version has to be the `id` of the latest version. It is not possible to use the global id that references all the versions."* [1]

That last note is the load-bearing line for this family: **`conceptrecid` must never be posted to `newversion`** — it is "the global id that references all the versions". It has to be resolved to the latest version id first (§11.2.4).

#### 11.2.2 `conceptrecid`, `conceptdoi`, `doi`, and `relation.type: isversionof`

The deposit representation itself documents `doi` (*"Digital Object Identifier (DOI). When you publish your deposition, we register a DOI in DataCite for your upload"*), `record_id` (*"Record identifier. This field is only present for published depositions"*) and `state` [1]; the create response shows the concept side directly:

```json
{ "conceptrecid": "542200", "id": 542201, "state": "unsubmitted",
  "links": { "bucket": "…", "publish": "…/depositions/542201/actions/publish",
             "latest_draft": "…" } }
```
[1] *Quickstart — Upload*.

On a **published** record the three identifiers separate cleanly (live, 2026-12-07):

```console
$ curl -sSL https://zenodo.org/api/records/24850819 | jq '{id, doi, conceptdoi, conceptrecid, relations: .metadata.relations}'
{ "id": 24851126, "doi": "10.5281/zenodo.24851126",
  "conceptdoi": "10.5281/zenodo.24850819", "conceptrecid": "24850819",
  "relations": { "version": [ { "index": 1, "is_last": true,
      "parent": { "pid_type": "recid", "pid_value": "24850819" } } ] } }
```

So: `doi` = the version DOI of *this* record; `conceptdoi` = the all-versions DOI (what `package.json` `metadata.doi` holds, family rule); `conceptrecid` = the numeric concept record; the first element of `relations.version` carries `parent.pid_value` = the system-managed link back to the concept. InvenioRDM (the software Zenodo runs) is explicit about who owns that link: *"The `parent.id` is the identifier value that ties together all the different versions of a record (as a concept)."* [93].

**Where `relation.type: isversionof` actually lives.** It is *not* an input on the legacy deposit payload — the version relation is created by the `newversion` action and re-emitted by the serializers. Evidence from the official InvenioRDM records package [94]:

- vocabulary fixture `invenio_rdm_records/fixtures/data/vocabularies/relation_types.yaml`: `- id: isversionof / props: datacite: IsVersionOf / title: en: Is version of` [94];
- Crossref serializer docstring: *"a version DOI links to its concept DOI via `IsVersionOf`"*; DataCite serializer emits `"relationType": "IsVersionOf"` for the parent DOI;
- DataCite's own schema enumerates `IsVersionOf` among relation types [98].

The legacy API *does* expose a manual relation field — `related_identifiers` with `relation` from a controlled vocabulary that includes `isNewVersionOf` / `isPreviousVersionOf` [1] — and the InvenioRDM schema exposes `related_identifiers[].relation_type.id` [93]. **Recommendation:** never hand-write the concept link; it is system-managed (`parent`/`relations.version`) and a manual duplicate would assert the same fact twice. *(Design decision grounded in the quoted schema; Zenodo publishes no sentence forbidding it — hypothesis.)*

#### 11.2.3 What `publish` does to the DOI pair

Official FAQ, verified live 2026-12-07 (`curl -sSL https://zenodo.org/help/versioning` → 200) [15]:

> *"When you publish an upload for the first time, we register two DOIs: a DOI representing the specific version of your record. a DOI representing all of the versions of your record. Afterwards, we register a DOI for every new version of your upload."* [15]
> *"The Concept DOI resolves to the landing page of the latest version of your record."* [15]

And the reserve path, if the family ever wants the version DOI *inside* the artefact: *"Set to `true`, to reserve a Digital Object Identifier (DOI) … The DOI is not registered with DataCite until you publish your deposition, and thus cannot be used before then."* (`prereserve_doi`, [1]); UI equivalent *"Get a DOI now!"* with the caveat *"If you delete the draft upload, the reserved DOI is lost."* [92]. The integration FAQ — *"It is not possible to pre-reserve DOIs before using GitHub integration with Zenodo"* — is quoted by the family's own research (DOI-PIPELINE-001) from `support.zenodo.org`; the live article was unreachable from this machine today *(unverified here)*.

#### 11.2.4 Stacking versions on the record the integration created

Identifiers to reuse, per repository — all resolved live today (`curl -sSL https://zenodo.org/api/records/<package.json metadata.doi suffix>`):

| repo | `package.json` `metadata.doi` (concept) | `conceptrecid` | latest version recid | version DOI | `metadata.version` |
|---|---|---|---|---|---|
| 01-hilbert-polya | `10.5281/zenodo.17619486` | `17619486` | `24618627` | `10.5281/zenodo.24618627` | `2.6.0` |
| 02-odd-zeta | `10.5281/zenodo.19492791` | `19492791` | `24815812` | `10.5281/zenodo.24815812` | `2.2.0` |
| 03-crystalline-worldsheet | `10.5281/zenodo.21343602` | `21343602` | `24618646` | `10.5281/zenodo.24618646` | `1.3.0` |
| 04-mersenne-cr | `10.5281/zenodo.21681394` | `21681394` | `24816414` | `10.5281/zenodo.24816414` | `0.5.0` |
| 05-kk-golden-throat | `10.5281/zenodo.24635463` | `24635463` | `24851149` | `10.5281/zenodo.24851149` | `0.8.0` |
| 06-law-instrument | `10.5281/zenodo.24850819` | `24850819` | `24851126` | `10.5281/zenodo.24851126` | `0.2.1` |

Concept-recid resolution is a documented server behaviour, not a guess:

```console
$ curl -sSI https://zenodo.org/api/records/24850819
HTTP/1.1 302 FOUND
location: /api/records/24851126
$ curl -sSL https://zenodo.org/api/records/24851126/versions | jq -c '.hits.hits[] | {id, doi, conceptdoi, version: .metadata.version}'
{"id":24851126,"doi":"10.5281/zenodo.24851126","conceptdoi":"10.5281/zenodo.24850819","version":"0.2.1"}
{"id":24850820,"doi":"10.5281/zenodo.24850820","conceptdoi":"10.5281/zenodo.24850819","version":"0.2.0"}
```

Both versions carry the same `conceptdoi`; nothing in that chain knows or cares that the first one was minted by the GitHub integration. The stacking procedure the workflow must follow:

1. read `conceptrecid` = strip `10.5281/zenodo.` from `package.json` `metadata.doi` (no secret needed — it is already the raw identity file of D-4);
2. `GET /api/records/<conceptrecid>` → follow the `302` → latest version id (the only id `newversion` accepts [1]);
3. **idempotency check** — if that record's `metadata.version` already equals the release version, stop (§11.6);
4. `POST /api/deposit/depositions/<latest_id>/actions/newversion` → `201`, read `links.latest_draft` for the new draft id;
5. upload files to the draft's bucket, `PUT` metadata, `POST …/actions/publish` → `202`;
6. the concept DOI never changes; a new version DOI is registered for the new version [15].

Why the record survives the integration being switched off, and why the API keeps accepting versions: the deposit representation lists `owner` — *"User identifier of the owner of the deposition."* [1] — and InvenioRDM records carry *"Every record has a `parent` and that parent connects all versions of a record together … ownership for now"* with `parent.access.owned_by.user` [93]. Removal is a *separate, explicit* act — *"A tombstone is created when a record is removed from the system"* [93]. Zenodo publishes **no** sentence saying "disabling the GitHub integration changes API access to existing records"; the conclusion that it does not is a *(hypothesis)* — high confidence, because (a) the toggle is documented only as a repository link [88], (b) nothing in the `newversion`/`publish` contract mentions the integration [1], and (c) every API tooling guide instructs users to disable the integration and then carry on with the same records (virtualcell/zenodo-maint: *"Zenodo's native GitHub integration cannot be pointed at a pre-existing record (it always creates its own concept), so it must stay disabled when you use this tool"* [96]).

### 11.3 Authentication, secrets, and what the disabled integration changes

Official contract [1]:

> *"All API requests must be authenticated and over HTTPS."* [1]
> *"Go to your Applications, to create a new token."* · *"Select the OAuth scopes you need (for the quick start tutorial you need `deposit:write` and `deposit:actions`)."* [1]
> Scopes table: *"`deposit:write` — Grants write access to depositions, but does not allow publishing the upload."* · *"`deposit:actions` — Grants access to publish, edit and discard edits for depositions."* [1]
> Transport: *"An access token must be included in all requests. The recommended and more secure method is using HTTP headers: `Authorization: Bearer <token>`."* [1]

Two scopes are mandatory for the flow of §11.2 (`publish` and `newversion` both require `deposit:actions`). The token must be minted on the **same Zenodo account that owns the six records** — ownership is the `owner` field of §11.2.4, so a token from another account gets `403 Forbidden: … missing scopes` (documented error class, [1]).

**Env-var naming and the secrets doctrine.** `ZENODO_TOKEN` is the name the family's own 2026 workflow used and the name `nmfs-opensci/zenodo-gha` documents (*"Add the token to your GitHub repository secrets as `ZENODO_TOKEN`"*) [37]; `zenodraft/action` uses `ZENODO_ACCESS_TOKEN` [36]. Pick **`ZENODO_TOKEN`** (family precedent) and keep the doctrine already written into this spec — *"secrets never enter the repo"* (§5), *"GH Secrets, one place, per-repo"* vs `.env` per machine (§7 table), *"No secret is ever committed"* (§7). Local `.env` is gitignored (`.gitignore:1: .env`, verified in 05-kk-golden-throat) and today holds only `GITHUB_TOKEN`. Consistent with the operator's wider rule, the token is minted in Zenodo, stored once in the secret manager as the source of truth, and mirrored into GitHub Actions secrets for CI — never written to a dotfile, never committed. Optional non-secret companion: `ZENODO_CONCEPTRECID` is *not* needed, because it is derivable from `package.json` (§11.2.4).

**What changes when the GitHub integration is disabled.**

| | Before | After |
|---|---|---|
| Webhook | fires on `release: published`, agent archives the tag [88][89] | silent — no agent run, no Zenodo-side ingestion |
| Deposits | created by Zenodo, after an unbounded wait (*"Wait for the release to be processed. This could take some time, depending on the size of the release file and the load of Zenodo at that time."* [89]) | created by the workflow, on demand, with visible logs |
| Existing records | unchanged | unchanged *(hypothesis, §11.2.4)* |
| Concept/version DOIs | minted on first publish [15] | identical mechanism [1] |
| New requirement | — | `ZENODO_TOKEN` secret + the workflow |

The disable step itself is the same slider as the enable step: *"Find a repository you wish to enable, then toggle the slider to connect it to Zenodo"* [88] — the documented UI never describes a delete, and nothing in the docs associates toggling with record removal (removal is the tombstone of [93]).

### 11.4 The metadata payload: what the integration derives vs. what the API lets the family state

**What the integration derives today.** From the integration's own documentation [34]:

- *priority*: *"Data in the `.zenodo.json` file has the highest priority, followed by information in the `CITATION.cff` file, and then details in the `LICENSE` file."* and *"If a GitHub repository has both a Zenodo metadata file and a citation metadata file, the Zenodo agent will ignore the citation metadata file completely."* (mirrored verbatim by Zenodo's help page: *"only the `.zenodo.json` metadata will be used … The `CITATION.cff` metadata will be ignored by Zenodo"* [97]);
- *CFF reach*: *"Only a subset of the citation metadata fields is interpreted by the Zenodo agent. These fields are `abstract`, `authors`, `keywords`, `license`, `title` and `message`."* [34] — the CFF root `type` is **not** among them;
- *verbatim pass-through*: *"Every information defined in the Zenodo metadata file is transmitted to the resulting Zenodo record as is."* [34].

**What the API accepts.** The deposit metadata schema [1] gives the family fields the integration path never exposed as first-class inputs:

| field | official text [1] |
|---|---|
| `upload_type` | controlled vocabulary: `publication`, `poster`, `presentation`, `dataset`, `image`, `video`, `software`, `lesson`, `physicalobject`, `other` |
| `publication_type` | *"Yes, if upload_type is `publication`."* — vocabulary includes `preprint`, `article`, `report`, … |
| `communities` | *"List of communities you wish the deposition to appear. The owner of the community will be notified, and can either accept or reject your request."* — `[{"identifier":"ecfunded"}]` |
| `related_identifiers` | `identifier` + `relation` (controlled vocabulary incl. `isNewVersionOf`) + `resource_type` |
| `version` | *"Version of the resource. Any string will be accepted, however the suggested format is a semantically versioned tag"* |
| `language` | *"Specify the main language of the record as ISO 639-2 or 639-3 code"* — `eng` |
| `prereserve_doi` | see §11.2.3 |

Live proof that this is what the family's records already look like (the integration path produced them from `.zenodo.json`):

```console
$ curl -sSL https://zenodo.org/api/records/24851126 | jq -c '.metadata.resource_type'
{"title":"Preprint","type":"publication","subtype":"preprint"}
$ curl -sSL https://zenodo.org/api/records/24851126 | jq -c '.metadata | {upload_type, publication_type}'
{"upload_type":null,"publication_type":null}
```
(The modern records API returns `resource_type` object and no legacy `upload_type`; the deposit API of [1] still speaks `upload_type`/`publication_type`. Both are the same fact — `publication` + `preprint` — in the two documented encodings.)

**The `CFF type: software` vs `preprint` question.** Family evidence:

```console
$ jq '.properties.type.enum' scripts/schemas/cff-schema.json
["dataset","software"]
$ grep -n '^type' CITATION.cff
7:type: software
```

So the CFF can only ever say `software` (or `dataset`), while the deposit says `publication`/`preprint` — the divergence recorded in §10. **Under the API this stops being a constraint:** the deposit type is stated in the payload (table above), the CFF keeps `type: software` for GitHub's citation widget [85], and neither can contradict the other because neither feeds the other. The API also lets the family state what the CFF cannot at all — `communities`, `related_identifiers` relations, `language`, `access_right`, `prereserve_doi` — and lets it pick `upload_type: software` *with* a `publication_type`, or `publication`/`preprint`, on a per-release basis without touching the CFF schema. The 2026-07-28/29 flip-flop history in §10 becomes impossible to repeat: the pairing rule (`publication_type` only valid when `upload_type` is `publication`) is now written in the payload schema gate rather than discovered at deposit time.

### 11.5 Files: the PDF preview, checksums, source

**Current state (live, 2026-12-07)** — the reason the landing page has no preview:

```console
$ curl -sSL https://zenodo.org/api/records/24851126 | jq -c '.files[] | {key, size, checksum}'
{"key":"omega-pcf/06-law-instrument-v0.2.1.zip","size":1991106,"checksum":"md5:7c671cf39cae2db50fcb1e9764bcda8e"}
```

One file, the source zip. No PDF ⇒ no preview. The release *does* ship the PDF: `.release-it.ts` `github.assets: ['build/document-v*.pdf', 'checksums.txt']` (verified in the repo), and the agent ignores release assets [34]-adjacent family evidence (HANDOFF-002 point 3, zenodo/zenodo#1728).

**How the API attaches them.** Two documented routes [1]: the new files API (`PUT {bucket}/{filename}`, *"To use the new files API we will do a PUT request to the bucket link. The bucket is a folder-like object storing the files of our record."*, streamed with `curl --upload-file`) and the old one (`POST /api/deposit/depositions/:id/files` multipart, `data={'name': …}`, `files={'file': …}` → `201` with `{"checksum": "2b70…", "name": "myfirstfile.csv", …}`). Limits: *"You can upload up to a 100 files and a total volume of 50GB"* [90]. The upload response carries the server-side checksum (`"checksum": "md5:…"`), which is how the job can assert that what Zenodo holds equals `checksums.txt`.

**Why the preview then appears.** Official rule [90]:

> *"By default, the first previewable file in alphanumeric order will be the one being displayed on the your record landing page. You can change the default previewed file by checking the checkbox in the **Preview** column."* [90]

and the record schema field [93]: *"The `default_preview` field names the filename of the file which should by default be shown on the record landing page."* (`{ "default_preview": "paper.pdf" }`).

Consequence for the file set per version: `document-v<version>.pdf` (previewable, sorts before `omega-pcf/…zip` because `d` < `o`), `checksums.txt`, and the source zip. Naming the PDF so it sorts first is the zero-assumption path; explicitly setting `default_preview` is the belt-and-braces path *(hypothesis: whether the **legacy** deposit API of [1] accepts a `default_preview` input is unverified — the documented UI route is the Preview checkbox [90], and the InvenioRDM field is documented on the records side [93])*.

### 11.6 The GitHub Actions shape

**Where it sits in the family's Actions phase (§7).** §7 already recommends *"GitHub Action on `release: published` as primary; `pnpm run deposit` as the identical local entry point for manual replay"* with *"one workflow file (none exists today)"* — verified today: none of the eight family checkouts (`01-hilbert-polya`, `02-odd-zeta`, `03-crystalline-worldsheet`, `04-mersenne-cr`, `05-granularity`, `05-kk-golden-throat`, `06-law-instrument`, `07-rep-wh`) has a `.github` directory at all (each prints `no .github`), and the only workflow anywhere under `/mnt/media/dev` that belongs to a repo we own is `m12/.github/workflows/lean_action_ci.yml`, unrelated; `jq -r '.scripts | keys[]' package.json` shows no `deposit` script yet. The Zenodo job is simply the first instance of that shape: **one new file `.github/workflows/zenodo-deposit.yml`, one job, same module (`scripts/deposit/`) that `pnpm run deposit` runs locally.**

**Trigger.** `on: release: types: [published]` — the family's own 2026 workflow used exactly this, both Zenodo actions document it (nmfs: *"on: release: types: [published]"* [37]; zenodraft: *"Publishing a GitHub release … any non-draft releases and prereleases that you make via GitHub's releases page will in turn trigger the workflow"* [36]), and it is the event `release-it` emits via `github.release: true` (`.release-it.ts`). Tag push (`on: push: tags: 'v*'`) was the alternative in 01's earlier `release.yml` (`c040a11`, 2025-11-16) and was itself removed as *"redundant"* (`5fd2f0f`, 2025-11-18) — do not resurrect it: a tag can be pushed without a published release, which would deposit before the assets exist.

**Job skeleton** (design; endpoints and guards all from §11.2):

```yaml
name: Deposit to Zenodo
on:
  release:
    types: [published]
permissions:
  contents: read
jobs:
  deposit:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Render payload (no LaTeX)
        run: pnpm run metadata            # §7: CI generates payloads without LaTeX
      - name: Resolve concept → latest version id
        env:
          ZENODO_TOKEN: ${{ secrets.ZENODO_TOKEN }}   # secret manager → GH Secrets
        run: |
          REC=$(jq -r '.metadata.doi' package.json | sed 's#10.5281/zenodo.##')
          LATEST=$(curl -s -o /dev/null -w '%{redirect_url}' -H "Authorization: Bearer ***" \
                   "https://zenodo.org/api/records/${REC}" | grep -o '[0-9]*$')
          VER=$(curl -s -H "Authorization: Bearer ***" \
                 "https://zenodo.org/api/deposit/depositions/${LATEST}" | jq -r '.metadata.version')
          if [ "$VER" = "${GITHUB_REF_NAME#v}" ]; then
            echo "already deposited: ${VER}"
            exit 0
          fi
          curl -s -X POST -H "Authorization: Bearer ***" \
               "https://zenodo.org/api/deposit/depositions/${LATEST}/actions/newversion"
      - name: Upload files (PDF + checksums + source) and publish
        run: …  # PUT {bucket}/document-v*.pdf, PUT {bucket}/checksums.txt,
                # PUT {bucket}/<zipball>, PUT metadata, POST …/actions/publish (202)
      - name: Record state (artifact only)
        run: …  # deposits.json → workflow artifact; NO push to main (§7)
```

**Idempotency guard — never a second record for the same version.** Three independent layers, each grounded:

1. **Pre-check (primary).** Compare the latest version's `metadata.version` against the release tag (`${GITHUB_REF_NAME#v}`) and exit `0` if equal — this is what makes a re-run, a duplicate trigger, and the transition window (integration *and* workflow both live) safe. The version label is trustworthy because the integration transmits it verbatim (*"Every information defined in the Zenodo metadata file is transmitted … as is"* [34]) and `package.json` `version` is the single bumper-owned raw field (§2.1).
2. **Server-side guarantee.** `newversion` cannot create two drafts: *"calling new version action multiple times will have no effect, as long as the resulting new version deposit from the first call is not published or deleted"* [1].
3. **Never `POST /depositions` in the steady state.** `POST /api/deposit/depositions` is only for the *first ever* version of a concept that does not exist yet; for the six family repos the concept already exists (§11.2.4), so the job only ever runs `newversion`. A `POST` here is the failure mode that mints a second concept record — the exact defect the integration docs make unavoidable (*"It is not possible to link a GitHub repository with an existing Zenodo record"* [34]).

`deposits.json` stays what §7 says it is: an append-only workflow artifact and release summary, *"no automated push back to `main`"*, with the authoritative state recoverable by querying the API for the concept DOI (§11.2.4).

**Where it replaces the current hook.** The webhook and the job listen to the *same* event (`release: published`), so the two must not both be armed: exclusivity is a functional consequence, not a quoted Zenodo rule — the family already recorded this (*"Zenodo's own docs never state this exclusivity in one sentence — it is a functional consequence, not a quoted rule"*, HANDOFF-002 §D2 correction), and the API tooling ecosystem states it plainly (*"Only one publisher should archive a repo, or you get duplicate/forked concept DOIs … so it must stay disabled when you use this tool"* [96]).

### 11.7 The old Zenodo-API Actions in the family (history)

None exists in any working tree today — every family checkout reports `no .github` (§11.6); the workflows below live only in git history:

| repo | add | last change | delete | file |
|---|---|---|---|---|
| 01-hilbert-polya | `798a819` 2026-07-28 *feat(ci): add Zenodo upload workflow via REST API* | `c495aed` 2026-07-29 (zipball fix) | `89a0bc6` 2026-07-29 | `.github/workflows/zenodo-upload.yml` (+ 4 investigation docs) |
| 02-odd-zeta | `bddc623` 2026-07-28 | `9158243` 2026-07-29 | `bfa6cde` 2026-07-29 | same path |
| 03-crystalline-worldsheet | `f2cce11` 2026-07-28 | `4336ce7` 2026-07-29 | `64c7157` 2026-07-29 | same path |
| 04-mersenne-cr | `f92cad8` 2026-07-28 | `c91be77`, `5487981`, `f3fa9e5`, `d2d2c4d`, `885a6ba` (5 fixes, two of them self-reverted) | `3fb6f9c` 2026-07-29 | same path |

Also in 01: `.github/workflows/release.yml` (`c040a11` 2025-11-16, *Add GitHub Actions workflow for automatic releases with PDF*, tag-push trigger, `softprops/action-gh-release`, hard-coded DOI `10.5281/zenodo.17619486` in the body) — removed `5fd2f0f` 2025-11-18 as *"redundant"*; it never touched the Zenodo API, it only created the GitHub release.

**What they did right** (keep): `release: types: [published]` trigger; `gh release download --archive zip` for the source archive (the fix in `c495aed`/`d5f93ca` after `gh api --output` turned out not to exist); `newversion` rather than `POST /depositions` for every release after the first; deleting inherited files before re-upload; uploading **all** release assets, not just the zip; `PUT` of the whole `.zenodo.json` as `metadata`; `permissions: contents: read` (least privilege); printing `doi_url` at the end.

**What they got wrong** (do not inherit):

- **Hard-coded `ZENODO_DEPOSITION_ID` secret.** The id posted to `newversion` was the *first* deposition, but *"The `id` used to create this new version has to be the `id` of the latest version. It is not possible to use the global id that references all the versions"* [1] — the design breaks after the second version. The replacement (`d2d2c4d`, create-if-missing) was written and **reverted the same day** (`323823a`).
- **No idempotency guard at all** — no version comparison, so a re-run or a double trigger would cut another version; and the "create if missing" branch would have minted a *second concept record* whenever the secret was absent.
- **Placeholder-file hack** (`echo placeholder > placeholder.txt` → upload → publish, in 04) — a publish driven by a dummy file to unlock the state machine.
- **Type drift**: 04's workflow hard-coded `"upload_type": "software"` for a preprint — the exact §10 flip-flop, moved into YAML.
- **`curl -sf` swallowing error bodies** — later commits (`c91be77`, `885a6ba`) added `HTTP %{http_code}` output precisely because failures were invisible.
- **A discovered sequencing assumption**: `885a6ba` asserts *"edit() required before newversion for state transition"* — plausible for a record left locked by a failed integration run, but it is a workaround, not documented behaviour [1] (the `edit` doc only says *"Unlock already submitted deposition for editing"*, with `409 … please wait 5 minutes`). Reverted `f817283` the same day.

**Maintenance status:** last touched 2026-07-29 in every repo, deleted that day, never re-added. The third-party actions the family compared then are still live today (`api.github.com/repos` → `pushed_at`): `megasanjay/upload-to-zenodo` 2026-12-05 [95], `nmfs-opensci/zenodo-gha` 2026-08-13 [37], `virtualcell/zenodo-maint` 2026-10-10 [96], `zenodraft/action` 2024-02-08 [36] — i.e. the two most relevant references have not been touched since the family's own analysis, which is an argument for the in-family `scripts/deposit/` module (D-3, §7) rather than a marketplace action.

### 11.8 The previous failed attempt

Two different failures, both on 2026-07-29, both documented in-repo:

**(1) The integration itself failed in production.** `docs/zenodo-bug-report.md` (added `798a819`, deleted `89a0bc6`, recovered with `git show c495aed:docs/zenodo-bug-report.md`):

> *"Error: `Record '21662216' has no file 'omega-pcf/04-mersenne-cr-v0.2.1.zip'`. Affects all 4 repos: 01-hilbert-polya, 02-odd-zeta, 03-crystalline-worldsheet, 04-mersenne-cr."*
> *"Zenodo GitHub integration receives the webhook · Creates a record (e.g. 21662216) · Fails to attach the source zip archive · The `zipball_url` IS present in the GitHub payload"*
> *"The CITATION.cff displayed on Zenodo is wrong — shows: `cff-version: 1.1.0 … family-names: Joe` … This is NOT our CITATION.cff"*

This is the concrete instance of the "unreliable dashboard" symptom the operator reports: the record exists but is empty, so the panel's listing and the record's contents disagree.

**(2) The API workflow failed on file upload and was reverted.** `docs/zenodo-upload-issue.md` (added `5c8fe7e` 2026-07-29, 04-mersenne-cr):

> *"File uploads to Zenodo's REST API fail with: `{"status": 400, "message": "The file upload transfer failed, please try again."}`. This affects both: PUT to bucket URL (new files API) … POST multipart (old files API)."*
> *"Token has correct scopes (`deposit:write`, `deposit:actions`) · Deposition creation works fine · Metadata updates work fine · Only file uploads fail · Tested with multiple tokens, multiple depositions, multiple curl approaches · Both `curl` and Python `requests` fail from local machine · Upload takes 10-12s before failing (suggesting timeout, not auth)"*
> *"Local testing from our server fails due to network/infrastructure issues; Waiting for GitHub Actions run to confirm if runner-based upload works"*

Then the revert, in four repositories with the same message (`89a0bc6`, `bfa6cde`, `64c7157`, `3fb6f9c`, 2026-07-29):

> *"Remove the custom Zenodo upload GitHub Action that proved unreliable. Revert to native Zenodo sync via `.zenodo.json` (generated by citation.ts from CITATION.cff) which handles the GitHub-Zenodo webhook automatically. Also removes investigation docs: zenodo-actions-comparison, zenodo-bug-report, zenodo-github-actions-migration, zenodo-implementation-spec."*

**Why it failed, diagnosed.** The documented cause is *local network* (both upload routes, from this machine, 10–12 s then 400; creation and metadata succeeded — an upload-path failure, not an auth or schema failure). On top of that the design had the defects listed in §11.7 (stale deposition id, no guard, placeholder publish). The family's own later ruling (HANDOFF-002 §D2 correction, 2026-11-29) closed the question for *then*: *"the family already attempted it … was reverted on 2026-07-29 (`89a0bc6`) because it 'proved unreliable'. Not recommended as part of this ruling; it is a separate CI project with a non-seamless migration (disable sync → sandbox rehearsal → token secret → downtime risk)."* This section is that separate project, scoped deliberately: same module (§7), sandbox first (§11.9), guards from §11.6.

**What has changed since** (so the 2026-07 verdict is not simply inherited): the upload failure was local-network, and GitHub runners are a different network — untested *(hypothesis)*; the endpoint docs are unchanged and still official [1]; the action ecosystem moved (`megasanjay/upload-to-zenodo` pushed 2026-12-05 [95]); and the Zenodo help URLs the family cites moved — `curl` shows `https://help.zenodo.org/docs/github/enable-repository` → **404**, `…/docs/github/describe-software/citation-file` → **404**, `…/docs/github/describe-software/zenodo-json` → **404**, while the new paths `https://help.zenodo.org/docs/vcs/enable-repository/`, `…/docs/vcs/describe-software/` → **200** (so `[13]`, `[23]`, `[24]` in this document's Sources are stale URLs, now superseded by `[88]`, `[97]`).

### 11.9 Migration sequence and rollback

Pre-flight (read-only, run today unless noted):

1. **Inventory the concept records** — §11.2.4's table, one `curl` per repo; all six resolve, all with `conceptdoi` + `conceptrecid`.
2. **Prove the concept is addressable by API without any write** — `curl -sSI https://zenodo.org/api/records/<conceptrecid>` returns `302` to the latest version (§11.2.4 output).
3. **Mint the token** — Zenodo → Applications → new token with `deposit:write` + `deposit:actions` [1]; store it in the secret manager; mirror to GitHub Secrets as `ZENODO_TOKEN` (§11.3).
4. **Rehearse on the sandbox** — `https://sandbox.zenodo.org`, separate account/token, test DOIs `10.5072` instead of `10.5281` (*"The sandbox environment will issue test DOIs using the 10.5072 prefix instead of Zenodo's normal prefix (10.5281)"* [1]). Full flow: `newversion` → files → `publish`, plus a deliberate second run to watch the idempotency guard exit `0`.

Switch (per repository, one at a time — 06-law-instrument is the safest pilot: it is public, has two versions, and is the only repo whose concept DOI is pinned in this family's skill):

5. **Turn the integration off** — Zenodo → profile → GitHub → the repository's slider [88]. Verify: `gh api repos/omega-pcf/<repo>/hooks` shows no `zenodo.org/api/hooks/receivers/github/events` with `active: true` (the check the family used in 2026-11), and the Zenodo panel no longer lists the repo as connected.
6. **Re-verify the records still answer** — repeat steps 1–2; if any `404`, stop: the concept chain is the thing being protected.
7. **Merge the workflow** (§11.6) with the guard in place. Because the guard compares versions, a release published *before* step 5 is harmless: the job sees `metadata.version == tag` and exits without touching anything.
8. **Cut the next release** with `pnpm run release`; verify: `curl -sSL https://zenodo.org/api/records/<conceptrecid>` → new latest id, same `conceptdoi`, `metadata.version` = new version, `.files[]` now contains `document-v*.pdf` + `checksums.txt` + the zip, and the landing page shows the preview (§11.5).
9. **Repeat 5–8 for the remaining five repos**; then update this spec's §6 Phase-1 row and the §5 diagram (a follow-up edit, not part of this survey).

Rollback, in this order:

- **R1 — stop the job first:** delete or `on: workflow_dispatch`-only `.github/workflows/zenodo-deposit.yml`. Never leave the job armed while the integration is re-enabled: both listen to `release: published`, and the documented result of two publishers is duplicate concepts (*"Only one publisher should archive a repo, or you get duplicate/forked concept DOIs"* [96]).
- **R2 — re-enable the integration:** the same slider [88]. Nothing about the records changes; the next release is archived by the agent again, as before.
- **R3 — verify the chain survived:** the §11.2.4 `curl`; `conceptdoi` must be byte-identical to the table. It is immutable by construction — *"When you publish an upload for the first time, we register two DOIs"* and only new version DOIs are added afterwards [15].
- **R4 — orphan drafts:** if the job died between `newversion` and `publish`, the draft is unpublished and holds no DOI; `POST …/actions/discard` or delete it from *My uploads* (the `newversion` contract means the next run reuses it instead of creating a second one [1]).
- **R5 — never delete a published record as a rollback:** *"Note, once a deposition is published, you can no longer delete it"* [1], and removal leaves a tombstone [93].

### 11.10 Open questions and hypotheses

1. *(hypothesis)* Disabling the integration leaves existing records, ownership and the version chain untouched and the API keeps accepting `newversion` — high confidence, no official sentence exists (§11.2.4). Cheapest confirmation: run steps 3–4 of §11.9 against **one** repo in the sandbox-shaped way before touching production.
2. *(unverified)* Whether file upload from a GitHub-hosted runner succeeds where this machine failed with `400 "The file upload transfer failed, please try again."` (§11.8). Sandbox rehearsal answers it without risk.
3. *(unverified)* Whether the legacy deposit API accepts `default_preview`; otherwise rely on the alphanumeric-order rule [90] (§11.5).
4. *(hypothesis)* `POST /api/deposit/depositions` is safe to use only for a concept that does not exist yet; for the six existing concepts it must never run (§11.6, guard 3).
5. *(open)* Whether `communities` should be used at all — it submits a request the community owner must accept [1]; no family community exists today.
6. *(open)* The support FAQ quoted by DOI-PIPELINE-001 (`support.zenodo.org` article 73) could not be fetched from this machine; if the pre-reserve path is ever adopted, re-verify it live before citing it as authority.
7. *(stale-reference debt)* Sources `[13]`, `[23]`, `[24]` point at `help.zenodo.org/docs/github/…` paths that now return 404 (§11.8); `[88]`/`[97]` are their live replacements. Rewriting those three entries is left to the next pass so this survey stays an append.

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
[1] https://developers.zenodo.org/ — Zenodo (CERN) — REST API: depositions, actions (publish/newversion/edit), scopes, files, `prereserve_doi`
[15] https://zenodo.org/help/versioning — Zenodo FAQ — DOI versioning (concept vs version DOI, two DOIs on first publish)
[88] https://help.zenodo.org/docs/vcs/enable-repository/ — Zenodo Help — Enable a repository (live path; replaces the 404 `/docs/github/enable-repository` of [13])
[89] https://help.zenodo.org/docs/vcs/archive-software/vcs-upload/ — Zenodo Help — Archive a release from GitHub or GitLab (Software Heritage; "Wait for the release to be processed")
[90] https://help.zenodo.org/docs/deposit/manage-files/ — Zenodo Help — Manage files (default preview rule, 100 files/50GB)
[91] https://help.zenodo.org/docs/deposit/manage-versions/ — Zenodo Help — Manage versions ("completely new record … linked to all previous and future versions")
[92] https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/ — Zenodo Help — Digital Object Identifier (reserve a DOI, "If you delete the draft upload, the reserved DOI is lost")
[34] https://rue-a.github.io/github-zenodo-integration/documentation/ — Zenodo-GitHub-Integration documentation (metadata priority, CFF field subset, Limitations)
[93] https://inveniordm.docs.cern.ch/reference/metadata/ — InvenioRDM — Metadata reference (`parent.id`, `default_preview`, tombstone, `related_identifiers.relation_type`)
[94] https://github.com/inveniosoftware/invenio-rdm-records/blob/master/invenio_rdm_records/fixtures/data/vocabularies/relation_types.yaml — InvenioRDM relation types vocabulary (`isversionof` → DataCite `IsVersionOf`)
[95] https://github.com/megasanjay/upload-to-zenodo — GitHub Action — upload-to-zenodo (Marketplace; `newversion` + all release assets)
[96] https://github.com/virtualcell/zenodo-maint — Zenodo record maintenance workflows (README: sync "must stay disabled" when using the API)
[97] https://help.zenodo.org/docs/vcs/describe-software/ — Zenodo Help — Describe software (live path; replaces the 404 `/docs/github/describe-software/zenodo-json` of [24])
[98] https://github.com/datacite/datacite/blob/master/datacite/schemas/datacite-v4.5.json — DataCite schema v4.5 (`IsVersionOf` relation type)
