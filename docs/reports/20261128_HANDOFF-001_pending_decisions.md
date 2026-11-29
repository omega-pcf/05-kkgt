# HANDOFF-001 — the decisions that are the principal author's

| Field | Value |
|---|---|
| **id** | `HANDOFF-001` |
| **title** | One page of open decisions: the manuscript's claims, the classification, the word *tag*, and the reserved items of the witness revision |
| **status** | open — every row waits on the principal author (Jorge Armando González García) or on the operator |
| **date** | 2026-11-28 |
| **repository** | `05-kk-golden-throat` at `ffb7fed` (v0.4.0) |
| **companion** | `PEND-002` carries the audit trail; this page carries only what a decision would change |

Each row states one decision, quotes the text it would change, and lists the
options. Nothing here is applied.

---

## 1. Claims of the manuscript (D1–D4)

### D1 — the Coleman–Weinberg extremum "lies 1.07 levels down"

**The text** (`main.tex`, §*the vacuum energy*): *"…the extremum lies $1.07$
levels down…"* — an unmarked number since the audit read the cited test and
found it asserts the Casimir sums, not the extremum's position.

**Options.** (a) The author supplies the computation, a test is written, and the
mark returns. (b) The number is retired and the sentence keeps the qualitative
claim. No third option: a mark over a number no test computes is the defect the
audit removed.

### D2 — the retired normalisation `σ_IR = 11.97 ± 0.05`

**The text.** §*the level of the observer* and the inputs table still print
`σ_IR = 11.97 ± 0.05`, the two-candidate normalisation; four other places
(`main.tex:241, 414, 912, 2629`) print `11.953 ± 0.026`, the measured second
mode. The suite no longer backs `11.97`: its test was retired when the paper
moved to the second mode.

**Options.** (a) Retire the sentence and the table row — the paper states one
normalisation. (b) Keep both readings and restore their test, with the sentence
saying which is which.

### D3 — "the scale at which each level sits" reads as golden

**The text** (§*the operator on a ring*, beside `test_phi_to_the_s_is_a_unit`):
the test asserts `φ^s` is a unit and its conjugate length is `φ^-s` — related,
not the clause. The clause needs the spectrum of Imported statement `imp:A1`.

**Options.** (a) A test on the `imp:A1` spectrum, and the mark stays.
(b) The clause is reworded as a reading with no numeric content, and the mark
is withdrawn.

### D4 — the factors 27 (20–37) and 9

**The text** (§*what the note finishes*): "factor 27 (20–37)… factor 9" — the
cited test asserts the thresholds 26/104/2610 for three couplings, not these
factors. They follow from a black-hole mass comparison the suite does not
perform.

**Options.** (a) The comparison is computed and the test extended.
(b) The factors are retired or restated as ratios the test does assert.

---

## 2. Classification (D5) — proposed, being verified, needs the author's word

The four siblings carry `\subjclass[2020]{…}`; 05 carries none. The proposed
set, agreed in outline by the operator:

> `Primary 81T30, 83E15, 83F05; Secondary 11A55, 68V20`

The five codes were checked against the AMS MSC2020 list (official titles
quoted verbatim, verdict per code): four hold, the fifth (`11A55`) is the open
point, and the check moves `83E15` to the front of the primaries. The table and
the three ways to settle the secondary are in §7. **Nothing is written into
`main.tex` until the principal author rules.**

**Status of the check.** done — §7.

---

## 3. The word *tag* in the manuscript (D6) — read, judged sound, needs the author's authorization

**The fragment** (`main.tex:532–540`, the gloss at the first mark of the body):

```tex
\noindent\emph{Evidence tags.} A mark set beside a claim is a pointer to where the claim is
checked, never a verdict: it names a re-executable artefact and says nothing about the truth of
the sentence that carries it. \witness{P} names a machine-checked artefact of this note's Lean
module for the formal statement printed beside it, the correspondence between the two being a
reading of both. \witness{N} names an executable check of the numerical suite, with the
tolerance stated where the number is. A mark is never an alias for \emph{proved}, and the alphabet is \witness{P} and
\witness{N}.
```

**The reading.** The operator read this fragment carefully and judges it sound
as it stands: it already says pointer, never a verdict, artefact and not truth,
the reading of both. The only open point is the heading's noun: *Evidence tags*
— the contract's §6 uses *tag* and *mark* as synonyms in some forty places,
and SPEC-005 §4 left the question to the author.

**Options.** (a) Keep *Evidence tags* and declare the synonymy with *mark* in
the contract (the smallest change; nothing in the release changes).
(b) Change the heading to *Evidence marks* and normalise the contract's §6 —
one word, forty occurrences, a mechanical replacement with a manifest repin.
(c) Leave both as they are and record no synonymy (the current state).

**Note.** The operator's judgement (sound as it stands) is registered here as
the operator's, not as the author's authorization; the row stays open until the
author rules.

---

## 4. SPEC-005 §4 — the reserved items, with the applied wording as diffs (D7–D11)

The revision was applied in `3b5ab7f` (family-pinned documents, byte-identical
in the five repositories, manifests repinned). What follows is the wording that
now stands, as diffs, for the author to accept or amend. The full diff is
`git show 3b5ab7f -- docs/witness-contract.md`.

### D7 — what a mark denotes (applied; §6.2)

```diff
+**The pair, and what a mark denotes.** A *witness* for a sentence S is a pair
+(A, c): an artefact A — a file, a declaration, a script, a test — and a check
+procedure c for A … The pair carries an id ι. A mark written beside S
+denotes ι and records that the pair exists and that c(A) returned *pass*
+under E. It records nothing else: the proposition the mark carries is about A,
+and the truth of S is not among its terms.
+
+For the formal class, A is a formalization S_f = (φ, π) … What returns *pass*
+is π : φ, i.e. φ is derivable in the rules of T: a finite derivation
+certificate of a formal sentence … `P` therefore denotes a certificate of φ
+together with a declared reading; the second conjunct is not machine-checked.
```

