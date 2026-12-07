# AUD-004 — family sweep for WIT-005-class errors in the witness semantics

- **date**: 2026-12-07
- **scope**: 01-hilbert-polya, 02-odd-zeta, 03-crystalline-worldsheet, 04-mersenne-cr,
  05-kk-golden-throat, 06-law-instrument, 07-rep-wh (the deposited family).
  **Excluded by the operator**: 05-granularity and 01-primitive-complex-field-dup.
- **question**: after WIT-005 (the exactness claim replacing "is a reading"), does any
  repository of the family still carry the weak class — or an adjacent insidious error —
  in its mark-semantics declarations, including the repositories that declare the
  convention for Lean witnesses and numerical tests without using the `\witness` macro?

## Method

Regex sweeps over every tracked `.tex` (manuscript) and `docs/*.md`, non-comment lines only,
in four pattern classes:

1. the weak class: `a reading of both`, `is a reading`, `names a reading`, `form of a
   reading`, `an interpretation declared`, `declared reading`, `is read as`, `not a
   machine-checked`;
2. the declaration passages: any non-comment line coupling witness/mark/tag/certificate/
   convention with Lean/Mathlib/kernel/numerical/test;
3. underclaims: `(mark|witness|tag) indicates|suggests|points|signals`;
4. overclaims: `machine-checked correspondence|statement|identity`, `the mark proves|verifies
   the statement`, plus stale class marks (`\tier{R}`, `\tier{L}`, `P*`, `\tier{H}`).

## Findings

### F1 — 07-rep-wh still carried the pre-WIT-005 contract · fixed

07 was **not in the repository list used by the WIT-005 propagation**. Its
`docs/witness-contract.md` still held all four weak passages (4 hits; every other repository
held exactly the one intentional "a reading of both texts — is not machine-checked", attached
to the inspection layer).

- fixed in `07-rep-wh` commit **`6aa535a`** — contract replaced with the family text + repin;
  `manifest:check` green (40 shared files at the time); the concurrent wave's dirty files
  (`package.json`, `pyproject.toml`, `uv.lock`, `CITATION.cff`) untouched.
- the wave's `chore: release v0.3.0` (`e16069d`) then landed **on top of the fix**, so the
  released contract is the corrected one; HEAD's contract is byte-identical to 05's.

### F2 — the census tool was unpinned and on the pre-move layout in 06 and 07 · fixed

| | 01–05 (family standard) | 06, 07 (before this sweep) |
|---|---|---|
| `scripts/tasks/witness-inventory.ts` | hash `540a4018…`, writes `docs/generated/witness-inventory.md` | hash `25aec651…` (pre-DOCS-CONSOLIDATION), writes `docs/witness-inventory.md` |
| pin in `shared-files.json` | pinned | **absent** — `manifest:check` could not see drift |
| tracked census | `docs/generated/…` | `docs/…` (the path the consolidation retired) |

Insidious because the one shared tool that *writes* the census ran ungated in two repositories
while their own `inventory:check` stayed green (it checks their own old layout). Fixed in
`06-law-instrument` **`dbabdea`** and `07-rep-wh` **`5de5701`**: task file from 05, census moved
(`git mv`) and regenerated, pin added, `docs/citations.md` link followed. Both amended so the
committed census equals the regenerated one; `validate` green in both (06: manifest ✓ 41,
204 pytest passed; 07: manifest ✓ 41).

## Clean bill (no instance found)

- **Declaration passages** — 02 `intro:103` (certificate layer) + Protocol (three layers,
  WIT-005); 03 `intro:302` (certificate) + `conclusiones:31` ("in correspondence with what is
  proved" — asserts the correspondence); 05 Evidence tags (three layers); 01
  ("formalized in Lean~4 and checked by the kernel … zero `sorry` … axioms limited to…") with
  axiom disclosure; 04 ("All statements … formally verified in `golden_mersenne.lean` … two
  external inputs enter as axioms … `φ²=φ+1` is a theorem, not an axiom") plus the
  *Numerical versus algebraic* remark separating the exact theorem from the double-precision
  version; 06 and 07 manuscripts carry no apparatus and make no statement of this class.
- **Underclaims**: 0 hits in the seven repositories. **Overclaims**: 0 hits.
- **Stale class marks** (`\tier{R}`/`\tier{L}`/`P*`/`H`): 0 hits in all seven.
- **`docs/witness-decisions.md`**: byte-identical across the seven (sha `037d4a44…`), 0 weak hits.
- Legit homonyms left intact: mathematical readings (05 ×6, 03 ×4, 02 ×2), 06's philosophy
  prose (×3), 02's notation index (symbol senses), the `optional argument is read as` code
  comments.

## Open flags (not acted on)

1. **05-granularity** (excluded from the sweep) prints **42 `\tier{L}` marks** — a class the
   family alphabet retired — and tracks no contract. Open arrangement question for the operator.
2. **04-mersenne-cr** carried one instance of the interpretive-disclaimer class
   (`03-factor-three:288`, "In this reading the identity is…") — **fixed** the same day in
   `04-mersenne-cr` commit `d4f0666`: the hedge is dropped and the sentence stands as the
   remark's consequence of the certified result ("The identity is therefore neither an axiom
   nor a bare definition…"); build 0 errors, validate green. The "that X is a reading"
   disclaimers (05 ×9, 02 ×4) remain standing by the WIT-005 decision — unifying them is a
   separate ruling for the operator.
3. ~~**The exclusion registry names a ghost path**~~ — **resolved**: `manifest.ts` was
   hardened (an `excluded` entry must name a file this repository carries; the family list
   gained 07-rep-wh; the stale five/six counts corrected to seven) and run against the old
   registry **before** the fix, which threw exactly the real stale claims — the census key
   (ghost in all seven) and `.chktexrc` (ghost in 02/03). The census key was renamed to
   `docs/generated/witness-inventory.md` everywhere, `.chktexrc` was dropped from 02/03 with
   its reason made drift-proof in the five repositories that carry it, and `manifest.ts` was
   repinned. `manifest:check` green in all seven (41 shared files; 10 exclusions, 9 in 02/03);
   05 `test:build` 33/33 and `validate` 591 passed. Commits: 01 `75e6104`, 02 `8f017f9`,
   03 `6d386f9`, 04 `7274d0f`, 05 `1bdbb36`, 06 `691d7d1`, 07 `8d42b45`.
4. **01 and 04 have no protocol paragraph** (they annotate inline: `Lean: \code{…}` /
   audit appendix) — not an error, but an asymmetry with 02/03/05 if the operator wants a
   uniform declaration section.
