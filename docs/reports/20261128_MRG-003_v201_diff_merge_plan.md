# The v201 provenance — zone diffs, conflict census and merge plan

| Field | Value |
|---|---|
| **id** | `MRG-003` |
| **title** | The v201 provenance — zone diffs, conflict census and merge plan |
| **status** | report only — nothing of v201 integrated; this document is the plan every wave appends to; it supersedes the plan of `MRG-002` (v197, never executed) |
| **date** | 2026-11-28 |
| **version** | 1.0 |

**Scope.** Repository `05-kk-golden-throat`, written from HEAD `186ffeb`
(clean tree; `main` ahead of origin by two commits, both docs-only; no
tags) against the incoming author round `~/Downloads/articulo9_v201.zip`
(12 files), unpacked outside the repository at
`…/cache/scratch/art9_v201/`. Three-way sides: **base** = `dddbce5`
(2026-11-18, last `main.tex` commit of the v138 campaign window —
everything after is our post-round standardisation and counts as
ours-to-preserve), **ours** = `main.tex` at HEAD (2692 lines, unchanged
since MRG-002), **theirs** = `kk_golden_throat_v201.tex` (2952 lines). It
deliberately does not touch: `02-odd-zeta` (a parallel agent works
there), the release (operator GO-gated), and any push (order-gated; this
campaign commits locally only).

**Relationship to `MRG-002`.** `MRG-002` (2026-11-27) planned round v197
and was never executed: the operator ruled *skip* when the v201 provenance
arrived before W1. Per the reports convention, `MRG-002` stays a dated
snapshot and is not edited; its recon remains valid evidence where the
zones did not change, and this plan re-measured every number against
v201 itself. §2.7 states the v197 → v201 delta.

## 1. Corpus and method

Zip inventory (size in bytes, md5 prefix — measured from the unpacked
tree, `recon_v201.out`):

| file | bytes | md5-8 |
|---|---|---|
| `kk_golden_throat_v201.tex` | 378282 | `bae96d2d` |
| `TorreKK_LYR_v43.lean` | 83180 | `5b55413d` |
| `reproduce_v201.py` | 195917 | `64633c95` |
| `figuras_v201.py` | 46651 | `ab279163` |
| `fig_background.pdf` | 187361 | `22f4f18c` |
| `fig_granularity.pdf` | 27628 | `a4ebb2cd` |
| `fig_mobius_throat.pdf` | 46105 | `b966f449` |
| `fig_throat_tiling.pdf` | 81975 | `8373ee51` |
| `fig_tilings_strip.pdf` | 1345447 | `8c6f630c` |
| `pdfdata/NNPDF23_lo_as_0130_qed_0000.dat` | 1052028 | `c4473f5c` |
| `run_v201_all.txt` | 59082 | `f501b53b` |
| `kk_golden_throat_v201.pdf` | 2616212 | `858266ac` |

The round ships no build, edit or log scripts this time (the v197 zip
carried eight `buildNNN.py`, `editsNNN.py`, `retroNNN.py` and its logs;
none of them was ever ported, and none is needed now).

Method: `git show dddbce5:main.tex` → `mrg002/base_v138state.tex`;
three-way via `git merge-file --diff3` (`merged3_v201.tex`, conflict heads
in `mrg003/`); numstats via `git diff --no-index --numstat`; mark, cite,
Lean and apparatus censuses via `mrg003/recon_v201.py`, `recon_fix.py`,
`recon2.py`, `recon3.py` (outputs in `mrg003/`); figure text via
`pdftotext` with normalised comparison and char-level verification; page
counts via `pdfinfo`.

## 2. Zone summaries

### 2.1 Manuscript (`main.tex` ↔ `kk_golden_throat_v201.tex`)

Line counts and numstats:

| diff | added | removed |
|---|---|---|
| base → theirs (his cumulative delta + the reverse-conversion noise) | +1603 | −1184 |
| ours → theirs (the direct diff) | +1604 | −1344 |
| **v138 raw → v201 raw (his true content delta)** | **+1236** | **−927** |
| v197 raw → v201 raw (the delta the skip discarded) | +199 | −117 |

Sections: ours 14, theirs 15 (identical to the v197 layout: `What is not
claimed` → `Limitations and future work` with the label `sec:not`
retained; `Notation` added after `Code and data`). **New in v201:** the
`Discussion` is restructured into twelve subsections — `Description`,
`Demi-regularities`, `Abduction`, `The necessity of a maximal use of the
space of possibility…`, `The necessity of self-reference and
self-consistency`, `Physical necessity`, `Retroduction`, `Delimitation`,
`This article`, and the three retroduction subsections: `The mathematical
retroduction: what the structure is`, `The physical retroduction: what
the structure represents`, `The philosophical retroduction: what the void
is` (ours carries 8 subsections). The three retroduction subsections
carry **106 of the 216 `\tier` marks**.

Front matter: his class `article`, ours `amsart`; his `\large` subtitle
(1 occurrence) is dropped by rule; his byline the same four in the same
order (J. A. González García, V. M. González García, I. M. Dressler
Pérez, L. M. García Ordoñez; `\small TTAMAYO PUNTO COM` after `\\[2pt]`);
his `\date{November 23, 2026}` loses to the family date line; `\thanks`
0/0; `\tableofcontents` 1/1; `\keywords` his 0 / ours 1 — ours keeps it.
The abstract is rewritten again (author content — his text takes it).

Apparatus census (occurrences):

| token | theirs (v201 raw) | ours (HEAD) |
|---|---|---|
| `\tier{…}` | **216** — P 16, P\* 28, N 112, L 22, R 38 | 0 |
| `\Lean{…}` | **195** occurrences | 0 |
| `\LeanCW{…}` | **9** occurrences | 0 |
| `\witness` | 0 | 258 (251 in the manuscript body; P 176, N 65, X 2 preamble comments) |
| `\wtag` | 0 | 13 (label device W01–W12) |
| `\testref` | 0 | 94 → 84 distinct ids |
| `counts:begin` markers | 0 | 9 |
| `selfcite:` markers | 0 | 1 pair |
| script section-pointers | 123 `section~N` refs, of which 121 `of \code{reproduce\_v201.py}`; **126** mentions of the script | 0 |
| `Generated by section~…` captions | 4 | 0 |
| front-matter `Tiers:` legend | 1 | 0 |
| `[C]` / `[O]` class sites | 0 / 0 | 0 / 0 |

