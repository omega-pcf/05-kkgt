# WIT-005 — the exactness claim replaces "is a reading" in the mark semantics

- **decision**: the operator's (direction A, 2026-12-05): the correspondence between a marked
  statement and its proof counterpart is **claimed exact by the paper**, not named "a reading";
  the word *reading* survives only where it belongs — the **inspection** that joins the two
  texts, the one link no execution checks.
- **scope**: the shared contract §6.2 and the mark explanations of 05-kk-golden-throat and
  02-odd-zeta. 06-law-instrument's three occurrences are its own philosophy prose (no mark
  apparatus) and are out of scope; 01, 03, 04 and 05-granularity carry no such phrase.

## Why the phrase was there, and why it read weak

`witness-contract.md` called the statement↔declaration link "a reading of both — not a
machine-checked fact" to stay honest: the kernel certifies the *derivation*, while the identity
of the two encodings is inspected by a human. But "a reading" connotes one interpretation among
several, which undersells what the manuscript actually asserts — that the formal sentence *is*
the printed statement, formalised. The apparatus already contained the stronger family phrasing
(03-crystalline-worldsheet: "correspondence with what is proved"). The three-layer formula now
states each layer with its own owner:

| layer | owner | status |
|---|---|---|
| **claim of exactness** — the formal statement is this statement formalised | the paper (manuscript) | asserted, printed beside the mark |
| **certificate** — the finite derivation of φ under the pinned toolchain | the kernel | machine-checked |
| **inspection** — that φ and S state the same proposition | the paper, by hand | *not* machine-checked (this is where "reading" remains) |

## The six passages

**`docs/witness-contract.md` §6.2** (shared, pinned in all seven repositories):

1. *"…the identification S_f ↦ S is a reading of both texts. `P` therefore denotes a certificate
   of φ together with a declared reading; the second conjunct is not machine-checked."*
   → *"The paper claims that relation exact — the formal statement is the statement of the paper
   formalised, not an analogue of it — … `P` therefore denotes a certificate of φ carried under
   that claim; the certificate is the kernel's, the claim is the paper's, and the inspection that
   joins them — a reading of both texts — is not machine-checked."*
2. *"The correspondence between them is then a reading of both — not a machine-checked fact —
   and … the reading is short enough to be checked by hand…"*
   → *"…then claimed exact by the paper — this statement, formalised — while what remains
   un-machined is the inspection of that identity, short enough for a statement of finite
   content to be checked by hand…"*
3. *"`P` … The correspondence S_f ↦ S … is an interpretation declared by the paper, and is not
   asserted by the mark."* → *"…is claimed exact by the paper; the mark asserts the certificate,
   and the claim belongs to the sentence printed beside it."*
4. *"Naming a class* proved *would move the certificate across the reading that the paper
   declares…"* → *"…across the inspection that the paper declares…"* (the prohibition keeps its
   force; the noun follows the new formula).

**Manuscripts**:

5. `05 main.tex` (Evidence tags paragraph): *"…the correspondence between the two is a reading
   of both."* → *"…the paper claims the two stating the same proposition, the mark carries the
   certificate of that claim, and the inspection that joins them is not machine-checked."*
6. `02-odd-zeta src/chapters/01-introduction.tex` (Protocol): *"each mark names a reading of
   that evidence…"* → *"each mark names that evidence and the place where it was checked, never
   a statement of its own, and the paper claims the marked statement and its evidence stating
   the same proposition — the mark carries the certificate, not the inspection…"*

## What was deliberately left alone

- **Contract §history of `L`/`R`** (`R marked the direction of the reading`): a historical
  record of the eliminated class, not normative text.
- **Operational senses** of *reading* in the contract (the reading pass over a site table, the
  reading of a citation, ~7 sites) and the **homonyms in the manuscripts** — ~320 occurrences
  family-wide: *close reading* (06), the *two readings of the n-gon* (02, a named concept of
  that paper), p-adic readings, Bhaskar's *Critical Realism: Essential Readings*. A global
  replacement would have destroyed them.
- **The body disclaimers** *"that X is a reading"* (05 ×9, 02 ×4): these flag *interpretive
  steps* (e.g. "that the triangle is the screen is a reading"), not statement↔proof
  correspondence. They are a different claim and keep their wording under this decision; if the
  operator wants them revisited, that is a separate ruling.
- **02 notation index** *"gives each reading with the place where it is used"*: "reading" of an
  overloaded symbol — homonym, not semantics.

## Gates and propagation

| step | state |
|---|---|
| `05`: build + validate | build exit 0, 0 LaTeX errors; validate exit 0 — **591 passed / 3 deselected**, manifest ✓ 41 shared files; commit `59673fe`, pushed |
| `02`: build + verify:py | build exit 0, 0 LaTeX errors; `verify:py` exit 0 — **233 passed / 13 deselected**; manifest ✓; commit `39ebd9c`, pushed |
| contract propagation | byte-identical copy + repin committed in 01 (`1d7d4c9`), 03 (`ffbf092`), 04 (`0dcb1ab`), 06 (`417ee81`); `manifest:check` green in all four, trees clean, commits local (siblings stay unpushed by standing) |
| 05-granularity | **excluded**: the repository carries no `scripts/shared-files.json` (outside the manifest/shared-file convention) and tracks no contract; the copy introduced during propagation was removed, its pre-existing dirty files left untouched. Its 152 marks without a tracked contract is an open arrangement question for the operator. |
| 07-rep-wh (found 2026-12-07 in the family sweep) | **was missed by the original propagation** — it was not in the repository list used for WIT-005. Its contract still carried all four weak passages (4 hits). Fixed in `07-rep-wh` commit `6aa535a`: contract replaced with the family text + repin; `manifest:check` green (40 shared files); the concurrent wave's dirty files (`package.json`, `pyproject.toml`, `uv.lock`, `CITATION.cff`) untouched. |
