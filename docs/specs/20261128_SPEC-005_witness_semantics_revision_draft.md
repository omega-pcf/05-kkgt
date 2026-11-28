# SPEC-005 — witness semantics: revision draft

| Field | Value |
|---|---|
| **id** | `SPEC-005` |
| **title** | Restatement of the witness semantics and the minimal revision of `docs/witness-contract.md` that would carry it |
| **status** | **proposed** — for the principal author's review; **not applied**, **not indexed**, **not committed** |
| **date** | 2026-11-28 |
| **version** | 0.1 (draft for decision; a draft is superseded, never edited in place) |
| **scope** | The semantics of the witness mark: what a mark denotes, the (artefact, check) pair, what a Lean artefact establishes, why no class is named *proved*, the roles of `P`, `N`, `P*`, and the id rule. Plus a punch list against `docs/witness-contract.md` (v2.0, 2026-11-25) and a language audit of `main.tex` and `docs/`. No file other than this one is touched |
| **sources read** | `docs/witness-contract.md` (all, 1112 lines) · `docs/citations.md` §8 · `docs/usage.md` · `docs/style-guide.md` §1, §8.3 · `docs/reports/20261115_DEC-001_witness_decisions.md` · `docs/reports/20261117_WIT-003_rationale_applied_state.md` · `docs/witness-decisions.md` · `docs/witness-inventory.md` · `main.tex` (preamble, *Evidence tags* gloss at 532–540, the Imported-statement gloss at 960–963, *Code and data* at 2698–2734) · working tree at `6d5b5ce` |
| **authorship** | Hermes Agent (academic profile), at the operator's request |

---

## 0. Status of this document

This is a **proposal**. It states what the semantics are, what the standard
would have to say to express them, and where the repository's language departs
from them. It decides nothing and applies nothing:

- `docs/witness-contract.md` is **not edited**; §2 is a punch list, addressed to
  the author, in the form *location · operation · exact text*.
- No other applied document is edited: `docs/citations.md`,
  `docs/witness-decisions.md`, `docs/witness-inventory.md`, the reports,
  `main.tex` and the preamble are read only. Where §3 proposes a replacement
  inside one of them, it is a proposal.
- This file is **not entered in any index** (`docs/README.md`, `docs/specs/`
  has no index of its own, `docs/witness-decisions.md` has no row for it). It
  takes an index entry and a decision row only after the author approves it.
- Nothing is committed or pushed.

A second convention of this document: quotations of the current text are exact,
with `file:line` of the working tree at `6d5b5ce`; line numbers move under
concurrent editing, so each site is also identified by its sentence.

---

## 1. The semantics, restated

### 1.1 The pair

A *witness* for a sentence S is a pair

> (A, c)

where A is an **artefact** — a file, a declaration, a script, a test — and c is
a **check procedure** for A: a predicate on executions, whose arguments are A
and a declared environment E = (pinned toolchain or interpreter, tolerances,
invocation, revision). The pair carries an **id** ι.

A mark written beside S denotes ι. It records that the pair exists and that
c(A) returned *pass* under E. It records nothing else. The proposition a mark
carries has A for its subject; the truth of S is not among its terms. This is
the whole of the semantics, and every rule of the standard is a constraint on
the syntax, placement or naming of such a denotation.

Two consequences follow at once, and they are the ones the vocabulary of the
documentation has to keep:

1. A mark is **referential**. Its content is a location at which a check can be
   run again; the pass/fail the reader obtains there is the reader's, and it is
   a verdict on A.
2. A mark is **not a verdict on S**. No term of the mark denotes S's truth, and
   no rule of the standard may attach one.

### 1.2 The formal case

For the formal class, A is a *formalization* S_f = (φ, π): a sentence φ in the
prover's language together with a derivation term π. The procedure c is
elaboration followed by the kernel check, under a pinned toolchain T.

What returns *pass* is the judgement π : φ. Equivalently: φ is derivable in the
rules of T. That is a **finite derivation certificate of a formal sentence**,
and its properties are exactly these:

- It is **finite**: a derivation term is a finite object, and the kernel's
  acceptance is a finite computation on it.
