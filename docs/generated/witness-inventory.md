# Witness inventory — 05-kk-golden-throat

> **GENERATED** — `pnpm run witness:inventory` (`scripts/tasks/witness-inventory.ts`) rewrites
> this file from the working tree; `pnpm run inventory:check` (inside `validate`) fails with
> a diff when it drifts. Do not edit by hand.

Measured over the tracked manuscript sources (`main.tex` and `src/**/*.tex`) — 1 files. TeX comments (a line whose first non-space character is `%`) and the lines that *define* a counted macro are excluded; nothing here is copied from an older document. The form taxonomy is the one of `docs/witness-contract.md` §6.1.

## Marks

| form | count |
|---|--:|
| own-line `\witness[ids]{P}` | 6 |
| own-line `\witness[ids]{N}` | 1 |
| own-line `\witness{P}` (bare) | 0 |
| own-line `\witness{N}` (bare) | 0 |
| inline `\witness[ids]{P}` | 199 |
| inline `\witness[ids]{N}` | 107 |
| inline `\witness{P}` (bare) | 14 |
| inline `\witness{N}` (bare) | 3 |
| `\witness[\testref{…}]{N}` marks | 108 |

Ids carried by `N` marks: **109 ids over 96 distinct**.

## Decoration and accounting macros

| macro | occurrences in the manuscript |
|---|--:|
| `\LeanInline` | 0 |
| `\LeanStar` | 0 |
| `\LeanTally` | 0 |
| `\LeanCW` | 0 |
| `\leanline` | 0 |
| `\code` | 36 |
| `\testref` | 132 |
| `\witness` | 331 |
| `\witnessblock` | 0 |

## Gates measured here

| gate | result |
|---|---|
| citation-key lint (no key, no `\cite` inside a tag) | **0 failures** |
| stars (`\LeanStar` body uses) | **0** |
| `Tier` column in a table | **0** |
| `pending(D7)` markers | **0** |
| `\witness[…]` id parts that are neither a `\testref`, a snake_case id nor a qualified declaration | **41** |
| open sites (`(open;`) | **0** |

`\witness[…]` ids that are neither a `\testref`, a snake_case id nor a namespace-qualified declaration (41 occurrences, 26 distinct):

- `bessel\_J1\_zeros` ×5
- `eta\_T` ×4
- `binEntropy\_half` ×3
- `dS\_entropy\_law` ×3
- `S\_acts\_as\_mirror` ×2
- `dedekindEta` ×2
- `pairing\_FP\_modulus\_half` ×2
- `rs\_scale\_is\_H\_at\_bottom` ×2
- `D\_conjugated\_hop\_is\_one` ×1
- `D\_conjugated\_hops\_equal` ×1
- `D\_sq\_eq\_eta` ×1
- `H\_half\_one\_bit` ×1
- `J\_four` ×1
- `J\_lifts\_W10` ×1
- `J\_sq` ×1
- `J\_swaps\_moduli` ×1
- `antisymmetric\_pairing\_is\_J` ×1
- `capacity\_point\_eq\_G` ×1
- `dS\_covers\_half\_hyperboloid` ×1
- `eta\_eq\_exp\_fourA` ×1
- `eta\_power\_T\_phase` ×1
- `golden\_isAlgebraic` ×1
- `partition\_T\_invariant` ×1
- `ring\_mode\_below\_BF` ×1
- `theta\_S\_law` ×1
- `worldline\_modulus\_is\_GN` ×1

## Per-file marks

| file | `\witness` marks |
|---|--:|
| `main.tex` | 330 |

Re-generate with `pnpm run witness:inventory`; a hand-edited figure is a defect.
