# HANDOFF-05 — state of 05 after v0.4.0 and what it still lacks (05-kk-golden-throat)

| Field | Value |
|---|---|
| **id** | `HANDOFF-05` |
| **title** | Status of `05-kk-golden-throat` at v0.4.0: the state measured today, what closed since `PEND-002`, and the rows still open — the `[P]`/`[N]` declaration and the tag-as-verb pass landed while this page was being written |
| **status** | `live` — §0–§3 are state measured at `5b89769`; §4 waits on the principal author or the operator |
| **date** | 2026-12-01 |
| **version** | 1.0 |
| **repository** | `05-kk-golden-throat` at `5b89769` (`chore(build): resync the PDF and its derived files`), version `0.4.0`, tag `v0.4.0` at `9a6a75a` (2026-11-28), `origin/main..HEAD = 0` |
| **companion** | `PEND-002` (the audit trail) and `HANDOFF-001` (the open decisions). This page is the status, in the same shape as `02-odd-zeta/docs/reports/20261201_HANDOFF-003_status_and_pendings.md` |

**Scope.** `05-kk-golden-throat` one release after the v201 merge: the state of
the manuscript, the suite, the Lean module and the metadata at `5b89769`; the
closures since `PEND-002`; and the rows the repository still lacks. Nothing
here edits the manuscript. Line numbers are the tree at the commit of the
header.

---

## 0. State

1. **Release.** `0.4.0`, tagged `v0.4.0` at `9a6a75a` (2026-11-28), changelog
   dated 2026-11-29; seven commits after the tag (`ffb7fed` DOI footnote,
   `2fb9012` mark spacing, `37c624b` HANDOFF-001, `8ec421e` MSC check,
   `d64ecdb` the evidence classes, `01ad319` the verb uses, `5b89769` the PDF
   resync). The series DOI in the metadata chain is the all-versions
   `10.5281/zenodo.24635463` (`CITATION.cff:4204`, `.zenodo.json:42`,
   `README.md:4`); whether 0.4.0 has its own Zenodo record is not verifiable
   from the repository and is the operator's.
2. **Gates.** `pnpm run validate` exit 0, re-run live for this page
   (2026-12-01, at `5b89769`): selfcitations, parity, counts, inventory,
   manifest, pytest, `lake`, `tsc --noEmit`.
3. **Suite.** 587 collected, 584 not-slow, 3 slow; 0 failures. 47 section
   classes (`TestSection1…47`); `testref.occurrences` 129, `testref.distinct`
   111.
4. **Manuscript.** 83 pages (`build/document-v0.4.0.pdf`); 331 `\witness`
   uses in the generated inventory: 220 `P` (6 own-line, 200 inline, 14 bare)
   and 109 `N` (1 own-line, 105 inline with ids, 3 bare); 106 marks carry a
   `\testref`; `N` ids 107 over 94 distinct. `\tier` prints nothing (7
   occurrences are the macro internals), `\Lean{}` = 0, `\LeanStar` = 0,
   `\LeanCW` / `\LeanTally` = 0, `pending(D7)` = 0.
5. **Lean.** `lean/TorreKK_LYR_v43.lean` compiles on the pinned toolchain:
   185 theorems, 6 axioms (unchanged set), 0 `sorry`.
6. **Citations.** `citation.csl.json` = 232 records, audited in full
   (`CIT-003`: 218 verified, 8 corrected, 2 unverifiable). The cross-citation
   of 02 already carries 02's concept DOI (`10.5281/zenodo.19492791`), as the
   family rule requires.
7. **Tree.** Clean at `5b89769`; the earlier uncommitted `main.tex` of the
   last wave was committed as `d64ecdb` + `01ad319` + `5b89769` (§1.9–§1.10).

---

## 1. What closed since PEND-002

1. **The marks the audit could not see.** `56bb88d` (in 0.4.0) marked the
   four claims whose tests the audit could not see from the cited bracket; the
   five closed-form gaps of `AUD-002` were filled in `b57d45b`, which also
   drafted the working-practice note.
2. **The three partial marks left for the author.** `AUD-003` closed ten of
   the fourteen partial marks by extending the test to the sentence's own
   figure at the printed precision; of the three that remained, the imp:A1
   spectrum clause is `HANDOFF-001` D3 and the factor-27/9 comparison is
   D4 — both still open.
3. **The star.** Zero `\LeanStar` in the body; the three former `P*` sites are
   named against the compiled module (`level_zero_is_clifford`,
   `mass_is_bottom_information`, `area_law_4d_meets_weld_iff`).
4. **The spacing defect.** `test_mark_spacing.py` guards the two layers (the
   source pattern and the rendered text): the twelve glued marks are set off.
5. **The notation row.** The evidence-mark legend is boxed and states the
   semantics; the class names no longer break in the cell.
6. **The code enumeration.** The 52-item module enumeration is three
   sentences plus a pointer to `tests/README.md` (7 035 characters removed).
7. **`unfold_by_conductor.txt` and the script pointers.** Zero `.py`/script
   pointers and zero `pending(D7)` in `main.tex`; the prose that named a
   script now names the test.
8. **The MSC check.** `8ec421e` closed the verification: 81T30, 83E15, 83F05
   and 68V20 hold; 11A55 classifies the constant rather than a technique and
   is the open point, with 11B39 the closer home; 83E15 moves to the front of
   the primaries. Nothing enters `main.tex` before the author rules — the
   classification row is still §4.5.
9. **The `[P]`/`[N]` declaration.** `d64ecdb` (*state the evidence classes
   precisely*) committed the rewrite: `P` names *a derivation certificate for
   the formal statement printed beside it: the Lean declaration named in the
   mark, elaborated and verified by the kernel of its module against the
   hypotheses that declaration states*, and `N` names *a statement verified
   numerically, the mark carrying the test that recomputes it, with the
   tolerance stated where the number is*. The colour comments at
   `main.tex:37–41` follow. This was in the working tree when the page was
   opened; it closed before the page was cut.