- It is **relative**: the certificate is a derivation from the rules and
  declared axioms of T. It establishes nothing about T itself — not its
  consistency, not its adequacy, not the faithfulness of its semantics. φ is
  *derivable*, not *true*: truth is relative to a model, and the kernel does
  not certify models.
- It is **indexed by the pin**: T is a component of E. A change of toolchain, of
  Library revision or of elaboration options changes c, so the certificate is a
  statement about the execution of c under T, and a new T requires c to be run
  again.

What no execution decides is the relation between φ and S. That relation is an
**interpretation declared by the paper**: the formal statement is printed beside
the mark, and the identification

> S_f ↦ S

is a reading of both texts. `P` therefore denotes a certificate of φ together
with a declared reading; the second conjunct is not machine-checked, and no
toolchain decides it. A mark cannot be strengthened past this point by any
phrasing, because the gap is not one of effort but of kind: the machine has
access to φ and π, and not to S.

### 1.3 The numerical case

For the numerical class, A is a test of the suite, c its invocation, and E the
tolerance, seed and conditions the test declares. What returns *pass* is the
assertion of a computed value against a stated value within that tolerance. `N`
denotes that pass together with the declaration of E; it denotes no statement
about the object the number describes beyond what the tolerance states. A test
is a check of a computation, not a derivation, and the standard already says so
(§6.2).

### 1.4 Why no class is named *proved*

A class name must denote a property of the pair, because the pair is what the
mark denotes. *Proved* fails that condition in four ways:

1. **Predication.** *Proved* is said of S, or of a proof of S. The mark is said
   of (A, c). A class so named would be predicated of an argument the mark does
   not carry.
2. **Transport.** In the formal case the certificate bears on φ. Reaching S
   requires the declared reading S_f ↦ S. *Proved* performs that transport
   silently and attributes its result to the machine, which is precisely the
   step §1.2 separates out as the paper's.
3. **Discrimination.** *Proved* does not separate `P` from `P*`. A statement
   written but not yet checked against the corpus is "proved" in the same
   grammatical sense as one whose check has returned *pass*, and that
   distinction is the reason the alphabet has more than one symbol.
4. **Agentivity.** *Proved* names an act and, ordinarily, an agent who
   performed it. A mark names a location at which a mechanical check returned
   *pass*; no agent is denoted.

*Proved* is therefore not an alias of any mark, and not a correct expansion of
`P`. The string `P` is a symbol of the alphabet, not an abbreviation.

### 1.5 The alphabet and the roles of its symbols

The published alphabet is

> { `P`, `N` }.

- **`P`** — the formal pair: a declaration of the named module, its kernel check
  under the pinned toolchain, and the paper's declared reading of the formal
  sentence onto the printed statement.
- **`N`** — the numerical pair: a test of the suite, its invocation, and the
  tolerance and conditions it declares.
- **`P*`** — not a class. It is a symbol of the implementation whose denotation
  is a **state of the work**: written, not yet verified against the corpus. It
  lives only in intermediate layers, the release gate is zero occurrences, and
  a `P*` printed in a released text is a defect of that text, not a third
  element of the alphabet. It denotes no pair, hence no kind of evidence.
- An expansion enters the alphabet only through the family gate of §6.9:
  measured sites, used and documented in the five repositories, counted and
  linted, with the cost of the symbol estimated first. Any admitted symbol must
  denote a property of the pair; that condition is not negotiable, because it
  is what keeps the alphabet an alphabet of witnesses.

### 1.6 The id rule

An id ι is a name that resolves, at a stated revision and in a named module or
suite, to a pair (A, c) and its E. Three constraints follow, and they are the
whole of the id rule:

1. **The bracket carries ids only** — a declaration name, a `\testref` name,
   several of them separated by `, `. Never a bibliographic key, never a printed
   number, never a word of appraisal.
2. **A mark with no id is class-pure** (`[P]`), and the artefact is then the one
   named in the sentence itself; §6.5 rule 3 forbids a bare mark with nothing in
   its sentence to point at, and no id is invented for a site.
3. **The id is what makes the mark re-executable.** The reader resolves it and
   runs c; the manuscript is trusted for the resolution only, never for the
   outcome. An id that does not resolve is a defect of the text, not a weaker
   mark.