His legend is unchanged: *`\tier{P}` proved in Lean; `\tier{P*}` written
in Lean, not yet compiled; `\tier{N}` verified numerically; `\tier{L}`
cited; `\tier{R}` a reading…*. New in v201: a tag-gloss note in the
manuscript — *"Every name inside the brackets of a tag in the text is a
theorem of this file; the theorems of CW6 are cited instead of
brackets…"* — which collides with our front matter (conflict #120) and is
W7 material.

### 2.2 Figures (5 PDFs)

All five md5 differ from both `images/` and the v197 zip (his own rounds
re-render with different producer bytes; the drawing text is what
matters). Normalised `pdftotext` comparison:

| figure | words repo → incoming | text |
|---|---|---|
| `fig_background` | 101 → 522 | **differs** — ours is the de-embedded FIG-001 version, his re-embeds the prose |
| `fig_granularity` | 50 → 50 | identical to ours and to v197 |
| `fig_mobius_throat` | 42 → 42 | identical to ours and to v197 |
| `fig_throat_tiling` | 135 → 135 | identical to ours and to v197 (char-level check, 517 chars) |
| `fig_tilings_strip` | 90 → 90 | identical to ours and to v197 |

Generator: `figuras_v201.py` (719 lines) differs from `figuras_v197.py`
by **+5 −5** lines; what those five lines touch is W5's measurement.
Pages 1/1 on both sides for all five.

### 2.3 Numerical (`reproduce_v201.py`, suite)

`reproduce_v201.py`: **3052 lines** (v197: 2781), **216** `assert`, 315
`print(`, 53 `def`, 106 `# ===` headers; his prose says **"fifty-two
sections"** (reconciled in W6; the manuscript quotes `\CountSections`
anyway). Delta vs v197: +286 −15. The suite today: 500 collected / 497
not-slow (counts.md). Producers in `run_v201_all.txt` (846 lines):
693 ± 9 GeV and σ_IR 11.953 ± 0.026 (782), 1.920 ± 0.033 and 6.6σ (785),
H0 66.01 ± 0.08 (542, 489), the 584 level (489), 11.953 (503).

### 2.4 Citations

His `\bibitem`s: **229**; distinct `\cite` keys: **229**; cited-no-bib
`[]`, bib-no-cite `[]` — self-consistent. Our `citation.csl.json`: **204**
records.

- **28 incoming keys have no record** (W3 writes them by hand, each
  verified through donsetch): the 26 of v197 plus **`Ban20`, `Pag93`**
  (new in v201): `ABL17, AHT14, AO15, ATLAS21zz, BGS84, Ban20, CCFR25,
  CMS20ww, CMS26zz, CSTY26, DHR03b, DTW23, Daw85, Des37, Dys62, FW87,
  HLM19, HSSS12, KLMR22, KW14, Len51, Lin69, MNR22, NNPDF13, Pag93,
  Pos06, SSV01, Ven68`.
- **3 of our records are not cited by him** — our gap-fills: `Apo67`
  (1 site, the quotient rule), `Gel34` (5 sites, Gelfond–Schneider),
  `Sny87` (2 sites, the stereographic-meridian derivatives). Re-anchored
  where the claim survives his rewrite (D3); `key` is a comment artifact
  (`main.tex:105`), not a citation.
- No `.bib` is shipped — records are authored by hand from his bibitems
  (`docs/citations.md`: never a parser over `thebibliography`), then
  confirmed row by row.

### 2.5 Lean (`TorreKK_LYR_v35.lean` → `TorreKK_LYR_v43.lean`)

| | v35 (ours) | v43 (incoming) |
|---|---|---|
| lines | 1533 | **1676** |
| distinct declarations* | 181 | **202** |
| axioms | 6 | **same 6 names** (`bessel_J1_zeros, dedekindEta, eta_T, exp_pi_mul_algebraic_transcendental, stereographic_meridian_deriv, weyl_equidistribution`) |
| `sorry` | 0 | 0 (no occurrence at all in v43) |
| `set_option` | `linter.style.longLine false`, `maxRecDepth 100000` | **none** — both re-added in W4 |

\* pattern `theorem|lemma|def|abbrev|instance|structure|class`, with
`noncomputable/protected/private` prefixes, distinct names.

Delta vs v35: **+23 added, −2 removed**. The ten of v40
(`area_quantum_half_iff, binEntropy_half, capacity_point_eq_G,
golden_isAlgebraic, golden_is_half_mod_five,
half_turn_preserves_fibre_plane, half_turn_reverses_diameter,
section_shift_isometry, throat_six_iff_four, tower_exponent_half_iff`)
plus thirteen new in v41–v43 (`antipode_commutes,
antisymmetric_pairing_is_J, conj_generator_translates, diamond_level_iff,
doubled_deficit_le_half, hodge_intertwiner_real_to_one,
mirror_factor_unique, page_deficit_factor,
pairing_orthogonal_iff_antisymmetric, partial_trace_mixed,
planck_step_level, screen_grades_iff, smaller_factor_iff`); his spellings
return (our snake renames `bin_entropy_half`/`golden_is_algebraic` are the
−2; no non-dated artifact references the snake forms — `docs/` hits only
in dated reports, tests and census pin no Lean name). The seven
`‖·‖ ↔ Complex.abs` statement divergences of v40 remain (his statements,
integrated as-is). **He has never compiled v43** (the v40 header's *"no
hay Lean en el entorno donde se escribió"* still applies; v43 carries no
`set_option` and no sorry). Rename referents of v35 → v43:
`lean/lakefile.toml`, `package.json` (`verify:lean`), the counts counter,
README pin lines, `docs/` (dated reports untouched).

Statement guard: his `\Lean` names ⊆ v43 (202 declarations + 6 axioms);
his `\LeanCW` names ⊆ `03-crystalline-worldsheet/lean/CW6_complete_v2.lean`
(re-run at W4 after the compile; the v197 guard passed 177/177 and
16/16, and v43 is a superset of v40, whose guard passed).

### 2.6 Conflict census (three-way, `merged3_v201.tex`)

**121 conflict blocks: 112 mark-line collisions + 9 structural/content.**

