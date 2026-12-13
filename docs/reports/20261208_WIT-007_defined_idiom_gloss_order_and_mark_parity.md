# WIT-007 — the idiom is defined, the gloss precedes the first mark, the bare testrefs are marked

- **date**: 2026-12-08
- **decision**: the operator's — the principal author uses *proved in Lean* as a synonym for
  "the statement carries a derivation certificate in Lean"; that is **acceptable provided it is
  defined**, and the constraints are: never weaken the authors' claims, never introduce
  *readings* or artificial non-identification. The derivation certificate guarantees the
  derivation, and the authors claim exactness of their statements against their certificates.

## What was corrected (05-kkgt)

1. **The gloss now precedes the first use of a mark.** The *Evidence tags* paragraph moved
   from §2.3 Abduction (old line 549) to §1 Introduction, immediately before the paragraph
   that first carries a mark (old first use: line 331). The reader now meets the definition
   before any mark.
2. **The idiom is defined where the marks are defined.** The gloss gained one sentence:
   *"A statement carrying* \witness{P} *is proved in Lean: the certificate guarantees the
   derivation, and the exactness claimed against it is the paper's."* — the author's idiom,
   tied to the certificate, with the claim of exactness owned by the paper. No disclaimer, no
   reading.
3. **The alphabet is no longer introduced twice.** The clause *"the alphabet has two marks,
  * \witness{P} *and* \witness{N}*"* — redundant inside the gloss, which had just defined both
   marks — was dropped; the notation index keeps its reference row (an index re-glosses by
   design). The word *alphabet* leaves the manuscript prose entirely; it remains the
   contract's standard term (§6.9), so no family terminology changed. (Renaming the contract
   term stays open with the other terminology decisions of `HANDOFF-001`.)
4. **The bare testrefs got their marks.** Three body claims cited a test without carrying it:
   `test_gap_structure_at_n1000` (three gap lengths), `test_the_modes_are_orthogonal_only_in_the_eta_product`
   (orthogonality) and `test_vector_ratio_depends_only_on_the_depth` (depth-only ratio). Each
   test was read first and asserts exactly the claim it now marks, so each claim now carries
   `\witness[...]{N}` in the standard form. Census after the change: **109 N marks, every one
   carrying a test id; 205 P marks, none carrying a test id** (P ids are declaration names, by
   design). The reproducibility-section testref (`main.tex` "A number the suite checks carries
   its test, as …") is an *example* of the convention, not a claim — left unmarked.

## The contract: the ban becomes a definition (family-wide)

`docs/witness-contract.md` §6.2 carried *"the phrase \"proven in Lean\" is banned"*. That ban
has a decision history (`HANDOFF-002` D11.3: applied in `33cb523`, **withdrawn** in
`2a6141c`, later restored by `020056b`). Per the operator's ruling it is now a **definition**:

> *A mark is never a verb. No conjugation — a sentence never turns `P` or `N` into a verb.
> The idiom* proved in Lean *is defined, not banned: a statement is proved in Lean exactly
> when it carries `P` — a derivation certificate whose kernel guarantees the derivation of
> the formal statement printed beside it —, and the paper claims that formal statement to be
> its own, exact. The certificate guarantees the derivation; the claim of exactness is the
> paper's, made where the mark is set.*

The class-naming rule stays (*proved* is predicated of the sentence, a mark of the pair —
naming a class *proved* would leave `P` and `P*` indistinguishable), and the first bullet
(the mark is never an alias for *proved*, never a confidence grade) is untouched. Contract
repinned; `manifest:check` green in all seven repositories.

## Open items for the principal author

1. **`main.tex:1490` prints `8.31`; its own cited test asserts `8.30`.**
   `test_the_scale_in_powers_of_two_is_the_printed_8_30` computes
   `round(log2(fitted_scale·1000/koide_scale), 2)` and asserts `8.30` with `abs=5e-3`; the
   suite is green (591 passed), so the computed value rounds to **8.30**, while the
   manuscript — since the v201 author round (`6684f0e`) — prints **8.31**. The testref name
   itself says `…_printed_8_30`. Either the manuscript number is a transcription slip (fix
   the text to 8.30) or the author recomputed with different inputs (then the test and its
   id must follow). **Not touched**: the number is the author's, and marking it would certify
   a value the test does not produce — which is why this claim was left without a mark.

   Census after the change (from the regenerated inventory): **111 N marks carry a
   test id** — every claim-marking N does (the two bare `\witness{N}` are the gloss and
   the notation-index row); **205 bracketed P marks and 14 bare** (the bare ones are the
   gloss, the index and the marks that point at declarations proved in the cited papers),
   none carrying a test id — P ids are declaration names, by design.
2. **The term *alphabet***: kept in the contract (§6.9 standard), removed from the manuscript
   prose; a rename remains an author terminology decision alongside `HANDOFF-001`.

## Gates

- `05-kkgt`: `counts` ✓, `witness:inventory` ✓, build **0 errors**, `validate` exit 0 —
  **591 passed / 3 deselected**, `inventory:check` ✓, `manifest ✓ 50`.
- contract repinned, `manifest:check` green in all seven.