An artefact of a sibling repository is admissible — `main.tex:962` already
attributes such marks in prose (`in this note's Lean module or, where their
source is cited, in that of~\cite{CW6}`) — and the attribution is part of the
id's resolution: a bare name does not identify its repository.

### 1.7 The reading in the working practice

A statement of the manuscript is first written in prose, as the hypothesis the
argument is to test. Its formal statement is a second encoding of the same
sentence, and writing it — then running the derivation — tests hypotheses the
prose made without stating them: an obligation the elaboration cannot close
names an assumption the prose left implicit. The two encodings are revised
together until they agree clause by clause. The correspondence between them is
then a reading of both, as §1.2 says, not a machine-checked fact; and for a
statement whose content is finite the reading is short enough to be checked by
hand against the sentence printed beside the artefact, which is why the
fidelity of the encoding is highest there. Neither encoding is authoritative by
default: the object of the paper is the mathematical statement, the artefact is
evidence about it, and a disagreement between them may be a defect of either.
This is the diagnostic value of keeping both — a derivation that fails can be
localised to an ambiguous prose clause, to a wrong formalisation, to a wrong
correspondence, or to the derivation itself.

---

## 2. Punch list for `docs/witness-contract.md`

### 2.0 Method

Each item gives the section and line of the current file (v2.0, 2026-11-25,
1112 lines), the operation, and the exact text. Items are minimal: no rule that
is already correct is reopened, and no threshold, gate, rendering number or
precedence rule changes. What changes is what a mark is said to denote, the two
class words that carry a verdict, and the two places where a proof is attributed
to a mark instead of to a formal statement.

Vocabulary of the operations: **Replace** (delete the quoted text, insert the
new text in its place) · **Add after** (insert, keep what precedes) · **Delete**.

### 2.1 §1, lines 58–61 — the opening definition

**Replace**

> `P` when the statement is proved and machine-checked in Lean, `N` when it is
> verified numerically with the name of the test that checks it.

**with**

> `P` when a declaration of the project's Lean module is checked by that
> module's kernel under a pinned toolchain, `N` when a numerical test checks
> the number, named by the test that performs the check.

Also **Replace** `how it was established:` (same sentence, line 58) **with**
`on which pair of artefact and check it rests:`.

### 2.2 §2.1, line 101 — the citation form for an external source

**Replace** `for a result proved in one` **with** `for a statement whose formal
artefact is carried by the cited work`. The same phrase recurs at line 507
(§6.5, second paragraph); apply the same replacement there. The citation form
itself — `[P] in~\cite{key}` — does not change.

### 2.3 §2.1, lines 104–106 — "several proofs"

**Replace** `When a claim rests on several proofs of the repository's Lean file`
**with** `When a claim rests on several declarations of the repository's Lean
file`.

### 2.4 §5, lines 332–335 — the peer-review paragraph

**Replace**

> The mark `P` says that a proof is formalised and machine-checked in the
> project's file; `N` says that a number is recomputed in the suite and checked
> against a declared tolerance.

**with**

> The mark `P` records a declaration of the project's Lean file, checked by its
> kernel under the pinned toolchain; `N` records a test of the suite, its
> invocation, and the tolerance and conditions the test declares.

### 2.5 §5, line 356 — the `P*` paragraph

**Replace** `The class exists and works in the preamble` **with** `The symbol
exists and works in the preamble`.

**Add after** `It is a work tool, not a class of the published alphabet.`

> Its denotation is a state of the work, not a kind of evidence: a `P*` printed
> in a released text is a defect of that text (§6.6), not a third class.

### 2.6 §6.0, lines 398–400 — the pointer sentence

**Add after** `it tells a reader where the check lives, not that the claim is
true.`

> The pointer is exact: a mark names a pair (artefact, check) by an id that
> resolves in the repository at the stated revision; §6.2 fixes the pair.

### 2.7 §6.2 — the definition of the pair (the substantive addition)

**Add**, immediately after the heading `### 6.2 What each mark asserts` and
before the first bullet:

> **The pair, and what a mark denotes.** A *witness* for a sentence S is a pair
> (A, c): an artefact A — a file, a declaration, a script, a test — and a check
> procedure c for A, a predicate on executions whose arguments are A and a
> declared environment E = (pinned toolchain or interpreter, tolerances,
> invocation, revision). The pair carries an id ι. A mark written beside S
> denotes ι and records that the pair exists and that c(A) returned *pass*
> under E. It records nothing else: the proposition the mark carries is about A,
> and the truth of S is not among its terms.
>
> For the formal class, A is a formalization S_f = (φ, π) and c is elaboration
> followed by the kernel check under a pinned toolchain T. What returns *pass*
> is π : φ, i.e. φ is derivable in the rules of T: a finite derivation
> certificate of a formal sentence, relative to the axioms the module declares
> and indexed by T. What no execution decides is the relation between φ and S.
> That relation is an interpretation declared by the paper — the formal
> statement is printed beside the mark, and the identification S_f ↦ S is a
> reading of both texts. `P` therefore denotes a certificate of φ together with
> a declared reading; the second conjunct is not machine-checked.

**Replace** the `P` bullet

> - **`P`** — an artefact of the named formalization, checked by that
>   formalization's own machine. The correspondence between that artefact
>   and the statement of the paper is a human reading of both, and is not
>   asserted by the mark.

**with**

> - **`P`** — a declaration of the named Lean module, elaborated and checked by
>   that module's kernel under the pinned toolchain: a finite derivation
>   certificate of a formal sentence S_f. The correspondence S_f ↦ S between
>   that sentence and the statement of the paper is an interpretation declared
>   by the paper, and is not asserted by the mark.

**Replace** the `N` bullet

> - **`N`** — an executable numerical test with a stated tolerance and
>   condition. The test is evidence; it is not a proof.

**with**

> - **`N`** — an executable numerical test with a stated tolerance and
>   condition, run under a declared environment. What the test returns is a
>   verdict on the value it computes; it is not a derivation of the statement
>   and not a proof.

**Add**, as a new paragraph after the bullet list (whose last words are `a
degree of confidence, a provenance grade or a citation.`):

> The word *proved* is predicated of the sentence; a mark is predicated of the
> pair. Naming a class *proved* would move the certificate across the reading
> that the paper declares and the machine does not check, and would leave `P`
> and `P*` indistinguishable.

### 2.8 §6.5, rule 3, lines 537–539

**Replace** `the Lean declaration that proves it` **with** `the Lean declaration
that carries it`.

### 2.9 §6.5, rule 5, line 546

**Replace**

> **`\witness{P}` without a bracket** means proved here, with no theorem name
> quoted at that point;

**with**

> **`\witness{P}` without a bracket** records a formal artefact of this note's
> module, with no declaration name quoted at that point;

### 2.10 §6.5, rule 7, line 562 — the verb

**Replace** `that need to tag a claim as written but not yet verified against
the corpus` **with** `that need to record a claim as written but not yet
verified against the corpus`.

### 2.11 §6.5, rule 8, lines 568–571 — the verdict compound

**Replace** `**No status tags in captions.**` **with** `**No marks in
captions.**`

**Replace** `which carries the status;` **with** `which is where the pointer to
the check is;`

**Replace** `Tags belong to the body.` **with** `Marks belong to the body.`

### 2.12 §6.8, gate 3, line 623 — the class word in the gate

**Replace**

> 3. **No `Tier` column** in a ledger table; a table carries no tier label.

**with**

> 3. **No column of classes** in a ledger table (the retired header is
>    `Tier`); a table carries no `P`, `N` or `P*` label.

The parenthetical keeps the literal token the census measures
(`docs/witness-inventory.md:44`), so the gate and its measurement stay in
step.

### 2.13 §6.9, line 642 — the class word in the alphabet section

**Replace** `**No new tier labels in ledger tables.**` **with** `**No new class
labels in ledger tables.**`

### 2.14 §6.13, line 1012 — the ledger segment name

**Not in this punch list.** The heading `Proved claims registry` is an applied
naming choice, and the whole of §6.13 is a decision about what ledgers carry.
The audit in §3.4 gives the drafted replacement; whether to take it is §4,
item 2.

### 2.15 §6.2 — a new paragraph after the definition of the pair

**Add**, after the paragraph §2.7 inserts:

> **How the pair comes to be.** A statement of the manuscript is first written
> in prose, as the hypothesis the argument is to test; its formal statement is
> a second encoding of the same sentence. Writing it and running the derivation
> tests the hypotheses the prose made without stating them: an obligation the
> elaboration cannot close names an assumption the prose left implicit, and the
> two encodings are revised together until they agree clause by clause. The
> correspondence between them is then a reading of both — not a machine-checked
> fact — and for a statement whose content is finite the reading is short
> enough to be checked by hand against the sentence printed beside the
> artefact, which is why the fidelity of the encoding is highest there.
> Neither encoding is authoritative by default: the object of the paper is the
> mathematical statement, the artefact is evidence about it, and a
> disagreement between them may be a defect of either. The diagnostic value of
> keeping both is that a derivation that fails can be localised — to an
> ambiguous prose clause, to a wrong formalisation, to a wrong correspondence,
> or to the derivation itself.

This paragraph states a practice, not a rule; it changes no gate, no threshold
and no element of the alphabet. It is the prose counterpart of §1.7 above.

---

## 3. Audit of the repository's language

### 3.1 Method and census

Measured 2026-11-28 on the working tree at `6d5b5ce` with `grep` over
`main.tex`, `docs/*.md` and `docs/reports/*.md`. Three families were counted:

| pattern | what it catches | occurrences |
|---|---|---|
| `tier` as a token part (`tierP`, `tierids`, `l__tier_*`, `\tier`) | implementation names and the retired macro | `main.tex` 31 (25 lines); `docs/` 401 `\tier` tokens |
| `tiers?` as a word | the class word | `docs/` 39 |
| `tag`/`mark` as verb or verdict compound; `proved`/`proof` predicated of a mark | the families of §3.3–§3.4 | 14 sites (6 + 8; §3.5 re-reads six of them as conflations) |

Of the 39 word occurrences of `tier`, **4 are ordinary English outside this
subject** — the fetcher's "tier-3 unlocker" (`CIT-001:124`, `CIT-002:31`,
`CIT-002:129`) and the version-display tier (`CVR-001:103`, `SPEC-004` uses
"two-tier" in the same vendored sense). They are not class words and nothing is
proposed for them. The remaining **35** split into 10 in the live norm
documents and 25 in the historical reports.

### 3.2 `tier` as a class word

#### 3.2.1 `main.tex` — implementation names only

All 31 occurrences are Expl3/TeX identifiers: the colour hooks `tierP`,
`tierPs`, `tierN`, `tierW` (37, 38, 41, 42; consumed at 82–86), the helper
`\tierids` (62, 67, 71–74, 77, 81, 119, 121, 129) and the token-list variables
`l__tier_src_tl`, `l__tier_us_tl`, `l__tier_usx_tl`, `l__tier_uso_tl`
(58–61, 69–74). **Zero occurrences of `tier` as a class word.** These are
implementation names, not terminology: `tierP` is the name of a colour, and
renaming it is a preamble change with no semantic content and no benefit. The
draft proposes none. The only defect on these lines is a comment, §3.4 item 6.

#### 3.2.2 Live norm documents — 10 occurrences, each with its replacement

| site | current text | proposed |
|---|---|---|
| `docs/README.md:11` | `# CSL single-source citation pipeline + witness (tier) contract` | `# CSL single-source citation pipeline and witness contract` |
| `docs/citations.md:157` | `## 8. Witnesses (tiers)` | `## 8. Witnesses` |
| `witness-contract.md:623` | `No `Tier` column ... a table carries no tier label.` | `No column of classes ... (the retired header is `Tier`); a table carries no `P`, `N` or `P*` label.` (§2.12) |
| `witness-contract.md:642` | `**No new tier labels in ledger tables.**` | `**No new class labels in ledger tables.**` (§2.13) |
| `witness-decisions.md:16` (WD-02) | `never a tier, a grade or a citation` | `never a class, a grade or a citation` |
| `witness-decisions.md:17` (WD-03) | `May a ledger table carry a `Tier` column? ... no `Tier` column and no tier label in a table` | `May a ledger table carry a column of classes? ... no column of classes and no class label in a table (the retired header is `Tier`)` |
| `witness-inventory.md:44` | ``Tier` column in a table \| **0**` | **no document edit**: the row is generated by `scripts/tasks/witness-inventory.ts` and its label mirrors the gate's literal token. Changing it is a script change, not a docs edit — §4, item 6 |