| # | class | content |
|---|---|---|
| 0 | preamble/macros | our witness-system comment block + colour definitions ↔ his `\pending` + one-arg `\tier` definitions |
| 1 | preamble/macros | our `\brk@us` + `tierids`/`\code`/`\testref`/markcol machinery ↔ his `\brk@us` + `\Lean`/`\LeanCW` definitions |
| 2 | preamble/frontmatter | our `\title[short]` + per-author address/email blocks + family date line ↔ his plain `\title` (with `\large`) + single `\author` + `\date{November 23, 2026}` |
| 6 | figures | the `fig_background` environment: our de-embedded `width=0.85` + caption ↔ his embedded `width=0.93` + caption |
| 17 | sectioning | the Gaussian/golden-numbers passage: our `\witness[…]{P}` marks ↔ his `(section~N of \code{…}) \tier{…}` |
| 116 | sectioning | `\section{What is not claimed}\label{sec:not}` ↔ his `Limitations and future work` rewrite |
| 118 | body | Code and data: our `kkgt`/`\CountSections` suite frame ↔ his `reproduce_v201.py` / "fifty-two sections" / `pdfdata/NNPDF23…` frame |
| 119 | body | the audit-list tail (items 15–17) — his rewritten claim list |
| 120 | sectioning | **new in v201**: his tag-gloss note (*"Every name inside the brackets of a tag in the text is a theorem of this file; the theorems of CW6 are cited instead of brackets…"*) ↔ our witness gloss |

The 112 mark-line collisions are our `\witness[ids]{…}`/`\wtag` lines
against his `\tier{…}`/`\Lean{…}` on the corresponding sentences — all
re-expressed in our grammar during W7.

### 2.7 The v197 → v201 delta (what the skip discarded and what it kept)