### D8 — how the pair comes to be (applied; §6.2)

```diff
+**How the pair comes to be.** A statement of the manuscript is first written
+in prose, as the hypothesis the argument is to test; its formal statement is
+a second encoding of the same sentence … a derivation that fails can be
+localised — to an ambiguous prose clause, to a wrong formalisation, to a wrong
+correspondence, or to the derivation itself.
```

### D9 — the external declaration (applied; §6.5, the operator's ruling of 2026-11-28)

```diff
-and an external name (a theorem of a sibling
-repository) is never printed at all: the claim keeps its citation,
-`in~\cite{key}`.
+and an external name (a declaration of a sibling
+repository) is printed in the same tag and set beside the citation of the work
+that carries it — `\witness[name]{P}~in~\cite{key}`, printing `P[name] in [12]`,
+or the citation preceding the mark in the same clause when the sentence
+quotes the theorem it names — the citation identifies the module, not an
+unwritten convention.
```

### D10 — the ledger segment name (§6.13; **not** applied)

The heading `Proved claims registry` is an applied naming choice. Candidates:
`Claims with a formal artefact` (the draft's proposal), `Formal claims
registry`, `Claims with an id`, or keep it. A ledger of claims named by the
certificate is the one place where a class word still carries a verdict.

### D11 — the remaining reserved items (§4, unchanged)

1. **Admission of a future class** — a symbol for a third kind of artefact (a
   different prover's certificate, a replayed computation log). §1.5 fixes only
   the necessary condition: a class denotes a property of the pair.
2. **`\witness{P}` with no id** — admitted by §6.5 rule 5; under §1.6 the id is
   the whole of the mark's traceability, and the draft does not reopen it.
3. **The manuscript sentence at `main.tex:650–651`** — *"A formal proof in Lean
   can establish the mathematical part of such a mechanism"*; §3.6 offers
   *"A formal derivation in Lean can certify its formal statement; that the
   statement renders the mathematical part of such a mechanism is a reading of
   both."* The prose of the Background is the author's.
4. **The contract's title and §0 scope line** — `rationale of the witness mark`
   frames the document as an argument; the revision proposed is semantic, and
   the framing stays the author's.

---

## 5. Deliberately out of scope of this page

The `.bib` generator's loss of superscript glyphs (`ATLAS21zz`, `CMS20ww`) is a
family-level pipeline limitation, recorded in `PEND-002` row G; the push and
release mechanics are the operator's and are recorded in rows J and PEND-002's
state section. Neither is a decision the author is asked to take here.

## 6. State at writing

v0.4.0 released and pushed (`9a6a75a`), the two follow-up commits pushed
(`2fb9012`, `ffb7fed`); `validate` exit 0 (584 tests, 0 slow-only excluded),
build 0 errors; the marks 326 with 111 testrefs, the suite's census pinned.

## 7. Verification of the proposed MSC codes (§2) — done

Checked against the AMS MSC2020 list (and zbMATH Open where noted), one row per
code, official title quoted verbatim with its source:

| code | official MSC2020 title | verdict |
|---|---|---|
| `81T30` | *String and superstring theories; other extended objects (e.g., branes) in quantum field theory [See also 83E30]* | appropriate, but better as the second primary: the paper never derives anything from string theory; the code is the family's umbrella and the landscape/vacuum-selection framing it argues against |
| `83E15` | *Kaluza-Klein and other higher-dimensional theories* | **the best fit and the natural first primary** — the tower read as a warped throat with the Randall–Sundrum equations and the KK spectrum is textbook 83E15 |
| `83F05` | *Relativistic cosmology {For astrophysical cosmology, see 85A40}* | appropriate in kind: de Sitter with an observer inside and the observed `Λ` read as a level is this code, not 85A40; the weakest of the three primaries and replaceable by 83D05 or 81V17 if the de Sitter material ever shrinks to a section |
| `11A55` | *Continued fractions {For approximation results, see 11J70}* | **questionable**: the golden ratio enters as the fixed base of the tower and as the spacing constant, and the code classifies the constant rather than a technique. The manuscript does use the continued-fraction characterisation once — "for no number outside the class of `φ`, those whose continued fraction ends in ones" (the Hurwitz passage) — so the code is defensible; `11B39` (*Fibonacci and Lucas numbers and polynomials and generalizations*) is the closer home for the arithmetic that is used throughout |
| `68V20` | *Formalization of mathematics in connection with theorem provers [See also 03B35, 68V15]* | exact and uncontroversial; already the family's secondary in 01, 02 and 03 |

**The checker's recommendation**: `Primary 83E15, 81T30, 83F05; Secondary
68V20` — with `11A55` kept only if the paper is taken to exploit the
continued-fraction structure of `φ` (it does so once, as quoted above).

**For the author, three ways to settle the secondary**: (a) `Secondary 68V20`
alone — the Lean formalisation is the defensible second secondary and the
paper's arithmetic is then covered by the primaries; (b) `Secondary 11B39,
68V20` — the Fibonacci/Lucas arithmetic that the text actually uses; (c)
`Secondary 11A55, 68V20` — the proposed set, on the strength of the one
continued-fraction sentence. The operator agreed with the set as first
proposed; the check moved the open point to the secondary only, and the order
of the primaries (`83E15` first) to the centre of gravity the paper has.
Nothing is written into `main.tex` until the author rules.