The word `class` is already the document's own term elsewhere (`It is not a
peer-review class`, `a class of evidence`, `the two classes`). These ten
substitutions therefore make the class word uniform; they change no rule.

#### 3.2.3 Historical reports — 25 occurrences, no edit proposed

A report is a snapshot, corrected only with the reason recorded
(`docs/usage.md:50`; WD-33). The reports that carry the word fall in three
groups, and none of them is edited:

- **Quoted legacy legend** — `\emph{Tiers:} P, P*, N, L, R` in the merge plans
  (`MRG-001:190`, `MRG-002:100–102`, `MRG-003:105–116`, `WIT-004:778`). It is a
  quotation of the author's front matter; altering it would destroy the record.
- **The retired macro as a token** — 401 occurrences of `\tier` and the
  `tier P — 16 sites` headings of `WIT-004:196, 215, 246, 361, 386`. These name
  a macro and its per-class counts; the macro left the preamble and the counts
  are history.
- **Report prose using the class word** — `WIT-001:109` and `WIT-002:121`
  (`behind the witness tiers`), `WIT-003:138` (`the decision log behind the
  tiers`), `MRG-001:72` (`tier classes`), `:174` (`tier legend`), `:204`
  (`tier legend`). Replacement, if a report is ever reissued:
  `the witness classes` for the first three, `class counts` for `tier classes`,
  `class legend` for `tier legend`.

`docs/citations.md` §8 is the one live document whose heading still dates from
the five-class system: `§8. Witnesses (tiers)` describes an index that now
points at a two-symbol alphabet. §2 lists the replacement; it is the smallest
of the ten.

### 3.3 `tag` and `mark`

The noun *tag* is the document's second name for the mark — some forty
occurrences in §6, plus the applied gloss heading *Evidence tags*. That usage is
not a verdict and is not touched here; whether to normalise it is §4, item 3.
What is in scope is the verb and the compounds in which *tag* carries a status:

| site | current text | proposed |
|---|---|---|
| `witness-contract.md:562` | `that need to tag a claim as written but not yet verified against the corpus` | `that need to record a claim as written but not yet verified against the corpus` (§2.10) |
| `witness-contract.md:568` | `**No status tags in captions.**` | `**No marks in captions.**` (§2.11) |
| `witness-contract.md:570` | `which carries the status;` | `which is where the pointer to the check is;` (§2.11) |
| `witness-contract.md:571` | `Tags belong to the body.` | `Marks belong to the body.` (§2.11) |
| `main.tex:103–106` (preamble comment) | `print in tt inside the tag's own brackets ... An external source is never a key of the tag: it is a real \cite set next to the tag` | `inside the mark's own brackets ... never a key of the mark: it is a real \cite set next to the mark` |
| `main.tex:138` (the package error) | `An external source is a \string\cite\space set next to the tag, never its key;` | `An external source is a \string\cite\space set next to the mark, never its key;` |

The last two are preamble text; they are proposed, not applied, and they change
no behaviour.

### 3.4 `proved` and `proof` predicated of a mark

| site | current text | proposed |
|---|---|---|
| `witness-contract.md:58–59` | ``P` when the statement is proved and machine-checked in Lean` | ``P` when a declaration of the project's Lean module is checked by that module's kernel under a pinned toolchain` (§2.1) |
| `witness-contract.md:332–333` | ``The mark `P` says that a proof is formalised and machine-checked in the project's file`` | ``The mark `P` records a declaration of the project's Lean file, checked by its kernel under the pinned toolchain`` (§2.4) |
| `witness-contract.md:546` | ``**`\witness{P}` without a bracket** means proved here`` | ``… records a formal artefact of this note's module`` (§2.9) |
| `witness-contract.md:537` | `the Lean declaration that proves it` | `the Lean declaration that carries it` (§2.8) |
| `witness-contract.md:1012` | `a **`Proved claims registry`** (only claims with an explicit id)` | `a **`Claims with a formal artefact`** registry (only claims with an explicit id)` — editorial, §4 item 2 |
| `witness-contract.md:101, 507` | `for a result proved in one` / `for a result proved in a source` | `for a statement whose formal artefact is carried by the cited work` (§2.2) |
| `main.tex:37` | `\definecolor{tierP}{rgb}{0.15,0.35,0.65}   % blue   -- proved in Lean` | `% blue   -- P: a formal artefact of the module` |
| `main.tex:41` | `\definecolor{tierN}{rgb}{0.05,0.40,0.20}   % green  -- verified numerically` | `% green  -- N: a test of the suite` |

`main.tex:41` is included because *verified* is the same verdict word in the
other class; the pair of comments is the only place in the manuscript where a
verdict is attached to a colour name rather than to a statement.

### 3.5 Sentences that conflate the lemma with the class

Distinct from §3.4: here the sentence attributes to the *mark* what belongs to
the *declaration*, or to the *alphabet* what belongs to a single lemma.

| site | current text | defect | proposed |
|---|---|---|---|
| `witness-contract.md:332` | `The mark `P` says that a proof is formalised ...` | the mark cannot be a proof of S; the declaration is the formal object | §2.4 |
| `witness-contract.md:356` | `The class exists and works in the preamble` | `P*` is a symbol with a work-state denotation, not a class of evidence | §2.5 |
| `witness-contract.md:546` | `means proved here` | identifies the class with the outcome of the check | §2.9 |
| `witness-contract.md:104–106` | `several proofs of the repository's Lean file ... citing "the proof" in the singular` | a declaration is not a proof of the printed sentence | §2.3 |
| `witness-contract.md:1012` | `Proved claims registry` | a ledger of claims is named by the certificate | §3.4, §4 item 2 |
| `main.tex:537–539` | `\witness{P*} marks a statement written in the module but not yet verified against the corpus; it is an intermediate of the work and no released text carries one.` | the gloss mentions `P*`, which §5 and §6.5 rule 6 forbid (`the gloss does not mention it`, `never mentions `P*``) | **delete the sentence** — this aligns the released text with the standard. The opposite repair (amend rule 6) is §4 item 5 |