| zone | v197 | v201 |
|---|---|---|
| manuscript | 2870 lines | 2952 (+199 −117) |
| `\tier` | 195 (P16, P\*24, N102, L21, R32) | 216 (P16, P\*28, N112, L22, R38) |
| `\Lean` / `\LeanCW` | 187 / 8 | 195 / 9 |
| script pointers | 105 + 6 plural | 121 + plural, 126 mentions |
| Lean | v40, 1574 lines, 189 decls | **v43, 1676 lines, 202 decls** (+13) |
| reproduce | 2781 lines, 157 asserts | **3052 lines, 216 asserts** (+286 −15) |
| citations | 227 | **229** (+`Ban20`, `Pag93`) |
| figures | 4 text-identical, bg embedded | same; generator +5 −5 |
| conflicts | 121 (113 mark + 8) | 121 (112 mark + 9; new #120) |

Everything the MRG-002 recon established about the *method* of the zones
(de-embed, shims, donsetch, no-batch migration) carries over unchanged;
every number in this report is re-measured against v201.

## 3. Conflict classes → wave assignment

| class | blocks | wave |
|---|---|---|
| mark-line collisions (`\witness` ↔ `\tier`/`\Lean`) | 112 | W7 (after W4, W6) |
| preamble macros + frontmatter | 3 | W2 |
| figures environment | 1 | W5 |
| sectioning (sec:not, Gaussian/golden, CW6 gloss) | 3 | W2 takes his body; marks and gloss → W7 |
| body (Code and data, audit list) | 2 | W3/W6 absorb the content into our frame; the marks in them are W7 |

## 4. Plan, by waves

Nothing below is executed; each wave states what it ports, its gate and
its risk. Order: W1 → W2 → (W3 ∥ W4 ∥ W5) → W6 → W7 → W8. No push, no
release — both operator-gated.

### W1 — the upsert, as received — `feat: add the author round v201 sources as received`

- **Port:** `main.tex` ← `kk_golden_throat_v201.tex` (byte-exact,
  `bae96d2d`); delete `lean/TorreKK_LYR_v35.lean`, add
  `TorreKK_LYR_v43.lean` (`5b55413d`); replace the five
  `images/fig_*.pdf`; add `reproduce_v201.py` and `figuras_v201.py` at
  their zip paths (root); add `pdfdata/NNPDF23_lo_as_0130_qed_0000.dat`
  (a literal path the manuscript cites — census-cited, shipped at that
  path; identical bytes to the v197 copy).
- **Gate:** md5 of every committed file == its zip member; tree clean
  after. **No build/census gate** — the tree is declared red (build,
  parity, counts, census, inventory) until W7/W8; recorded, not
  suppressed.
- **Risk:** none to content (bytes as received); the red window is
  explicit and bounded by the wave order.

### W2 — the structural conversion — `refactor(paper): re-apply the amsart conversion and the shell apparatus to the v201 manuscript`

- **Port:** our preamble (witness system, colours, `\code`/`\testref`/
  `\witness`/`\wtag`, the `\Count` block, hyperref/graphicspath/
  `DeclareUnicodeCharacter`, `\golden` …) + our frontmatter blocks
  (`\title[short]`, per-author address/email, family date line with the
  selfcite markers, `\keywords`) + our abstract wrapper **taking his
  abstract text**; his body untouched (marks migrate in W7). His
  `\begin{thebibliography}{229}` **stays** — it is W3's source; the swap
  to `\printbibliography` happens only after the records exist.
- **Compat shims:** his body still calls `\tier` (216), `\Lean` (195),
  `\LeanCW` (9); our preamble defines none — W2 carries his three
  definitions as **deprecated shims** (marked `% removed in W7`), removed
  when their call sites reach 0. `\pending` is not carried (0 uses).
- **Gate:** `pnpm run build` exit 0, `grep -c '^!' build/main.log` = 0;
  undefined citations **declared** (the 28 keys) until W3;
  parity/counts/census/inventory declared red (recorded).
- **Risk:** medium — the splice line (our frontmatter ↔ his body) and any
  macro of his body not shimed; the build gate catches both.

### W3 — citations — `feat(citation): add the 28 records of the v201 provenance` + `refactor(paper): print the bibliography from the bib file again`

- **Port:** the 28 records of §2.4, hand-written from his bibitems, each
  verified through donsetch (load `references/citation-pipeline.md`
  first); row-diff the 201 existing records against his bibitem text and
  flag mismatches; **then** swap `\thebibliography` →
  `\addbibresource` + `\printbibliography`. D3 (the three gap-fill keys)
  resolved here: re-anchor every site whose claim survives, with
  `git log -S` + claim-presence evidence; a deleted claim goes to the
  bring-up list, never silently dropped.
- **Gate:** `citation.csl.json` ids == distinct `\cite` keys, exact;
  `grep -c 'Citation .* undefined' build/main.log` = 0; build exit 0.
- **Risk:** low — metadata quality, contained by the row-by-row
  verification.

### W4 — Lean — `fix(lean): port the author's v43 to our toolchain`

- **Port:** rename referents v35 → v43 (lakefile, `package.json`
  `verify:lean`, counts counter, README pins, `docs/` — dated reports
  untouched); re-add both `set_option`s; compile
  (`cd lean && lake build TorreKK_LYR_v43`); error census in layers
  (mechanical → type → proof → cascade; 3 strikes per site, then report);
  axiom probe (`#print axioms` sweep: the same 6 names, no `sorryAx`);
  statement guard re-run post-compile (his `\Lean`/`\LeanCW` names ⊆
  v43/CW6).
- **Gate:** `pnpm run verify:lean` exit 0; axiom count 6, same names;
  word-boundary `sorry` grep = 0 (comments/docstrings excluded);
  `grep -rc 'TorreKK_LYR_v35'` = 0 outside dated reports.
- **Risk:** medium — never compiled by us; trivial fixes expected to
  dominate (the round's stated expectation), fundamental proof breaks →
  author via the bring-up list.

### W5 — figures — `feat(figures): adopt the v201 generator` + `fix(figures): de-embed fig_background and pin the deterministic render`

- **Port:** `figuras_v201.py` moved into `scripts/figures/` (bytes
  intact), routing in `scripts/figures/main.py`, `figuras_v134.py`
  removed (superseded — his generator produces all five); identify the
  +5 −5 generator delta and what it touches; regenerate all five through
  `pnpm run generate:figures`. **fig_background decision:** compare his
  v201 against his v197/v138 drawing content — (i) drawing unchanged →
  restore *our* de-embedded version (his re-embedded prose is the
  regression FIG-001 removed at his own request; MRG-001 already refused
  it once); (ii) drawing evolved → take his drawing and **re-de-embed**
  (in-figure prose → caption; never copied back). The other four are
  text-identical today — regenerate and confirm the text is unchanged.
- **Gate:** `pnpm run generate:figures` twice → `git status --porcelain
  images/` empty (byte-stable); `pdftotext` of `fig_background` shares no
  sentence with the caption beyond axis labels; Float-too-large = 0 (the
  `0.93` width does not come back); `pdffonts` embedded + uni; the other
  four text-identical to the committed text; `pnpm run inventory:check`.
- **Risk:** medium — drawing evolution vs the standing de-embed request;
  the de-embed wins, the drawing question is measured, not assumed.

### W6 — numerical port — `test(tests): fold the v201 reproduce sections into the suite`

- **Port:** `reproduce_v201.py` computations → `tests/`, **conciliating
  against the existing 500 tests first** (absorb into existing tests,
  never duplicate); each new test parses its figure from `main.tex`;
  golden values from `run_v201_all.txt` (line-cited above); the NNPDF
  `.dat` as a documented fixture (the manuscript cites the path — never
  deleted); no importable section package (his 53 `def`s become test
  functions/helpers); figure writers already live in W5's
  `scripts/figures/`. The numeric triage table (his prose ↔ our old
  goldens ↔ his producer) is this wave's section of the present report.
- **Gate:** `pnpm run verify:py` green, collected count re-measured and
  recorded; no self-baked asserts outside `tests/` (`docs/style-guide.md`
  D1–D7).
- **Risk:** medium-high — the triage: rounding/bounds absorbed
  incrementally; prose ≠ producer → errata to the author (never silently
  fixed in the tex); prose ≠ our old golden with the producer agreeing
  with the prose → the golden moves (manuscript is king). Model changes
  → D4/bring-up.

### W7 — the witness migration — `refactor(witness): re-express the v201 marks in the witness grammar` (+ `docs(witness): …` for WIT-004)

- **First: the census and the map, before any prose edit** — file:line,
  per class, per form, delivered as
  `20261128_WIT-004_v201_mark_migration.md` (the next free `WIT` id:
  001–003 are taken) with the migration map; rows applied one by one —
  **no blind batch replace** (the round's explicit instruction and the
  skill's rule).
- **Mechanical rows:** `\Lean{x}` → `\witness[x]{P}` (195 sites —
  guard green); script section-pointers (123) →
  `\witness[\testref{tid}]{N}` where a W6 test actually backs the claim
  (run the test to earn the id; invented ids forbidden; no test →
  `no-id-possible:<motive>` or a rewording, one row each); `\LeanCW{x}`
  (9) → `\witness[x]{P}` with the external source as an **adjacent
  `\cite`** (never fused into the bracket); `L` (22) →
  `docs/citations.md` §8.3 (the citation stays; `P` with adjacent
  `\cite`, `N` with a test, or the plain citation); `R` (38) → prose, no
  mark; `P*` (28) → after W4 the compile decides `\witness[name]{P}` or
  the site stays `P*` (contract §6.6, tracked to zero before any
  release); `\item[W2 (W01).]` labels → the `\wtag` device; the 4
  `Generated by section~…` caption labels → **retired** (deleted; the
  census pin shrinks in the same commit); his front-matter `Tiers:`
  legend and the new CW6/tag-gloss note (#120) → an in-text gloss at the
  **first mark in the body**, evidence classes P and N only (P\* named as
  the tracked intermediate), worded from the (A,c) definition — a mark
  names a re-executable pointer, never "proven"; his "P proved in Lean"
  does not survive.
- **Our own re-anchoring:** his rewrite replaced our sentences — every
  surviving claim re-carries its `\witness[\testref{…}]{N}` (the 94/84
  pins re-derived against the new text, not copied).
- **Shim removal:** `\tier`/`\Lean`/`\LeanCW` definitions leave the
  preamble in the same commit their call sites reach 0 (grep gate).
- **Semantic pass:** placement heuristic (numeric sense before semantic
  sense), inline vs own-line, closing marks start their line, external
  sources adjacent.
- **Gate:** `grep -c '\Lean{' main.tex` = 0; `grep -c 'reproduce'
  main.tex` = 0 (all 126 mentions gone); census green under the new pin;
  `pnpm run parity`/`inventory:check`/`build`/`selfcitations:check`;
  render checks (orphan periods, font faces) plus a vision pass over the
  rendered pages; `witness-inventory.md` regenerated.
- **Risk:** the highest of the campaign — one wrong macro line
  invalidates marks (MRG-001 W1's warning); contained by census → map →
  apply → verify and by the no-batch rule.

### W8 — the close — `chore(repo): drop the folded script` + `fix(paper): re-measure the count regions` + `test: repin the census` + `docs(reports): record waves W1–W8`

- **Port:** delete `reproduce_v201.py` now that no sentence names it
  (repo-wide `grep -rE 'reproduce\\?_v201'` = 0 outside dated reports —
  the pattern covers both the docs spelling and the LaTeX-escaped
  `reproduce\_v201` of `main.tex`; docs updated in the same commit);
  re-wire the 9 `counts:begin` regions to the re-measured quantities
  (collected tests, the new testref set, 202 Lean declarations,
  sections); repin the census and add the coverage row (dated,
  consecutive); regenerate `witness-inventory.md` and `checksums.txt`;
  update `PEND-001` (the v165 wait is superseded by the v201 arrival);
  append the W1–W8 sections to this report; add the index rows for
  `WIT-004` and `CIT-003` to `docs/reports/README.md` (`MRG-003`'s row
  landed with the plan itself).
- **Gate:** full `pnpm run validate` (selfcitations:check, parity,
  counts:check, inventory:check, manifest:check, verify) green **twice**;
  `pnpm run type-check`; `pnpm run verify:py`; `pnpm run verify:lean`;
  `pnpm run build` with `grep -c 'There were undefined references'
  build/main.log` = 0 and `grep -c 'Citation .* undefined'` = 0;
  pdftotext/pdftohtml render checks.
- **Risk:** low — the close.

## 5. What is not ported

| item | reason |
|---|---|
| his `\date{November 23, 2026}` block | the family date line wins (format + selfcite markers) |
| his `\large` on the subtitle | author-block size macros are dropped by rule |
| his `\pending` definition | unused (0 call sites) |
| his `\tier` / `\Lean` / `\LeanCW` definitions | eliminated mark machinery — carried only as W2→W7 deprecated shims, then removed |
| his front-matter `Tiers:` legend and the CW6/tag-gloss note | become the W7 in-text gloss at the first mark; evidence classes only, dry semantics |
| his `\thebibliography{229}` block | replaced by `\printbibliography` in W3 — **after** every worker that reads the `\bibitem` text has finished; kept until then as W3's source |
| the eight `NNN.py` build/edit scripts of the v197 zip | never ported then, absent now; the manuscript cites no build script; our pipeline is `build.ts` |
| `run_v201_all.txt` | run output — byproducts are never committed; it is the golden source for W6 (line-cited) |
| `kk_golden_throat_v201.pdf` | his render; `build/` is the render of record |
| legacy alphabet as classes: `L` (22), `R` (38) | migrated per `docs/citations.md` §8.3 in W7 — citation stays / prose, never a class |
| `P*` (28 sites) | not ported as a class: the W4 compile resolves each site to `P` or keeps it as the tracked intermediate (contract §6.6) |
| the 4 `Generated by section~N` caption labels | retired, not reworded (precedent `cebd4f5`); the census pin shrinks in the same commit |
| his `width=0.93` `fig_background` environment | the de-embedded `0.85` stands (FIG-001, his own UX request) |
| his "fifty-two sections" Code-and-data frame | our suite frame stands; his **new facts** (the `pdfdata/` file, `NNPDF13`, environment versions) are absorbed — prose that renames or re-versions the reproduce script is not applied |

## 6. Decision log

| # | question | status | resolution / evidence |
|---|---|---|---|
| D1 | landing strategy: **A** — the round lands as-received (W1 upsert) and our layer is re-applied on top, vs **B** — content ported into the shell round (the MRG-001 shape) | **resolved — A, operator-approved 2026-11-27** (confirmed for this round by *"gated implementation parecido a lo que estuvimos a punto de empezar"*) | A follows the skill's order of operations ("commit the round exactly as received"), the round's own wording ("ese upsert into the shell ese commit en particular"), and the only prior raw-swap cycle (`-S'\documentclass[11pt]{article}'` → `7113d0b` → `752200e` → `ef0d438`, v108). MRG-001 diverged (content ports, no swap) but its delta was +403 −409 vs this round's +1236 −927. **Only W1's shape differs between A and B; W2–W8 are identical.** |
| D2 | the type of the upsert commit and the semver shape | **resolved — operator ruling, 2026-11-27** | Verbatim: *"ese upsert into the shell ese commit en particular deberia disparar un minor version en proximo release manual via pnpm run release y para ello deberia ser un feat: … el tema es que ese primer commit es feat: luego tenemos lo que corresponda pero no son feat! (major) en ningun caso."* → W1 is `feat`; **no `!` / `BREAKING CHANGE` anywhere in the campaign** (the title is unchanged, so the record's identity does not change). Probe evidence (read-only): `pnpm exec release-it --release-version --ci --github.skipChecks` → `0.2.0`, tree clean, no tags afterwards. Observation, not a decision: with `package.json` at `0.1.0` and no tags, the first release computes to `v0.2.0`, not `v0.1.0` — the release itself stays GO-gated and out of campaign scope. |
| D3 | the three gap-fill keys `Apo67` / `Gel34` / `Sny87` (1 / 5 / 2 sites) dropped by his text | **open — W3** | Re-anchor every site whose claim survives (gap-fill is not a decision: the record and the cite are ours to keep); a claim he deleted goes to the bring-up list — audited content is never dropped silently (MRG-001's precedent for deleted paragraphs). |
| D4 | his new numbers vs our old goldens (block-50 family: 693 ± 9, σ_IR 11.953 ± 0.026, 1.920 ± 0.033, 6.6σ, H0 66.01 ± 0.08, p = 0.08) | **open — W6** | Producers exist (`run_v201_all.txt:782/785/542/489/503`). Rounding/bounds → absorbed incrementally; prose ≠ producer → errata to the author (never silently fixed); prose = producer ≠ our old golden → the golden moves (manuscript is king); prose = producer but a *model* changed → bring-up. |
| D5 | the 28 `P*` sites | **open — W7** (decided by W4's compile) | Decl exists and builds → `\witness[name]{P}`; otherwise the site stays `P*`, tracked to zero before any release (contract §6.6). Any `P*` still open at release time is a gate, not a note. |

## 7. Bring-up for the principal author

Empty at plan time. Entries are appended here during the round, each with
its evidence: numeric model changes that the triage cannot classify,
`L`/`R`/`P*` sites where the literal rule yields two readings (MRG-001's
`L5` precedent: *not guessed*), claims his rewrite deleted that our
gap-fills had attributed, and fundamental Lean proof breaks (3 strikes).

## 8. Gaps (stated as gaps)

- Per-figure generator attribution is not computed — what the +5 −5
  generator delta touches is W5's measurement.
- The statement-level diff v35 ↔ v43 is not enumerated (unreliable
  across wrapping/API maintenance); the seven `Complex.abs`-family
  divergences are known; the W4 compile is the guard.
- Block-50 numbers are traced to their producers but the tolerance
  comparison is pending (W6).
- The 201 existing CSL records are not yet row-diffed against his
  bibitems (W3).
- His prose says "fifty-two sections" while the script carries 106
  `# ===` headers — reconciled in W6; the manuscript quotes
  `\CountSections` anyway.
- Prose counted is not prose proofread — the counts are not validation.
- `cite{key}` at `main.tex:105` is a comment artifact, not a citation
  (recorded so it is not "fixed" as a defect).
- Round v197 was skipped by ruling and never integrated; the v197 zip
  stays in scratch as evidence. His rounds are sequential, so the
  v138 → v201 delta (+1236 −927) contains it; v197 is not a merge target.
- An `articulo9_v140.zip` exists in `~/Downloads` and was never
  integrated; it also lies inside the v138 → v201 lineage and is not a
  separate merge target.

## 9. Coordination

A parallel agent works in `02-odd-zeta`. Repositories are disjoint — no
working-tree or push race. The family-pinned documents are byte-identical
across the five repositories: if that agent lands a pinned-document
change mid-campaign, it is ported byte-identically and the manifest
repinned (`manifest:check` gates it at W8; the contract was synced
2026-11-27 in `e1d4314` and is re-read immediately before W7 uses its
semantics). Nothing in this campaign pushes or releases.

---

## Related documents

- `docs/reports/20261127_MRG-002_v197_diff_merge_plan.md` — the superseded v197 plan; its recon remains evidence for the zones v201 did not change.
- `docs/witness-contract.md` §6 — the mark semantics W7 instantiates; the (A,c) definition (session `20261106_215004_339574`, message 82022) is its source.
- `docs/citations.md` §8.3 — why there is no `R` and no `L`.
- `docs/usage.md` §Commits and §Versioning — the type table and the semver chain D2 rules under.
- `docs/reports/20261120_PEND-001_status_and_pending.md` — updated at W8 (the v165 wait is superseded by this round's arrival).
---

# Wave W1 — applied

| Field | Value |
|---|---|
| **wave** | W1 of §4 — *the upsert, as received* |
| **date** | 2026-11-28 |
| **commit** | `6684f0e` — `feat: add the author round v201 sources as received` |
| **outcome** | every file byte-exact against the zip; the tree is declared red until W7/W8 |

- **Landed:** `main.tex` ← `kk_golden_throat_v201.tex` (`bae96d2d`);
  `lean/TorreKK_LYR_v35.lean` deleted, `TorreKK_LYR_v43.lean` added
  (`5b55413d`); five `images/fig_*.pdf` replaced; `reproduce_v201.py`,
  `figuras_v201.py`, `pdfdata/NNPDF23_lo_as_0130_qed_0000.dat` at their
  zip paths. Git reported the Lean swap as a rename (85%).
- **Gate:** md5 of the 10 committed files == the zip member, 10/10 OK;
  tree clean after. No build gate by design (red window declared).
- **Not landed (by decision, §5):** the eight `NNN.py` build/edit scripts
  of the v197 zip (absent this round), `run_v201_all.txt`, the author's
  PDF.

# Wave W2 — applied

| Field | Value |
|---|---|
| **wave** | W2 of §4 — *the structural conversion* |
| **date** | 2026-11-28 |
| **commit** | `9509264` — `refactor(paper): re-apply the amsart conversion and the shell apparatus to the v201 manuscript` |
| **outcome** | build green (exit 0, `grep -c '^!' build/main.log` = 0); undefined citations declared until W3 |

- **Splice:** our preamble (witness system, colours, `\code`/`\testref`/
  `\witness`/`\wtag`, `\Count` macros, hyperref/graphicspath) + our
  frontmatter blocks (`\title[short]`, per-author address/email, family
  date line with selfcite markers, `\keywords`) + **his abstract text** in
  our wrapper + his `Tiers:` legend (temporary, W7 rewrites it) + our
  `\tableofcontents` + **his body entire**, including his
  `\begin{thebibliography}` (W3's source).
- **Compat shims:** `\tier` (one-arg), `\Lean`, `\LeanCW` and
  `\usepackage{longtable}` (his body uses three longtables) in a marked
  block inside `\makeatletter…\makeatother` (first attempt defined outside
  the @-scope and the build failed on `\brk@us`; corrected). The block and
  its callers leave together in W7.
- **Counts regions:** the seven prose regions (`sections`, `suite-total`,
  `suite-not-slow`, `sections-map`, `lean`, `axioms`, `sorry-claim`)
  restored around the claims they measure — his Code-and-data keeps its
  content facts (the (1)–(52) list, `pdfdata/`, the environment versions),
  our package/test-suite frame returns, and the Lean sentence keeps his
  "not yet compiled" until W4. Two obstacles surfaced and were closed
  in-wave: `scripts/tasks/counts.ts` pointed at the deleted
  `TorreKK_LYR_v35.lean`, and the seven regions had no anchors in his
  body.
- **Referent sweep (planned for W4, forced here by the build):**
  `scripts/tasks/counts.ts`, `package.json` (`verify:lean`),
  `lean/lakefile.toml` (target + lib name), `README.md` (pin and command)
  moved to v43. Dated reports untouched.
- **Generated and committed with the wave:** `src/bibliography.bib`
  (regenerated from the 204-record CSL), `docs/counts.md`,
  `checksums.txt`, `build/document-v0.1.0.pdf`, `.zenodo.json`,
  `CITATION.cff`.
- **Declared red:** 28 undefined citations (W3), parity (no `\testref`
  surviving), census, inventory (his figures), 216 `\tier` + 195 `\Lean`
  + 9 `\LeanCW` sites (W7).

# Wave W3 — applied

| Field | Value |
|---|---|
| **wave** | W3 of §4 — *citations* |
| **date** | 2026-11-28 |
| **commit** | `c2515a8` — `feat(citation): add the 28 records of the v201 provenance` |
| **outcome** | `citation.csl.json` 204 → 232 records (+779 lines, 0 removals); build exit 0; **0** undefined citations; 0 errors |

- **Records:** the 28 keys authored by hand from the manuscript's
  `\bibitem` entries and verified row by row (Crossref or arXiv API). The
  pre-existing 204 records are byte-identical — the diff is a pure append.
- **Conflicts recorded, not hidden:** `DTW23` (key says 23; print issue
  2024 — 2024 kept); `MNR22` (online 2022, print 17(2) 2023 — 2023 kept);
  `Ven68` (Crossref's registered title carries "crossing-simmetric";
  "symmetric" used as in the manuscript, recorded in the record's note);
  `Lin69` (Crossref in caps — normalized); `AO15` (no DOI exists for the
  chapter; the SSRN preprint deliberately unused).
- **Pipeline limit flagged:** the `.bib` generator escapes LaTeX and
  drops superscript `⁺`/combining macron, so `ATLAS21zz` and `CMS20ww`
  cannot carry `ℓ⁺ℓ⁻…`/`νν̄`/`W⁺W⁻` verbatim; the records spell the final
  states and note the published symbols — a pipeline limit, not a
  metadata guess.
- **The three gap-fills (`Apo67`, `Gel34`, `Sny87`) stay uncited by his
  text** — D3 remains open for W7 (re-anchor where the claim survives).
- **The `\thebibliography` block** stays in `main.tex` until W7 removes
  the last prose that reads it; the swap to `\printbibliography` lands
  with the W7 commit.

# Wave W4 — applied

| Field | Value |
|---|---|
| **wave** | W4 of §4 — *Lean* |
| **date** | 2026-11-28 |
| **commit** | `032a023` — `fix(lean): port the author's v43 to our toolchain` |
| **outcome** | `lake build TorreKK_LYR_v43` exit 0 (replay clean); errors 53 → **0**; warnings 66 → 2 (the toolchain's module-system notices); **185 theorems + 17 defs + 6 axioms**; 0 real `sorry`; 0 `native_decide` |

- **Layers:** 34 API/elaboration errors (the `Complex.abs` family does
  not exist in the pinned mathlib rev — the seven statements return to
  v35's `‖·‖`/`Complex.norm_*` form, same mathematical statement;
  `Irrational.*`/`lt_div_iff₀`/`Polynomial.coeff`/`IsAlgebraic.of_pow`
  renames; `maxRecDepth` blowup) and 19 proof-level errors (7 unsolved
  goals, 7 dead `ring`s, 3 `linarith`, 2 `rcases` — every repair a
  mechanical revert to the v35-compiling form). No site needed more than
  one attempt; no 3-strike sites; no statement weakened.
- **`set_option`s restored:** `linter.style.longLine false` (line 34) and
  `maxRecDepth 100000 in` (line 531, before `pisano_orders`) — v35's
  placement.
- **Axioms unchanged:** the same six names; `#print axioms` on
  representative theorems returns only `[propext, Classical.choice,
  Quot.sound]`.
- **`sorry`:** one word occurrence, the header comment ("Sin sorry").
- **Referents:** moved to v43 in W2 (counts.ts, package.json, lakefile,
  README) — the build's counter now measures v43 (185 theorems).

# Wave W5 — applied

| Field | Value |
|---|---|
| **wave** | W5 of §4 — *figures* |
| **date** | 2026-11-28 |
| **commits** | `48dd863` — `feat(figures): adopt the v201 generator`; `f2910e7` — `fix(figures): de-embed fig_background and pin the deterministic render`; `49ca7f4` — `refactor(figures): drop the root copy` |
| **outcome** | five figures regenerated byte-stably; the four non-background digests **equal the existing pins exactly**; `fig_background` = `d1e51a61…` (pin moved with it); prose absent from the drawing; caption byte-identical to the author's |

- **The v197 → v201 generator delta is the docstring only** (three hunks:
  file name, manuscript name, usage lines) — no drawing code changed.
  The real delta is v134/v138 → v201: section 44 re-embeds the prose
  FIG-001 removed.
- **De-embed:** 12 drawing blocks removed (suptitle, four band row
  headings, the eight prose sub-lines under the panel letters, the five
  sub-panel labels, two notes, the footnote and the colour legend) and
  the author's auto-fit pass replaced by FIG-001 §4's fixed sizes
  (letters 26 pt, P/C/F 24/20, axis labels 20, ticks 15). The panel
  letters, P/C/F, counts, σ rows, `x=a+bφ`, `(1;1;1)` and the level axis
  remain. The caption keeps every sentence (it was already byte-identical
  to his v201 caption — no new content to fold in).
- **Note for W7:** the caption still carries the author's *"generated and
  checked by section~44 of \code{reproduce\_v201.py}"* label — one of the
  four `Generated by` labels the family retires.
- **Suite state after the wave:** 493 passed, 4 failed — exactly the
  declared red-window tests (`test_testref_set_is_pinned`,
  `test_the_manuscript_cites_no_numbered_section`,
  `test_the_manuscript_does_not_name_the_old_entry_point`,
  `test_no_citation_key_sits_inside_a_tag`) — all W7's targets.

# Wave W6 — applied

| Field | Value |
|---|---|
| **wave** | W6 of §4 — *numerical port* |
| **date** | 2026-11-28 |
| **commits** | `6ff8876` — `test(sections): port the v201 script sections into the suite`; `cb80718` — `fix(tests): retire the rational-step test of the superseded normalisation` |
| **outcome** | 84 new tests in two modules (`tests/test_v201_sections_a.py` 35, `tests/test_v201_sections_b.py` 49, 2815 lines); suite 573 passed, 4 declared red-window failures, 3 slow passed |

- **Method:** every figure recomputed from first principles (Hurwitz ζ by
  Euler–Maclaurin, Eisenstein q-series and lattice sums, exact two-brane
  root conditions, golden-chain eigenproblems, partition recursion,
  lattice counts, the pentagon code, the p-adic splitting law, the screen
  bilinears); where the manuscript states the figure it is parsed out of
  `main.tex` and both sides must agree; tolerances are the printed
  precision (5e-4 / 5e-5) unless the claim fixes them (1e-12 identities,
  3e-15 laws). Existing coverage is recorded per section, never
  duplicated; sections whose script claims were already asserted keep
  the older node ids.
- **Section → test map** (for W7): the map is carried by the modules
  themselves — `class TestSectionN…` in the two new files for the
  sections that needed new coverage, and the pre-existing classes
  (`test_sections_01_08.py`, `09_16`, `17_28`, `29_38`, `39_43`, `44`,
  `45_46`, `47`) for the rest. Every section 1–52 resolves to at least
  one running node id.
- **Numeric triage, recorded (nothing silently changed):**
  1. `§2 g2(i)`: the script prints `189.0725` (its N=300 lattice sum);
     the invariant is Γ(1/4)⁸/(16π²) = `189.0727`, confirmed by the
     q-series `(4π⁴/3)E4(i)`. The manuscript prints no value — a script
     truncation artefact, not a tex defect; whoever quotes it must not
     copy `189.0725`.
  2. `§42`: the manuscript's comparison uses the measured normalisation
     (11.953 ± 0.026 → 1.5σ at 21/13); the old parametrised test asserted
     the superseded 11.97 ± 0.05 (0.8σ). The stale test retired in
     `cb80718`; the claim now lives at the measured normalisation in
     `TestSection42RationalStepAgainstTheMeasuredMode`.
  3. `§3`: its shipped vector zeros are at the Planck depth, not at the
     coupling top the manuscript quotes; the test does the two-brane
     solve at the top and reproduces 2.4469/5.5637/8.6980/11.8362 and
     the ratio 2.274 to 5e-5.
  4. `§15`: the script's column labelled "cota πz" is a Cardy
     comparison, not a bound (at σ=3, πz = 13.31 < S = 13.329); the test
     asserts `N/(πz) = φ^s/π` under its true name.
  5. Pre-existing, noted: the suite's mpmath Casimir sums give
     A(K=20) = 0.22327442 and depth 1.0694864 where the shipped output
     prints 0.22327434 and 1.0695741 (7th–5th digit). Both agree at the
     manuscript's printed precision; left for a later look before any
     witness pins either.
- **Not ported, with reasons:** order-one orientation figures without a
  manuscript value or stated tolerance (§1 LYR widths, gluon band); §4's
  eigenvector edge weights (diagnostic); §8's written side file (tests
  must not write); the figure drawing itself (owned by `scripts/figures`
  and pinned by `TestFigureSections`); §50's absolute VBF cross sections
  (the claim is the ratios, which are tested); §48's unramified-extension
  statement (not computed anywhere verifiable); §50's residual-width
  zero (scan-edge artefact).

# Wave W7 — applied

| Field | Value |
|---|---|
| **wave** | W7 of §4 — *the witness migration* |
| **date** | 2026-11-28 |
| **commit** | `75d8c02` — `refactor(witness): re-express the v201 marks in the witness grammar` |
| **report** | `20261128_WIT-004_v201_mark_migration.md` (857 lines: per-site census, target forms, section → test map, unresolved sites, applied state) |
| **outcome** | every author mark in the family grammar; the four red-window tests green; `pnpm run validate` green |

- **Census first, then one audited pass:** 544 edited spans over 98 hunks,
  dry-run diffed and count-checked per class before applying (no blind
  `sed`).
- **Per class, before → after:** `\tier{P}` 16 → 0 (13 `\witness{P}` with
  their adjacent cites, one merged into its Lean list, one table row, one
  legend); `\tier{P*}` 28 → 3 kept (22 merged with their Lean lists since
  W4 compiled, 1 named from its proposition, 2 apparatus sentences);
  `\tier{N}` 112 → 0 (109 `\witness[\testref{…}]{N}` with earned ids, 3
  removed as no-id-possible and reworded); `\tier{L}` 22 → 0 (marks
  deleted, citations stay, `docs/citations.md` §8.3); `\tier{R}` 38 → 0
  (prose); `\Lean{}` 195 → `\witness[names]{P}`; `\LeanCW{}` 9 →
  `\witness[names]{P}` with the external source as an adjacent `\cite{CW6}`
  (added at the one site that lacked it); script pointers 113 sites →
  `\testref` (one earned id per pointer) or folded into the mark;
  `Generated by` caption clauses 4 → 0 (retired, rest of caption
  untouched); item labels 12 → `\wtag`; the front-matter `Tiers:` legend
  and the CW6/tag-gloss note → the family gloss at the **first mark in the
  body** (*Evidence tags…*: a mark is a pointer, never a verdict; P and N
  as evidence classes; P* an intermediate no released text carries; "a mark
  is never an alias for proved"); `\thebibliography` → `\printbibliography`;
  the deprecated shim block deleted with its last call site.
- **Marks after:** 324 `\witness` (P[ids] 197, P bare 13, N[ids] 99, N bare
  3), `\testref` 121 occurrences, **census pin 107 distinct ids** (repinned
  in the same commit).
- **Unresolved, reported not invented:** 3 `P*` sites kept (2104, 2470,
  2505 — declarations not identifiable from the sentence; a released text
  carries none) and 3 `N` sites with no test (reworded; WIT-004 lists
  them).
- **Gates:** `type-check` ✔; `build` exit 0, `^!` 0, undefined
  citations/references 0 (84 pages, biber over the 232 records);
  `pytest -m 'not slow'` **577 passed, 0 failed**; `inventory:check` ✔
  (witness inventory regenerated); `parity` ✔; `selfcitations:check` ✔;
  `counts:check` ✔; `manifest:check` ✔.
- **Byproduct:** the build re-measured the counts it owns (suite
  580 collected / 577 not-slow, 185 theorems, 6 axioms, 0 `sorry`) —
  `docs/counts.md`, `tests/README.md`, `README.md` and the count regions
  carry the measured values; the `counts:` markers are byte-identical.

# Wave W8 — applied (the close)

| Field | Value |
|---|---|
| **wave** | W8 of §4 — *counts, census and the close* |
| **date** | 2026-11-28 |
| **outcome** | `pnpm run validate` **exit 0 twice** on the integrated tree; `PEND-001` §0 records the round and its surviving pendings |

- **Counts and census:** re-measured by the build (suite 580/577, theorems
  185, axioms 6, sorry 0, sections region follows the suite); the census
  pin and `witness-inventory.md` moved in W7's commit; `checksums.txt`
  regenerated over the five regenerated figures.
- **`PEND-001`:** §0 added — the v165 wait closed; the v201 round
  integrated; the surviving pendings (release `0.2.0` GO-gated; three `P*`
  release condition; the bring-up list; the pre-existing Casimir
  seventh-digit note).
- **No push, no release:** both operator-gated; the campaign's commits are
  local.
- **The round is closed** with every gate of the plan green twice; the
  three `P*` sites and the bring-up rows are the only items that survive
  into `PEND-001`.
