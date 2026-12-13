# WIT-006 — the machine-check disclaimer is removed from the mark semantics

- **decision**: the operator's (2026-12-08): the sentence family *"the inspection that joins
  them — a reading of both texts — is not machine-checked"* is **poor, weak and an AI
  artefact** — a declaration no paper owes, partially false, and still present in many places.
  It is removed from every live surface.

## Why it is an artefact, and why it is partly false

1. **It is exculpatory, not declarative.** The text asserts a claim and, in the same
   sentence, immunizes itself against the claim ("…is not machine-checked"). Nobody asked.
   The reader of a mathematics paper already knows the division of labour — the proof lives
   in the Lean file, the statement lives on the page. Appending a ledger of what has *not*
   been verified answers a suspicion the text itself plants. That move — optimize for not
   being caught claiming, rather than for saying what is true and owning it — is the AI
   signature the operator identified: not taking responsibility, and taking it in the wrong
   direction.
2. **It describes a procedure that does not exist.** "The inspection that joins them" is not
   a step anywhere in the workflow: marks are set while writing; the gates check the mark's
   form (`\witness` raises on a malformed argument), the ids (`\testref` pins the test), the
   census (`inventory:check`) and the counts. No one performs an act called the inspection.
3. **It understates what is checked and misstates what is not.** The machinery does check
   large parts of the join; and on the formal side the printed statement *is* the
   declaration's statement — the same sentence copied, exact by construction, not inspected.
   What remains is the paper's claim that its sentence and the formal statement say the
   same thing: a **constitutive act**, not a hypothesis carrying a verification status. A
   definition is not "not machine-checked"; the question does not apply. Attaching the
   status to the claim silently demotes it to an unverified conjecture about itself —
   which is precisely the weakness the operator read in it.
4. **Why it was everywhere**: WIT-005 relocated the noun instead of deleting it (the
   "inspection layer"), and the contract is byte-identical and pinned in all seven
   repositories, so the clause propagated with it.

## The six live passages, before → after

| # | surface | before (fragment) | after |
|---|---|---|---|
| 1 | contract §6.2 | *What no execution decides is the relation between φ and S… the certificate is the kernel's, the claim is the paper's, and the inspection that joins them — a reading of both texts — is not machine-checked.* | *The relation between φ and S is the paper's to state… `P` therefore denotes a certificate of φ carried under that claim — the kernel certifies the derivation, and the claim that this formal sentence states the paper's sentence is made by the paper, where the mark is set.* |
| 2 | contract §6.2 (*How the pair comes to be*) | *…claimed exact by the paper — this statement, formalised — while what remains un-machined is the inspection of that identity, short enough… to be checked by hand…* | *…claimed exact by the paper — this statement, formalised —; a statement of finite content puts its whole content into both encodings, so the two stand to be compared in full against the sentence printed beside the artefact…* |
| 3 | contract §6.2 (class naming) | *Naming a class* proved *would move the certificate across the inspection that the paper declares and the machine does not check…* | *Naming a class* proved *would make the certificate a predicate of the sentence — the paper's claim included — and would leave `P` and `P*` indistinguishable.* |
| 4 | `05 main.tex`, Evidence tags | *…the mark carries the certificate of that claim, and the inspection that joins them is not machine-checked.* | *…and the mark carries the certificate of that claim.* |
| 5 | `02` introduction, Protocol | *…the mark carries the certificate, not the inspection;…* | *…the mark carries the certificate of that claim;…* |

**Residual sweep** over the live surfaces (contract + all `.tex` of the seven): one hit —
`03 src/chapters/02-methods.tex:527` *"by inspection of the three terms"*, ordinary
mathematical prose (a direct check of three terms), kept.

## Reviewed and kept (definitional, not exculpatory — open to the operator's overrule)

- `05 main.tex`: *"A mark set beside a claim is a pointer to where the claim is checked,
  never a verdict: it says nothing about the truth of the sentence that carries it."* — the
  denotation boundary of the alphabet (what the mark's proposition is about), matching the
  contract's *"the proposition the mark carries is about A, and the truth of S is not among
  its terms"*; it defines the mark, it does not exempt the authors.
- the `N` bullet *"it is not a derivation of the statement and not a proof"* — the real
  distinction between the two classes.
- the rule-bans (*never an alias for proved*, *never a verb*, the banned phrase
  "proven in Lean") — normative discipline of the alphabet.

**Not touched**: historical records quoting the then-text (`HANDOFF-001`, `HANDOFF-002`,
`SPEC-005`, `DEC-001`, `WIT-005`, `AUD-004`) — they document what was said, when.

## Gates and commits

- `05-kkgt`: build 0 errors, validate **591 passed**, manifest ✓ **50** shared files →
  `1489a2a` (the concurrent wave's `deposits.json` left untouched; the repository was
  renamed `05-kk-golden-throat → 05-kkgt` and released to v0.10.0 by that wave while this
  round was in flight — the `FAMILY` constant already carries the new name everywhere).
- `02-odd-zeta`: build 0 errors, validate **233 passed**, manifest ✓ 50 → `fe01e6b`
  (its own wave had released v2.4.0 in the meantime).
- contract repinned, `manifest:check` green in all seven: 01 `08a3a80`, 03 `617fc6f`,
  04 `87883f6`, 06 `f646ab5`, 07 `12030ad`.