The gloss at `main.tex:532–540` is otherwise the model the draft follows: it
already says *a pointer ..., never a verdict*, *it names a re-executable
artefact and says nothing about the truth of the sentence that carries it*,
*the correspondence between the two being a reading of both*, and *a mark is
never an alias for proved*. No change is proposed inside those clauses.

### 3.6 Examined and not flagged

Recorded so that the audit is exhaustive and its silences are deliberate.

- **`main.tex:2670`** — the criterion table's `Status` column (`imposed`,
  `derived`, `recovered`, `met`, `identified`, `compared`). Not a class column:
  it states the relation of a postulate to the theory, carries no `P`/`N`/`P*`
  value, and gate §6.8.3 is about a column of classes. No change.
- **`main.tex:2677`** — `signatures proved and classified` inside that column.
  Prose about the criteria, not a mark; no mark in the cell.
- **`main.tex:650–651`** — `A formal proof in Lean can establish the
  mathematical part of such a mechanism.` The sentence is about formal proof in
  general, not about a mark. It is nonetheless the one place in the manuscript
  where the reach of a certificate is stated in prose, and under §1.2 the
  second clause overreaches by one step. Optional replacement, for the author:
  `A formal derivation in Lean can certify its formal statement; that the
  statement renders the mathematical part of such a mechanism is a reading of
  both.`
- **`main.tex:2664`** — `properties the tower is proved to have`. Prose about
  the tower; the marks that carry the claims sit in the body.
- **`docs/README.md`, `docs/citations.md` §8** — index entries; they state no
  rule, so a class word there is terminology only (§3.2.2).
- **`SPEC-004`** — `two-tier version scheme`. Ordinary English, another subject.
- **`witness-decisions.md:15` (WD-01)** — quotes `\tier[ids]{X}` as the inline
  body form, which the standard now calls `\witness[ids]{X}` (§6.1). Not a
  class-word defect: a retired macro name in a ruled row. Flagged for a
  separate correction, outside this draft's mandate.

### 3.7 Referential integrity of the R/L rationale