10. **The tag-as-verb pass.** `01ad319` (*remove the verb uses of the marks*)
    removed the participial use: *"those marked `\witness{P}`"* became *"one
    that carries `\witness{P}`"*. 02 executed the same pass in `4c26698`; the
    two repositories now follow the contract's §6.2 wording. `5b89769`
    re-rendered the PDF and its derived files.

---

## 2. What 05 still lacks

### 2.1 The L/R gloss — retired, not replaced by a gloss

There is no `\tier{L}`/`\tier{R}` gloss any more and no `L`/`R` in the body:
the reading is stated in prose (*"…is a reading"*, 10 sentences) and `R` left
the alphabet with the v201 migration. What is missing is a decision, not a
site: WD-20 still carries *open-for-author* the patterns the retirement
touches (the `P*` status sentences, the prose source for `C`/`T`, the
open-ness marker, *a reading* where `R` is retired). One wording pass closes
them; the prose is the author's.

### 2.2 `\Lean{}` — closed by measurement

0 occurrences in `main.tex`. The form the contract retired in `2a6141c` is
absent; the row needs no ruling, only this measurement, which §0.4 records.

### 2.3 WD-23 — the naming standard

`docs/witness-decisions.md` WD-23 is still an *Open work item* measured over
`src/chapters/*.tex`. 05 has no `src/chapters/` — the whole manuscript is
`main.tex` — so the row's measurement must be re-taken over `main.tex` before
it can close, and the ruling (admit the formula-style ids, or rename them) is
the same one 02 waits on (`HANDOFF-003` §2.7).

---

## 3. What the family shares with 02

1. **The derivation wording.** 05 committed the certificate sentence in
   `d64ecdb`; 02's `0c9dc9e` carries a longer form of the same register and is
   being revised. The family should print one text (`HANDOFF-003` §2.2).
2. **The alphabet.** Both repositories print exactly `\witness{P}` and
   `\witness{N}`, no stars, no decorations; the retired `\tier` survives only
   as macro internals in both preambles.
3. **The naming standard.** WD-23 is one question with two measurement bases
   (`HANDOFF-003` §2.7, §3.3).

---

## 4. Still waiting on the author or the operator

### 4.1 D1 — the Coleman–Weinberg extremum "1.07 levels down"

Unmarked, and still no test computes the extremum's position. The author
supplies the computation (a test is written, the mark returns) or retires the
number and keeps the qualitative claim.

### 4.2 D2 — the retired normalisation `σ_IR = 11.97 ± 0.05`

The body prints `11.97 ± 0.05` at l. 1460 and in the inputs table (l. 2647)
while four other places print `11.953 ± 0.026`. The suite no longer backs
11.97 — its test was retired with the move to the second mode. Retire the
sentence and the row, or restore their test.

### 4.3 D3 — *"the scale at which each level sits"*

The mark points at `test_phi_to_the_s_is_a_unit`, which asserts the unit and
the conjugate length — related, not the clause. The clause needs the spectrum
of `imp:A1`: a test on it (the mark stays) or a wording with no numeric
content (the mark goes).

### 4.4 D4 — the factors 27 (20–37) and 9

The cited test asserts the thresholds 26/104/2610 for three couplings, not
these factors; they follow from a black-hole mass comparison the suite does
not perform. Compute it and extend the test, or retire/restate the factors.

### 4.5 The classification

81T30, 83E15, 83F05, 68V20 hold; 11A55 is the open secondary (11B39 the
alternative). The author picks the secondary set; then the line enters
`main.tex` and the next release.

### 4.6 D6 — the word *tag*

The heading *Evidence tags* is judged sound; the only open point is whether to
declare the synonymy *tag*/*mark* in the contract (the contract's §6 uses both
in some forty places) or to unify the word. The author authorizes; the family
files change ×5 with a repin.

### 4.7 The SPEC-005 witness revision (row D of PEND-002)

Drafted, not applied: the pointer, the Lean derivation as a finite
certificate, the declared reading, no class aliasing *proved*, the
working-practice note. It is a family-pinned contract, so it lands with one
port and five manifest refreshes once approved. `d64ecdb` is the first piece
of it in the manuscript.

### 4.8 The operator's

Release 0.4.0 is out; the next tag waits on §4.1–§4.6. Nothing is pushed
without the operator's word.

---

## 5. Sources

- `PEND-002` — the trail: the four reconciliations and the rows C1–C4, K, L–P.
- `HANDOFF-001` — the decision page: D1–D6 with the text and the options.
- `AUD-002`, `AUD-003`, `WIT-004`, `CIT-003`, `MRG-003` — the v201 round's
  audits and their residue.
- `docs/counts.md`, `docs/witness-inventory.md`, `docs/witness-decisions.md`
  (WD-20, WD-23) — measured state at `5b89769`.
- `docs/reports/README.md` — the index this page is entered in.
- `02-odd-zeta/docs/reports/20261201_HANDOFF-003_status_and_pendings.md` — the
  sibling status page; §2.2, §2.7 and §3 of that page are the shared rows.

## Related documents

- `docs/witness-contract.md` §5, §6.2, §6.5, §6.9 — the rules §2 and §4
  refer to.
- `docs/witness-decisions.md` — where WD-20 and WD-23 close.
- `docs/specs/20261128_SPEC-005_witness_semantics_revision_draft.md` — the
  revision of §4.7.
- `docs/reports/20261128_HANDOFF-001_pending_decisions.md` — the options and
  close conditions behind §4.