Four reports cite `docs/citations.md` §8.3 for "why there is no `R` and no `L`"
(`MRG-001:295, 335, 450`, `MRG-002:355, 419, 480`, `MRG-003:388, 452, 516, 745`,
`WIT-004:36, 365–382`, `DEC-001:98`). **`citations.md` §8 has no §8.3**: it is a
four-paragraph index, and the argument lives in `witness-contract.md` §5
(elimination of `L` and `R`) and §6.9 (the frozen alphabet). The citations are
therefore stale pointers, not wrong rules. Proposed replacement where a live
document cites them: `witness-contract.md §5 and §6.9`. The reports themselves
are snapshots and are not edited. This matters to the present revision because
the strongest statement of "the mark is not a verdict" is arrived at in §5
through the elimination of `R`, and a reader following the old pointer does not
reach it.

---

## 4. What this draft deliberately does not decide

Editorial choices reserved to the principal author. Each is named with the
options the draft considered and none is taken.

1. **The name of the in-text gloss.** *Evidence tags* (`main.tex:532`) is quoted
   twice by the contract (`:46`, `:65`, `:554`). If the noun *tag* is retired,
   the gloss heading and its three quotations change together; the draft
   proposes no such edit.
2. **The name of the ledger segment.** §6.13's `Proved claims registry` could be
   `Claims with a formal artefact`, `Formal claims registry`, `Claims with an
   id`, or left as it stands. The draft proposes the first in §3.4 and decides
   nothing.
3. **Whether the noun *tag* survives in §6 at all.** Some forty occurrences;
   the draft touches only the verb and the two verdict compounds (§3.3). A
   wholesale substitution to *mark* is a readability decision, and the
   alternatives — *mark*, *bracket*, *tag* with a declared synonymy — are
   editorial.
4. **Whether the contract's title and §0 scope line change.** They read
   `rationale of the witness mark` and describe the document as an argument for
   legitimacy, coherence, usability and honesty. The revision proposed here is
   semantic, not rhetorical; the framing is the author's.
5. **The `P*` contradiction.** `main.tex:537–539` prints `P*` in the gloss while
   §5 and §6.5 rule 6 say the gloss does not mention it. Two repairs are
   available: delete the sentence (§3.5, the draft's proposal) or amend rule 6
   to admit a one-sentence mention. The second touches an applied rule; the
   first touches the released text. The author chooses.
6. **The generated census.** `docs/witness-inventory.md:44` and the gate label
   it measures are produced by `scripts/tasks/witness-inventory.ts`. A change of
   the label is a code change with a regeneration, outside the scope of a
   documentation revision.
7. **Admission of a future class.** §1.5 fixes only the necessary condition —
   a class denotes a property of the pair. Whether a symbol for a third kind of
   artefact (a certificate of a different prover, a replayed computation log)
   should ever be admitted, and at what cost, remains with the family gate of
   §6.9 and the author.
8. **Any expansion of `P` and `N` into words.** The draft uses the bare symbols
   throughout and proposes no expansion. `P` is not an abbreviation of *proved*,
   and no printed form gains a gloss.
9. **The manuscript sentence at `main.tex:650–651`.** §3.6 offers a replacement;
   whether the prose of the *Background* is revised is the author's.
10. **Whether an id-less `\witness{P}` remains admissible.** §6.5 rule 5 admits
    it and §1.6 records the admission; the draft does not reopen it, although
    under §1.6 the id is the whole of the mark's traceability.
11. **Index and ledger entries for this document.** `docs/README.md` has no
    entry for it, `docs/witness-decisions.md` has no row, and this draft is not
    a row of the decision ledger. Both are additions that presuppose approval.

---

## 5. What approval would change

For the record, and so that the size of the decision is visible before it is
taken: the punch list is 13 items across eight sections of one file — sixteen
replacements, three additions, no deletion, and one class word retired
(`tier` → `class`) at three sites. No
threshold, gate, rendering number, precedence rule, alphabet
element or placement criterion changes. The audit would add one deletion in the
manuscript gloss (`main.tex:537–539`), two comment replacements in the preamble,
and nine class-word substitutions across four live documents — all of them
proposals, none applied.

The semantics of §1 are already the semantics of §6.0, §6.2 and §6.3 of the
contract; the revision's content is the pair, its id, and the two places where
*proved* still stands for a mark.