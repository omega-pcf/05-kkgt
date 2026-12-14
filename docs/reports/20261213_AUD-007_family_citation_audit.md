# AUD-007 — family citation audit and its repairs (02, 03, 01/04/06/07)

- **date**: 2026-12-13 (audit dispatched 2026-12-08, read-only; findings spot-verified by the operator's session;
  repairs approved by panel and applied the same day)
- **scope**: every `\testref{...}` and every `\witness[...]{N}` across the siblings; claim↔test verification by
  reading each cited test's docstring and asserts next to the claim it sits beside.

## What was applied

| repo | commit(s) | content | gates |
|---|---|---|---|
| **02-odd-zeta** | `c5ed32f` + `888a0c8` (pushed) | 7 misfiled re-pointed (each fitting test verified first), 9 companion dual-tags (5 folded, 4 standalone after witnessblocks), 22 prose wraps, 15 ledger wraps, 3 further wraps for the re-pointed claims; `tests/test_witness_census.py` PINNED_CITED_IDS moved in the same commit (cited==pinned is asserted exactly) | build 0 errors · validate **233 passed** · manifest ✓ 50 · csl ✓ 178/0 · verify:lean 18248 jobs · tsc clean · slow suite 13 passed |
| **03-crystalline-worldsheet** | `31cea64` (local) | 16 of 20 label-id N marks migrated to `\witness[\testref{test_...}]{N}` with per-mark claim↔test verification (the two-id appendix mark gained two testrefs); `\providecommand{\testref}` added (03 never had the macro); `tests/test_witness_census.py` accepts a testref anchor as a suite node and a bare key as a label | build 0 errors (99 pp) · validate exit 0 — **verify:py 550 passed**, test:build 34/34, verify:lean 18248 jobs, csl ✓ 121/0, inventory ✓ (testrefs 0→17), manifest ✓ 50 |
| **05-kkgt** | `dd95384` + `f34deb6` (pushed) | the sibling-class fixes in its own manuscript: 9 companion dual-tags, 8.31→8.30 with its N, prose de-duplication, then the full citation audit — 7 re-points, 4 moves to where their test's figures live, 1 false mark removed, 4 bare claims witnessed, testref-set pin regenerated (114 ids) | validate **591 passed** · manifest ✓ 50 · build 0 errors |
| **01 / 04 / 06 / 07** | — | 0 testrefs, 0 marks, 0 mark-gloss passages: nothing to repair | confirmed three ways (grep, inventories, 04's own README) |

## Open items (author's call)

1. ~~**02 — suite pins the bare shape**~~ — **resolved** (`02` commit `c00555e`, pushed): per the operator's
   decision the six sites (`04-bridges:546, 549, 567, 571, 899`, `appendix:42`) were wrapped in their N tag and the
   six assertions (`test_weil_certificates.py:540/843/473/450/784`, `test_retro_sprints.py:1818`) were updated to
   the wrapped shape in the same commit — the contract is the norm, the suite follows it. Verified: fast subset
   16 passed, slow subset 2 passed, `test_retro_sprints` 59 passed, full `validate` 233 passed, `manifest ✓ 50`.
2. **03 — two blocked migrations**: `lambda5_from_curvature` (04-implications:758) and `gap_survives_transmutation`
   (:1751) keep their label ids: their tests assert other content (Λ₅=−6 stated 75 lines earlier with its own P mark;
   gap>0 finite), so migrating would claim a verification that does not exist. A test that asserts the actual claims
   (the φ-step granularity0.209; ε₀·M_PCF=π with c(n)→2) would close them.
3. **Assertion gaps in 05** (figures no test asserts): `m²=1.3e-11`, `4e-12/700 GeV/1e-21` (its false mark removed),
   `93.02`, `9.41` (docstring only), the golden-coupling no-kernel clause; plus the `1825` caveat (committed run 4×
   the printed 1e-8, documented in the test).
4. **The family audit's own caveat**: `02 04-bridges:1825` — same class as the above, report-only by instruction.

---

# Family witness-mark citation audit (read-only)

**Scope.** `02-odd-zeta`, `03-crystalline-worldsheet`, `01-hilbert-polya`, `04-mersenne-cr`,
`06-law-instrument`, `07-rep-wh` under `/mnt/media/dev/`. Read-only: no file was edited, nothing
was committed, no build or release was run. Two single pytest nodes were run read-only to confirm
an assertion (`uv run pytest tests/test_witness_census.py::test_cited_ids_match_the_pinned_set -q`
in 02 → `1 passed in 0.95s`; 03's suite could not be spawned: `error: Failed to spawn: pytest`).

**Method.** Census over *tracked* `*.tex` (`git ls-files '*.tex'`), skipping lines whose first
non-space character is `%`. Every `\witness[...]{...}` span is parsed with balanced-bracket
scanning over the whole file (comment lines masked so line numbers stay exact), then every
`\testref{...}` is classified:

* **(a)** position falls inside the optional argument of a `\witness[...]` span → 64
* **(b)** the text immediately before the citation ends `}` + `(`, i.e. `\witness[...]{P} (\testref{...})`
  → **0** (regex `\}\s*\(\s*$` over the full masked text, including multi-line; also
  `\witness[...]{PN}\s*\(` → only two hits, both `\witness{P} (\cref{...})` / `(Kronecker's density…)`
  at `03-mechanisms.tex:2078` and `04-bridges.tex:841`, neither a testref)
* **(c)** otherwise → **55**

**Total 119** citations = the baseline, and equals the family's own generated inventory
(`02-odd-zeta/docs/generated/witness-inventory.md:35` — `` `\testref` | 119 ``). One further
`\testref` string exists in `main.tex:254` as the macro *definition* (`\providecommand{\testref}`)
and four sit on `%` comment lines; both are excluded by the family's own counting rule.

**Verdict keys.** `MATCH` = the cited test asserts the numbers/content adjacent to the citation.
`MISFILED` = the adjacent claim's numbers are asserted by a *different* test (named).
`UNMARKED` = the claim's sentence carries no `\witness` mark at all (contract §6.1: "the set of
evidence marks is **`P` and `N`, with `\testref` as the test anchor — nothing else**"; §6.5 rule 4
requires a prose testref to sit in the prose *of the sentence that carries the tag*).
`COMPANION-WITHOUT-N` = the sentence does carry a mark, but only a **P** mark, so a numerical
check is riding next to a Lean mark with no `N` beside it.

---

## 1. `02-odd-zeta`

### 1.1 Span census

| class | count | where |
|---|--:|---|
| (a) inside `\witness[...]` | 64 | folded ids, all `\witness[\testref{...}]{N}`-style or `\witnessblock[...]` args |
| (b) tag immediately followed by `(\testref{...})` | **0** | none exists |
| (c) bare, no tag on the citation itself | **55** | 13 prose in `03-mechanisms.tex`, 27 in `04-bridges.tex`, 15 in `appendix.tex` |
| **total** | **119** | 84 distinct ids |

Sub-class of the 55: **9** sit in a sentence that carries a mark (all of them **P** marks — see
§1.3), **46** sit in a sentence with no mark at all, of which **15** are rows of the appendix
status ledger (the ids column carries the `\testref` instead of a tag).

Cross-check: `docs/generated/witness-inventory.md:21` — `` `\witness[\testref{…}]{N}` marks | 51 ``
and `:35` `` `\testref` | 119 ``; `:36` `` `\witness` | 446 ``, `:37` `` `\witnessblock` | 34 ``.

### 1.2 Class (b): every companion testref with file:line

**None.** There is no site of the form `\witness[...]{P} (\testref{...})` anywhere in the tracked
manuscript. The nearest shapes actually present, recorded here so the emptiness is checkable:

| file:line | shape |
|---|---|
| `src/chapters/03-mechanisms.tex:2175-2176` | `(\witness[F1OZ.fourier\_projection]{P}; the two forms agree … 40 digits, \testref{…})` — tag and testref share one parenthetical, testref bare |
| `src/chapters/04-bridges.tex:917` | `(\witness[…]{P}; \witness[\testref{test\_fejer\_window\_is\_pinned}]{N})` — both folded |
| `src/chapters/04-bridges.tex:1136` | `(\witness[…]{P}; the measurements \witness[\testref{…}]{N})` — both folded |

### 1.3 Class (c): all 55 bare citations, file:line, verdict

| # | file:line | cited test | verdict | evidence (claim ↔ test) | mark in the claim's sentence |
|--:|---|---|---|---|---|
| 1 | `src/chapters/03-mechanisms.tex:1371` | `test_cyclotomic_clock_scope_matches_the_manuscript` | **MISFILED** | claim immediately left: “(vi) up to $N=10^6$ to $3.6\cdot10^{-12}$”; test asserts `$1\,355\,192$ pairs, $752$ of the $2260$ primes` (docstring ``03-mechanisms:1398-1399``, the **(ii)** clause). Fits instead: `test_clock_mertens_identity_holds_to_the_manuscript_order` (`tests/test_v_layer_claims.py:446`, docstring “(vi) at $N=10^6$ to $3.6\cdot10^{-12}$”) — **not cited anywhere in the manuscript** | none |
| 2 | `src/chapters/03-mechanisms.tex:1373` | `test_retro69_clock_mass_over_its_main_term_matches_the_manuscript` | MATCH | claim “ratio to the main term is $1.0038$, $1.0018$, $1.0008$ and $1.0006$ at $N=100,500,1000,2000$”; test parses those 8 figures and asserts each at half a last digit | none |
| 3 | `src/chapters/03-mechanisms.tex:1459` | `test_retro119_counts_of_primes_meeting_the_condition_match_the_manuscript` | MATCH | claim “$185$ split and $197$ inert, $42$ and $52$ of them have $e_p$ prime to $3$”; test asserts the four tallies over $7\le p<6000$ | P only: `\witness[ClockThree…]{P}` (1455) + two `\witnessblock[…]{P}` |
| 4 | `src/chapters/03-mechanisms.tex:1496` | `test_retro94_clock_mass_fractions_stay_inside_the_stated_ranges` | MATCH | claim “inert primes carry between $0.066$ and $0.084$ … kernel between $0.47$ and $0.56$”; test asserts all four edges and $n_{max}=420$ | P only: `\witness[FibresByLevel…]{P}`, `\witness[StepsOfTheText…]{P}` |
| 5 | `src/chapters/03-mechanisms.tex:1584` | `test_retro78_ideal_count_and_class_frequencies_match_the_manuscript` | MATCH | claim “$39\,234$ prime ideals … frequencies $0.2003$, $0.3999$, $0.3999$ … unambiguous at every one”; test asserts all four | P only (inside `\witnessblock[…]{P}{…}` text) |
| 6 | `src/chapters/03-mechanisms.tex:1631` | `test_clock_index_hyperbola_holds_for_all_seven_primes` | **MISFILED** | claim immediately left: “the primes of index above $X^{3/4}$ have mass $0$ at $X=10^6$, against the bound $1.00\sqrt X$”; test asserts `$78\,495$ primes` + range + hyperbola only (docstring ``03-mechanisms:1671``). Fits instead: `test_tower_bound_covers_the_large_index_mass` (`tests/test_v_layer_claims.py:534`, docstring “mass $0$ above $X^{3/4}$, bound $1.00\sqrt X$”) — **uncited** | none |
| 7 | `src/chapters/03-mechanisms.tex:2153` | `test_even_l_values_match_bernoulli_formula` | MATCH | claim “the formula agreeing with the Hurwitz sums at the points $a/5$ to $40$ digits”; test asserts formula vs `l_chi5(2k)` at $10^{-44}$, $k=1..4$ | P only: `\witness[F1CW.even\_zeta\_bernoulli]{P}`, `\witness[F1CW.bernoulli\_eval\_rational]{P}` (adjacent rationals $4/5,-8,804/5,-5776$ are asserted by `test_generalized_bernoulli_numbers_equal_rationals`, cited only at `appendix.tex:190`) |
| 8 | `src/chapters/03-mechanisms.tex:2176` | `test_oz_carried_polylog_forms_match_the_hurwitz_sums` | MATCH | claim “the two forms agree with the Hurwitz sums at $s=1,3,5$ to $40$ digits”; test parses those points/digits and recomputes | P only (`\witness[F1OZ.fourier\_projection]{P}` in the same parenthetical) |
| 9 | `src/chapters/03-mechanisms.tex:2209` | `test_oz_carried_period_and_odd_character_values` | MATCH | claim “$L(3,\chi_4)=\pi^3/32$ and $L(3,\chi_4\chi_5)=3\pi^3/(40\sqrt5)$”; test parses denominators 32 and 40 and recomputes both | none |
| 10 | `src/chapters/03-mechanisms.tex:2437` | `test_oz_carried_pentagon_zeta_three_example` | MATCH | claim “$\zeta_K(3)=1.027548\ldots$, $L(3,\chi)=0.85482\ldots$, ratio $\zeta(3)=1.2020569\ldots$”; test asserts all three | none |
| 11 | `src/chapters/03-mechanisms.tex:3420` | `test_retro109_wall_law_holds_for_every_prime_below_the_stated_bound` | MATCH | claim “Wall's law … by `\testref{…}` for the primes below $400$”; test *parses that very sentence* for the bound and loops $p<400$ | P only (`\witnessblock[…]{P}{…}`) |
| 12 | `src/chapters/03-mechanisms.tex:3471` | `test_retro104_the_deck_step_conjugates_colour_and_orientation` | MATCH | claim “(iv) also `\testref{…}`” (prop:level-operators (iv)); test asserts $DCD^{-1}=\zeta_3^{\pm1}C$ and $DWD^{-1}=-W$ | P only (`\witnessblock[…]{P}{…}`) |
| 13 | `src/chapters/03-mechanisms.tex:3517` | `test_retro105_commutants_have_the_dimensions_the_manuscript_states` | MATCH | claim “the commutants of (i) and the doublets of (ii)”; test asserts commutant$(D)$ is 6-dimensional and commutant$(D,Y)$ is 1 | P only (`\witnessblock[…]{P}{…}`) |
| 14 | `src/chapters/04-bridges.tex:171` | `test_retro105_the_two_factors_have_the_counts_and_spacings_of_the_manuscript` | MATCH | claim “neither $L(s,\chi)$ nor $\zeta$ shows a sector, a doublet, or the multiplicity six”; test asserts the antecedent data of the same paragraph: $240$/$156$ zeros below height $330$, no spacing below $0.1$, smallest $0.231$/$0.372$ | none |
| 15 | `src/chapters/04-bridges.tex:376` | `test_verify_weil_chi5_normalisation_agrees_to_ten_minus_18` | MATCH | claim “$40$ zeros of height $\le80$ (first $\gamma=6.6484533447$) … both sides agree to $10^{-18}$”; test asserts count, height, first ordinate and residual $<10^{-18}$ | none |
| 16 | `src/chapters/04-bridges.tex:426` | `test_weil_window_chi5_threshold_and_floor` | MATCH | claim “$0.097$ at $L=1$, $5.3\cdot10^{-3}$ at $1.4$, $\sim10^{-6}$ at $2$”; test asserts all three | none *in this sentence* — but the **same test** is already folded in `\witness[\testref{…}]{N}` at line **420** of the same proposition → duplicate citation |
| 17 | `src/chapters/04-bridges.tex:448` | `test_weil_window_rigorous_check_constants` | MATCH | claim “At $L=\log2$, $m=0.0841$”; test asserts it (plus $\kappa$, $L^*$) | P only: `\witness[F1V2…]{P}`, `\witness[digamma\_half\_is\_negative]{P}` |
| 18 | `src/chapters/04-bridges.tex:488` | `test_verify_iv_replays_the_certificate_in_interval_arithmetic` | MATCH | claim “replay `\testref{…}`” after “certificate `weil_certificates/cert_L1.0.json`”; test replays in interval arithmetic, asserts the floor $0.0445$ equals `thm:second-window`'s | **no mark in this sentence**; the `N` tag of thm:second-window (`\witness[\testref{test\_certificate\_json…}]{N}`) sits in the *previous* sentence — rule 4 asks for the same sentence |
| 19 | `src/chapters/04-bridges.tex:546` | `test_rig_w_bounds_the_archimedean_weight_below` | MATCH | claim “$W$ is never evaluated by a library routine, only bounded below”; test asserts lower bound $\le$ exact at 6 radii, monotone, and *asserts the manuscript prints this very `\testref`* | none (remark `rmk:rigour` carries no tag at all) |
| 20 | `src/chapters/04-bridges.tex:549` | `test_verify_iv_replays_the_certificate_in_interval_arithmetic` | MATCH | claim “replayed in interval arithmetic … which gives $0.0445$”; test asserts floor $0.0445$, minimum, tail, $M$ | none |
| 21 | `src/chapters/04-bridges.tex:549` | `test_operator_replay_validates_the_three_window_margins` | MATCH | claim “margins are $0.0261$, $0.0077$, $0.0027$ at $L=1.1,1.2,1.3$”; test asserts all three positive and $\ge$ the printed figures | none |
| 22 | `src/chapters/04-bridges.tex:567` | `test_cert_lp_flipped_frobenius_sign_gives_negative_optimum` | MATCH | claim “the same linear programme has optimum $-0.573$”; test flips the sign and asserts optimum $<0$ at the printed figure, and asserts the citation id equals itself | none |
| 23 | `src/chapters/04-bridges.tex:571` | `test_cert_lp_reaches_l_one_point_zero_eight_with_margin` | MATCH | claim “reaches $L=1.08$ (margin $0.013$)”; test recomputes the margin at the parsed $L$ and asserts the printed figure | none |
| 24 | `src/chapters/04-bridges.tex:595` | `test_weil_window_chi5_threshold_and_floor` | MATCH | claim “$\lambda_{\min}\approx0.097$ at $L=1$”; test asserts `assert_half_last_digit(at_one, floor)` | none |
| 25 | `src/chapters/04-bridges.tex:595` | `test_zero_side_reproduces_the_l_one_floor` | MATCH | claim “confirmed from the zero side”; test computes the zero-side floor and reconciles it with the printed $0.097$ (comment: 0.09799 vs 0.09718, 1.0%) | none |
| 26 | `src/chapters/04-bridges.tex:899` | `test_retro99_the_off_line_zeros_are_where_the_manuscript_places_them` | MATCH | claim “zeros off the line, at $0.8085+85.699i$ and $0.6508+114.163i$”; test roots the series at those seeds and asserts both coordinates | none |
| 27 | `src/chapters/04-bridges.tex:901` | `test_dh_logderiv_leaves_130_coefficients_off_the_prime_powers` | MATCH | claim “$130$ of the coefficients with $n\le400$ fall outside them, the first at $n=6$”; test asserts count and first index, plus $\chi_5$ side empty | none |
| 28 | `src/chapters/04-bridges.tex:1071` | `test_retro101_index_is_zero_up_to_the_stated_window_and_one_each_from_the_next` | MATCH | claim “index $0$ up to window $2$ and one even and one odd … from window $3$ … with the second orbit, two of each”; test asserts the $0$/split pattern and the no-orbit control (the *second* orbit's “two of each” is not separately asserted) | none |
| 29 | `src/chapters/04-bridges.tex:1071` | `test_retro93_the_index_is_zero_or_two_and_never_one` | MATCH | claim “the index is $0$ or $2$ on every window tried, never $1$”; test asserts all three conditions over 6 windows × 3 offsets | none |
| 30 | `src/chapters/04-bridges.tex:1158` | `test_arch_window_crossings_are_pinned` | MATCH | claim “negative from support length $0.453$ … up to support length $1.647$, beyond the prime-free range $[0,\log4]$ … basis of $30$ Legendre polynomials … $24$ to $80$”; test asserts $0.453$, $1.647$, the bracket and the declared basis sentence | none |
| 31 | `src/chapters/04-bridges.tex:1306` | `test_vertex_model_tracks_the_index_tail_within_eight_percent` | MATCH | claim “to within $8\%$ for $3\le j\le1000$”; test asserts `worst <= 0.08`. Placement: the citation sits at the sentence end, two claims away from its figure | none (the sentence-end list also omits the layer densities $0.1237/0.1666$ vs $0.1243/0.1667$ in between, which `test_layer_densities_match_the_manuscript_figures` (`tests/test_v_layer_claims.py:616`) asserts — **uncited**) |
| 32 | `src/chapters/04-bridges.tex:1307` | `test_layer_family_identities_hold_to_the_manuscript_precision` | MATCH | claim “in the sums up to $10^9$, to $2\cdot10^{-10}$ and $6\cdot10^{-12}$”; test parses both figures and the sum range and asserts | none |
| 33 | `src/chapters/04-bridges.tex:1465` | `test_layer_fluctuations_cover_the_twenty_declared_layers` | **MISFILED** | claim immediately left: “mean exponent $0.520$ (range $0.42$--$0.59$)”; cited test asserts only `twenty layers 2..60` (its own docstring: “the twenty layers $2\le i\le60$ measured”). Fits instead: `test_layer_fluctuation_exponent_matches_the_manuscript` (`tests/test_v_layer_claims.py:715`, docstring “mean exponent $0.520$ (range $0.42$--$0.59$)”) and `test_layer_fluctuations_show_no_systematic_term` (`:705`) — **both uncited** | none |
| 34 | `src/chapters/04-bridges.tex:1488` | `test_retro67_a_single_ideal_changes_sign_at_the_stated_fraction_of_the_manuscript` | MATCH | claim “negative below $\log N\approx0.38\,L$ and positive above, whatever its level”; test scans for exactly one crossing and asserts the printed fraction | none (the P tag of the same remark is on the *next* line, 1489) |
| 35 | `src/chapters/04-bridges.tex:1698` | `test_retro81_the_index_identity_holds_at_the_primes` | MATCH | claim “the whole statement against the diagonalisation”; test asserts $m=(p-\chi_5(p))/e$ and $p=e\,m+\chi_5(p)$ at six primes. Note: the first clause of the same list, “the restriction count for the $300$ primes $7\le p<2000$”, has **no** test in `tests/` | none |
| 36 | `src/chapters/04-bridges.tex:1698` | `test_retro87_every_step_of_the_chain_holds_up_to_the_stated_k` | MATCH | claim “the Fourier step for $k\le7$”; test parses the bound and asserts every chain step for $K\le k_{max}$ | none |
| 37 | `src/chapters/04-bridges.tex:1719` | `test_retro88_at_split_primes_the_operator_is_scaling_and_zero_is_the_extra_state` | MATCH | claim “$U$ is the scaling … by $a=\golden^2$, and the extra state is the delta at the fixed point $0$”; test asserts both | none |
| 38 | `src/chapters/04-bridges.tex:1724` | `test_retro89_the_glued_trace_is_the_product_of_the_local_traces` | MATCH | claim “the trace of $U_N^{\,n}$ is the product of the local traces”; test asserts equality for every $n<$ period, odd $N$ | none |
| 39 | `src/chapters/04-bridges.tex:1896` | `test_retro102_growth_rate_is_the_real_part_of_the_first_off_line_zero` | MATCH | claim “grows like $7^{0.326k}$, against the real part $0.8085$ … $k\le60$”; test parses all four figures and fits the slope | none |
| 40 | `src/chapters/appendix.tex:41` | `test_verify_iv_replays_the_certificate_in_interval_arithmetic` | MATCH | ledger row “Window $L\le1$, $Q\ge0.0445\|f\|^2$ … supersedes the double-precision $0.0431$”; test asserts the $0.0445$ floor | **ledger row, no tag** (ids column carries the testref) |
| 41 | `src/chapters/appendix.tex:42` | `test_operator_replay_validates_the_three_window_margins` | MATCH | row “margins $0.0261$, $0.0077$, $0.0027$”; test asserts all three | ledger row, no tag |
| 42 | `src/chapters/appendix.tex:46` | `test_fermat_quintic_point_counts_are_pinned` | MATCH | row “$p+1+\sum J$, all $|J|=\sqrt p$, $p\le71$”; test asserts $p\in\{11,31,41,61,71\}$, counts and modulus | ledger row, no tag |
| 43 | `src/chapters/appendix.tex:93` | `test_weil_window_chi5_threshold_and_floor` | MATCH | row “Archimedean alone up to $L=0.9251$; with $\chi_5(2)=+1$ it fails from $L\approx0.9$”; test asserts both (and cross-checks `appendix:93` against `04-bridges:428`) | ledger row, no tag |
| 44 | `src/chapters/appendix.tex:96` | `test_envelope_inverts_the_forty_declared_zeros` | MATCH | row “$\gamma_n=E^{-1}(n-S(\gamma_n))$, 40 zeros”; test asserts 40 tokens, height and residual $<10^{-20}$ | ledger row, no tag |
| 45 | `src/chapters/appendix.tex:96` | `test_tstar_agrees_with_the_zeta_zero_ordinates` | MATCH (topic) | row topic “Envelope and fluctuation”; test asserts the $T^*$ agreement figure ($4.9$ mean spacings, `04-bridges:1235`) rather than the cell's own formula — the cell's formula is covered by #44 | ledger row, no tag |
| 46 | `src/chapters/appendix.tex:123` | `test_retro99_the_off_line_zeros_are_where_the_manuscript_places_them` | MATCH | row “Davenport--Heilbronn as a test of routes … New (`ssec:two-sides`)”; test asserts the two off-line zeros of that section | ledger row, no tag |
| 47 | `src/chapters/appendix.tex:123` | `test_dh_logderiv_leaves_130_coefficients_off_the_prime_powers` | MATCH | same row; test asserts the 130 coefficients / first at $n=6$ | ledger row, no tag |
| 48 | `src/chapters/appendix.tex:126` | `test_retro105_antiunitary_symmetry_forces_doublets` | MATCH | row “What a symmetry shows in a spectrum; the spacings of the zeros”; test asserts Kramers doublets ($T^2=-1$, even multiplicities, no fixed ray). The “spacings” half is asserted by `test_retro105_the_two_factors_have_the_counts_and_spacings_of_the_manuscript`, **not cited in this row** | ledger row, no tag |
| 49 | `src/chapters/appendix.tex:175` | `test_retro78_ideal_count_and_class_frequencies_match_the_manuscript` | MATCH | row “The golden ratio names the fifth roots of unity” (`prop:phi-names-mu5`); test asserts the $\mu_5$ identification over the $39\,234$ ideals (unambiguous at every one) | ledger row, no tag |
| 50 | `src/chapters/appendix.tex:190` | `test_generalized_bernoulli_numbers_equal_rationals` | MATCH | row “Generalised Bernoulli values $B_{2k,\chi}$, $k\le4$”; test asserts the four reference rationals at $10^{-44}$ | ledger row, no tag |
| 51 | `src/chapters/appendix.tex:192` | `test_oz_carried_polylog_forms_match_the_hurwitz_sums` | MATCH | row “Polylogarithmic form; distances on the circle; the conditional on algebraicity”; test asserts the two forms at $s=1,3,5$ to 40 digits | ledger row, no tag |
| 52 | `src/chapters/appendix.tex:194` | `test_oz_carried_period_and_odd_character_values` | MATCH | row “$T_K=5L(1,\chi)L(1,\chi_4\chi)$”; test asserts the period identity and the two odd values | ledger row, no tag |
| 53 | `src/chapters/appendix.tex:197` | `test_oz_carried_pentagon_zeta_three_example` | MATCH | row “Local factors at $s=3$; $\zeta_K(3)$ and $L(3,\chi)$”; test asserts the three printed figures | ledger row, no tag |
| 54 | `src/chapters/appendix.tex:251` | `test_weil_window_chi5_threshold_and_floor` | MATCH | row “The prime side split by the Frobenius, and the numerics of the bound” (`rmk:saturation`); the test supplies the window numerics ($L_c$, floors). 5th citation of this id | ledger row, no tag |
| 55 | `src/chapters/appendix.tex:263` | `test_retro67_a_single_ideal_changes_sign_at_the_stated_fraction_of_the_manuscript` | MATCH | row “The prime side in a window, given by the clock” (`rmk:closure-window`); test asserts the single sign change at the printed fraction | ledger row, no tag |

**Totals for the 55: 3 MISFILED, 9 COMPANION-WITHOUT-N (rows 3,4,5,7,8,11,12,13,17), 43 UNMARKED
(46 minus the 3 misfiled; 15 of them ledger rows). Zero carry an `N` tag.**

### 1.4 Spot-check of 25 class-(a) citations (seed 20261208)

| # | file:line | cited test | verdict | evidence |
|--:|---|---|---|---|
| 1 | `src/chapters/03-mechanisms.tex:93` | `test_two_cos_pi_over_five_equals_phi` | MATCH | claim “$2\cos(\pi/5)=\golden$”; test `assert_close(2*cos(pi/5), PHI)` |
| 2 | `src/chapters/03-mechanisms.tex:2403` | `test_zeta_table_values_s2_to_s13` | MATCH | claim “numerical entries are verified at 50-digit precision … recomputed here”; test recomputes all 12 rows, half-last-digit |
| 3 | `src/chapters/04-bridges.tex:488` | `test_certificate_json_declares_the_manuscript_pairs_and_lipschitz` | **MISFILED** | tag sits on “$Q(f)\ge0.0445\,\|f\|^2$”; test asserts **$41$ rational pairs, $\lambda_i\in[1,16]$, $M_T=11.0$** (docstring ``04-bridges:506-511``). Fits the $0.0445$ floor: `test_verify_iv_replays_the_certificate_in_interval_arithmetic` (`tests/test_weil_certificates.py:809`), which is already cited two clauses later in the same sentence |
| 4 | `src/chapters/04-bridges.tex:848` | `test_fluctuation_law_is_the_same_everywhere` | MATCH | claim “sd $\approx0.62$, skew $\approx-0.33$, kurt $\approx-0.55$, KS $p$ between $0.14$ and $0.69$”; test asserts all five against `testGeom.txt` |
| 5 | `src/chapters/04-bridges.tex:893` | `test_additive_side_statistics_are_pinned` | MATCH | claim “the product stays $\ge1$ only down to $\sigma\approx0.9$” + “measured $\le1.23\sqrt y$ up to $3\cdot10^7$”; test asserts both |
| 6 | `src/chapters/04-bridges.tex:917` | `test_fejer_window_is_pinned` | MATCH | claim “its limit is forced, $-\kappa-c_2-c_3=-0.0802$”; test asserts $-0.0802$ and the identity |
| 7 | `src/chapters/04-bridges.tex:942` | `test_orbit_balance_is_pinned` | MATCH | claim “$-1787.59$, $+1796.72$, $-3.29$, $-5.83$, leaving $Z=0.0113$: … cancel to $0.5\%$”; test asserts all six |
| 8 | `src/chapters/04-bridges.tex:950` | `test_orbit_balance_is_pinned` | MATCH | claim “falls from $0.398$ ($2L=6$) to $0.118$ ($2L=18$), with every part positive”; test asserts both sums and the positivity record |
| 9 | `src/chapters/04-bridges.tex:985` | `test_castelnuovo_matches_manuscript_claim` | MATCH | claim “below $1.27$, $1.28$ and $2.22$ … at most $0.79\sqrt x$”; test asserts all four |
| 10 | `src/chapters/04-bridges.tex:1042` | `test_regulator_form_of_bridge_equals_l_one_form` (tag also carries `test_mersenne_bridge_phi_lambda_log_two`, `test_mersenne_bridge_s_bh_is_log_two`) | **MISFILED** | claim immediately left: “the translation by $\log7$ scales its two members by $1.2148$ and $0.8232$, with product $1$”; the three cited tests assert $\phi^{\lambda_{\log}}=2$, $S_{BH}/k_B=\log2$, $\lambda_{\log}R=\lambda_{\log}(\sqrt5/2)L(1,\chi_5)$ — **none** touches $1.2148/0.8232/1$. Fits: `test_bridge_log_seven_scales_the_members_as_the_manuscript_says` (`tests/test_bridge_boosts.py:160`, docstring “$1.2148$ and $0.8232$, product $1$ (a boost)”) — **uncited** |
| 11 | `src/chapters/04-bridges.tex:1136` | `test_field_signature_is_pinned` | MATCH | claim “each orbit type carries half of it (ratio $0.4994$)” + “the measurements”; test asserts one negative eigenvalue, nonnegative total, $J=8..24$, and reconciles the printed ratio within $5\cdot10^{-4}$ |
| 12 | `src/chapters/04-bridges.tex:1183` | `test_rigorous_chain_reproduces_the_manuscript_table` | MATCH | own-line tag placed directly **after** the golden-field table (table ends 1180); test asserts the Ritz and lower-bound columns of the five windows |
| 13 | `src/chapters/04-bridges.tex:1183` | `test_rho_interval_maxima_cover_the_manuscript_bounds` | MATCH | same tag; test asserts the $\varrho$ column lies under the certified maximum within $0.01$ |
| 14 | `src/chapters/04-bridges.tex:1227` | `test_corrected_operator_matches_manuscript_claim` | MATCH | claim “it is $0.21$ spacings ($n\le1000$; the median is $0.19$)”; test reconciles both |
| 15 | `src/chapters/04-bridges.tex:1227` | `test_corrected_operator_golden_values` | MATCH | same tag; test pins the committed run's $0.212$/$0.186$ that round to the printed figures |
| 16 | `src/chapters/04-bridges.tex:1286` | `test_pythagoras_inequality_holds_at_every_measured_scale` | MATCH | claim “$\Sigma(X)^2<\mathcal E(X)$ at every scale measured”; test asserts worst ratio $<1$ over the six scales |
| 17 | `src/chapters/04-bridges.tex:1290` | `test_residual_scales_are_pinned` | MATCH | claim “$\nu$ is $0.500$ and $0.5065$, within $\pm0.01$; $\delta=0.004\pm0.03$; … $31\%$ and $48\%$”; test asserts every figure and band |
| 18 | `src/chapters/04-bridges.tex:1610` | `test_law_resolution_golden_values` | MATCH | claim “$0.194$ at $\delta=10^{-2}$, $0.170$, $0.089$, $0.041$ and $0.025$, against $0.20$ … and $0.021$ prime by prime”; test asserts all seven |
| 19 | `src/chapters/04-bridges.tex:1617` | `test_law_resolution_golden_values` (tag also carries `test_law_resolution_matches_manuscript_claim`) | **MISFILED** | claim immediately left: “removing any one of the eight worsens the error”; both cited tests assert only the five fixed-window medians. Fits: `test_classes_test_removing_any_class_worsens_the_error` (`tests/test_closures_and_sweeps.py:258`, docstring “`04-bridges:1641` — removing any one of the eight worsens the error”) — **uncited**; that test even asserts the manuscript sentence carries `\witness[\testref{test\_law\_resolution\_golden\_values…` |
| 20 | `src/chapters/04-bridges.tex:1762` | `test_euler_link_second_term_is_pinned` | MATCH | claim “the second term is $-2.5\cdot10^{-4}$ at $e=13$ and $-9.7\cdot10^{-10}$ at $e=31$”; test asserts both to the printed precision |
| 21 | `src/chapters/04-bridges.tex:1825` | `test_zeroside_orbit_agrees_with_the_zeros` | MATCH (caveat) | claim “agree to $10^{-8}$ for $k=0,\dots,12$; the zeros above $500$ can contribute at most $9.6\cdot10^{-7}$”; test asserts the tail and pins the article's $10^{-8}$ record — **its own NOTE says the committed run's worst difference is $4.1\cdot10^{-8}$, four times the printed $10^{-8}$**, and the test records both rather than hiding the gap |
| 22 | `src/chapters/04-bridges.tex:1831` | `test_circle_and_detect_matches_manuscript_claim` (tag also carries `test_circle_and_detect_golden_values`) | **MISFILED** | claim immediately left: “$\max\|t_k\|/t_0$ between $0.929$ ($\zeta$) and $0.986$ ($\psi_5,\psi_5^3$), and every Toeplitz matrix is positive definite, with smallest eigenvalue at least $1.27\cdot10^{-4}\,t_0$”; neither cited id asserts any of $0.929/0.986/1.27\cdot10^{-4}$ (they assert the Fejér minima and the detection thresholds). Fits: `test_sweep_bound_holds_on_every_orbit_value` (`tests/test_closures_and_sweeps.py:1051`, docstring “$2208$ values, $\max\|t_k\|/t_0$ in $[0.929,0.986]$, eigenvalue $\ge1.27\cdot10^{-4}t_0$”) — **uncited** |
| 23 | `src/chapters/04-bridges.tex:1833` | `test_circle_and_detect_golden_values` | MATCH (tag-level) | claim “minima from $1.2\cdot10^{-4}$ ($\zeta$) to $0.032$ ($\chi_{20}$)” — asserted by the tag-mate `test_circle_and_detect_matches_manuscript_claim`, not by the sampled id (which pins $0.1010/0.3840$ and $0.001/0.009/0.022/0.028$). The two-id tag as a whole covers the claim |
| 24 | `src/chapters/04-bridges.tex:1851` | `test_circle_and_detect_matches_manuscript_claim` | MATCH | claim “the thresholds fall to $0.001$, $0.009$, $0.022$ and $0.028$ at $\gamma=30,100,200,300$”; test asserts all four |
| 25 | `src/chapters/05-categorical.tex:593` | `test_fermat_quintic_point_counts_are_pinned` | MATCH | claim “For $p=11,31,41,61,71$ the projective points … number exactly $p+1+\sum J$ … all twelve sums have modulus $\sqrt p$”; test asserts counts, identity and modulus |

**Spot-check totals: 4 MISFILED, 21 MATCH.** All 25 resolve to a real test
(`grep -rn 'def <id>' tests/` — 84/84 distinct ids in the whole census resolve; verified:
`test_cited_ids_match_the_pinned_set` → *1 passed*).

### 1.5 Repeated citations (duplication candidates)

| id | times | sites |
|---|--:|---|
| `test_weil_window_chi5_threshold_and_floor` | 5 | `04-bridges.tex:420` (folded `N`), `:426`, `:595`, `appendix.tex:93`, `appendix.tex:251` |
| `test_verify_iv_replays_the_certificate_in_interval_arithmetic` | 3 | `04-bridges.tex:488`, `:549`, `appendix.tex:41` |
| `test_operator_replay_validates_the_three_window_margins` | 3 | `04-bridges.tex:549`, `appendix.tex:42` (+ folded at `04-bridges.tex:522` per its own assertion) |
| 6 further ids | 3 each | `test_fluctuation_law…`, `test_additive_side…`, `test_orbit_balance…`, `test_circle_and_detect_golden_values`, `test_circle_and_detect_matches…`, `test_fejer_window…` |

---

## 2. `03-crystalline-worldsheet`

### 2.1 `\testref` count

**0 (zero) real `\testref` citations.** The only occurrence of the string in tracked `*.tex` is a
comment: `main.tex:192` — `% §6.4: a \testref, or raw names with \_ or ',', anything else an error) is`.
The generated inventory agrees: `docs/generated/witness-inventory.md:35` — `` `\testref` | 0 ``,
`:21` — `` `\witness[\testref{…}]{N}` marks | 0 ``.

Marks: `\witness[...]` **223** (203 `P` + 20 `N`), inventory `:36` `` `\witness` | 224 ``;
`:13-18` own-line P 132 / own-line N 3 / inline P 70 / inline N 17; `:23` “Ids carried by `N` marks:
**21 ids over 19 distinct**”.

### 2.2 The 20 `\witness[...]{N}` marks

**None of the 20 carries a `\testref`.** Every id is a bare snake_case string (a document
`\label`), not a test node id: `grep -rn 'def <id>' tests/` returns nothing for all 20. Each of the
18 named ids *is* referenced by name inside `tests/` (docstrings — `tests/README.md:56`
“Docstrings name the manuscript tag they back”), and each is a real `\label` of the manuscript
(03's own census rule, `tests/test_witness_census.py:11-14`: “KEY is a real `\label` … at least one
test in this suite refers to KEY”).

| # | file:line | id | names a test in `tests/`? | grep evidence |
|--:|---|---|---|---|
| 1 | `src/chapters/01-introduction.tex:302` | `...` | **no** (gloss mark, `\witness[...]{N}`) | n/a — this is the mark-explaining passage |
| 2 | `src/chapters/02-methods.tex:174` | `phi\_sq\_identity` | **no** as a test id; yes as a docstring key | `tests/test_core_identities.py:25`; `\label` at `01-introduction.tex:318` |
| 3 | `src/chapters/02-methods.tex:376` | `certainty\_product` | no / key yes | `tests/test_core_identities.py:52` |
| 4 | `src/chapters/02-methods.tex:747` | `basel\_zeta\_two` | no / key yes | `tests/test_arithmetic.py:210`; `\label` `02-methods.tex:736` |
| 5 | `src/chapters/02-methods.tex:1394` | `repulsion\_modulus\_is\_one` | no / key yes | `tests/test_spectral.py:275` |
| 6 | `src/chapters/03-derivations.tex:205` | `tower\_mode\_count` | no / key yes | `tests/test_gauge.py:17`, `tests/test_tower.py:4`; `\label` `03-derivations.tex:202` |
| 7 | `src/chapters/03-derivations.tex:220` | `fibonacci\_minimality` | no / key yes | `tests/test_tower.py:24` |
| 8 | `src/chapters/03-derivations.tex:565` | `swampland\_log\_derivative` | no / key yes | `tests/test_observer.py:104` |
| 9 | `src/chapters/03-derivations.tex:566` | `null\_contraction\_vanishes` | no / key yes | `tests/test_observer.py:166` |
| 10 | `src/chapters/04-implications.tex:326` | `certainty\_product` | no / key yes | `tests/test_core_identities.py:52` (2nd cite) |
| 11 | `src/chapters/04-implications.tex:498` | `shell\_tension\_from\_mode\_count` | no / key yes | `tests/test_gravity.py:272` |
| 12 | `src/chapters/04-implications.tex:589` | `entropy\_max\_at\_half` | no / key yes | `tests/test_arithmetic.py:235` |
| 13 | `src/chapters/04-implications.tex:675` | `landauer\_energy\_per\_bit` | no / key yes | `tests/test_observer.py:152` |
| 14 | `src/chapters/04-implications.tex:758` | `lambda5\_from\_curvature` | no / key yes | `tests/test_gravity.py:44` |
| 15 | `src/chapters/04-implications.tex:1053` | `golden\_growth\_per\_level` | no / key yes | `tests/test_tower.py:40` |
| 16 | `src/chapters/04-implications.tex:1571` | `veneziano\_regge\_euler` | no / key yes | `tests/test_places.py:118` |
| 17 | `src/chapters/04-implications.tex:1595` | `string\_tension\_positive` | no / key yes | `tests/test_transmutation.py:53` |
| 18 | `src/chapters/04-implications.tex:1751` | `gap\_survives\_transmutation` | no / key yes | `tests/test_transmutation.py:32` |
| 19 | `src/chapters/06-conclusions.tex:32` | `...` | **no** (gloss mark) | n/a |
| 20 | `src/chapters/appendix.tex:269` | `kk\_row\_sum, kk\_spectrum\_closed\_form` (2 ids) | no / key yes | `tests/test_kk.py:91`, `tests/test_kk.py:68`; `\label` `appendix.tex:247` |

**Plainly: 0 of the 20 N marks carry a `\testref`; 0 of the 20 ids is a test function name; 18 of
20 are document `\label`s greppable in `tests/`, 2 of 20 are the literal ellipsis `...` used by the
gloss.**

### 2.3 The contract rule they sit against

`03-crystalline-worldsheet/docs/witness-contract.md` (identical text at `02-odd-zeta/docs/witness-contract.md`):

> **:581-584** “The render of a legal tag is always the same shape: **the tag first, its ids
> inside the brackets** — `P[name1, name2]`, `N[test_x]`. The ids never precede the tag either, so
> a test witnessed in prose appears as `\witness{N} (\testref{test_x})`, never as
> `(\testref{test_x}) \witness{N}`.”

> **:632-637 (writing rule 4)** “**Every `\witness{N}` carries a `\testref{}`** when a test
> verifies it — either folded into the tag, `\witness[\testref{test_x}]{N}`, or, when the sentence
> already carries other witnesses, as `\testref{}` in the prose of that same sentence, after the
> tag. The set of cited tests is pinned by the census test of the repository, so a new witness is
> added there too, after checking the test really recomputes the number next to it.”

> **:446-447 (§6.1)** “The set of evidence marks is **`P` and `N`, with `\testref` as the test
> anchor — nothing else**.”

Against these, 03's 20 N marks sit with a *label* where the standard puts the *test anchor*: no
`\testref` anywhere in the manuscript, and no test id inside any N bracket. 03 does enforce the
adjacent rules — `tests/test_witness_keys.py` (citation-key rule, §6.5) and
`tests/test_witness_census.py` (KEY is a real `\label`, at least one test refers to it, no repeated
key) — but **neither enforces rule 4's `\testref`**, and 03's suite could not be executed here
(`uv run pytest` → `error: Failed to spawn: pytest`, no environment).

---

## 3. `01-hilbert-polya`, `04-mersenne-cr`, `06-law-instrument`, `07-rep-wh`

### 3.1 Counts (tracked `*.tex`, comments excluded; cross-checked against each repo's generated inventory)

| repo | tracked `.tex` files | `\testref` | `\witness` marks | inventory line |
|---|--:|--:|--:|---|
| `01-hilbert-polya` | 13 | **0** | **0** (`\witness[` 0, `\witness{` 0, `\witnessblock[` 0; only the macro *definition* `main.tex:118` and a comment `main.tex:113` mention it) | `docs/generated/witness-inventory.md:35-37` all `0` |
| `04-mersenne-cr` | 15 | **0** | **0** (definition `main.tex:126`, comment `main.tex:121`) | `:35-37` all `0` |
| `06-law-instrument` | 1 | **0** | **0** (no `\witness` string at all) | `:35-37` all `0` |
| `07-rep-wh` | 1 | **0** | **0** (no `\witness` string at all) | `:35-37` all `0` |

Confirmed three ways: `grep -rn -F '\witness[' / '\witness{' / '\witnessblock[' / '\testref{'`
→ none in all four; the generated inventories → all `0`; and for 04 the repository's own
statement `docs/README.md:32` — “**This repository renders no witness marks, so nothing of it is
applied here.**” (repeated at `docs/README.md:55`). 07's own report says the same:
`docs/reports/20261205_SCF-001_scaffold_and_gate_status.md:51` — “`\testref` / witness marks | 0 / 0
(no suite, no marks yet)”.

### 3.2 Prose passages that introduce/explain the mark system

Searched all four repositories (tracked `.tex`, comments included, case-insensitive) for:
`Evidence tags`, `names a derivation certificate`, `marks a certificate`, `verified numerically`,
`the alphabet has two marks`, `evidence marks`, plus `Verification tags`, `certificate of
derivation`, `numerical check`, `two marks`, `evidence`, `witness`, `evidence mark(s)`.

| repo | passages found | file:line |
|---|--:|---|
| `01-hilbert-polya` | **0** | — |
| `04-mersenne-cr` | **0** | — |
| `06-law-instrument` | **0** | — |
| `07-rep-wh` | **0** (one *near miss*, not a mark gloss) | `main.tex:432` — “…each claim of works 5 to 9 and its status—proved in Lean, **verified numerically**, taken from the literature, or open…” — a status ledger sentence; it names no mark, no `\witness`, no `\testref` |

**No repository among 01/04/06/07 has a mark gloss at all, so none can have a duplicated one.**
For contrast, the two repositories that do carry the system gloss it exactly once each in the
manuscript prose: `02-odd-zeta/src/chapters/01-introduction.tex:103-105` (“`\witness{P}` marks a
certificate of derivation … `\witness{N}` marks a statement verified numerically, **with the test
named in the mark** …”) — with a documented restatement at `01-introduction.tex:255`
(`tests/test_witness_coverage.py:56-59` pins both as `PROTOCOL_SITES`, “the one documented
exemption of the bare-`N` rule”) — and `03-crystalline-worldsheet/src/chapters/01-introduction.tex:302`
(“*Verification tags:* `\witness[...]{P}` a certificate of derivation … `\witness[...]{N}` a
numerical check”), restated once at `06-conclusions.tex:32` as a back-reference
(“the verification tags `\witness[...]{P}`/`\witness[...]{N}` of §`sec:intro`”), i.e. a reference,
not a second definition.

---

## PROBLEMS (ranked: misfiled > unmarked > companion-without-N > duplication)

### 1. MISFILED — the citation sits on a claim its test does not assert (7)

| severity | file:line | cited test | claim it sits on | test that actually fits (all **uncited** unless noted) |
|---|---|---|---|---|
| high | `02 src/chapters/03-mechanisms.tex:1371` | `test_cyclotomic_clock_scope_matches_the_manuscript` | “(vi) up to $N=10^6$ to $3.6\cdot10^{-12}$” | `test_clock_mertens_identity_holds_to_the_manuscript_order` (`tests/test_v_layer_claims.py:446`) |
| high | `02 src/chapters/04-bridges.tex:1042` | `test_regulator_form_of_bridge_equals_l_one_form` + 2 mersenne-bridge ids | “scales its two members by $1.2148$ and $0.8232$, with product $1$” | `test_bridge_log_seven_scales_the_members_as_the_manuscript_says` (`tests/test_bridge_boosts.py:160`) |
| high | `02 src/chapters/04-bridges.tex:1831` | `test_circle_and_detect_matches_manuscript_claim` + `…_golden_values` | “$\max\|t_k\|/t_0$ between $0.929$ and $0.986$ … eigenvalue at least $1.27\cdot10^{-4}t_0$” | `test_sweep_bound_holds_on_every_orbit_value` (`tests/test_closures_and_sweeps.py:1051`, marked `@pytest.mark.slow`) |
| high | `02 src/chapters/03-mechanisms.tex:1631` | `test_clock_index_hyperbola_holds_for_all_seven_primes` | “mass $0$ at $X=10^6$, against the bound $1.00\sqrt X$” | `test_tower_bound_covers_the_large_index_mass` (`tests/test_v_layer_claims.py:534`) |
| high | `02 src/chapters/04-bridges.tex:1617` | `test_law_resolution_golden_values` + `…_matches_manuscript_claim` | “removing any one of the eight worsens the error” | `test_classes_test_removing_any_class_worsens_the_error` (`tests/test_closures_and_sweeps.py:258`) |
| high | `02 src/chapters/04-bridges.tex:1465` | `test_layer_fluctuations_cover_the_twenty_declared_layers` | “mean exponent $0.520$ (range $0.42$--$0.59$)” | `test_layer_fluctuation_exponent_matches_the_manuscript` (`tests/test_v_layer_claims.py:715`) + `test_layer_fluctuations_show_no_systematic_term` (`:705`) |
| medium | `02 src/chapters/04-bridges.tex:488` | `test_certificate_json_declares_the_manuscript_pairs_and_lipschitz` (folded `N`) | “$Q(f)\ge0.0445\,\|f\|^2$” | `test_verify_iv_replays_the_certificate_in_interval_arithmetic` (already cited 2 clauses later in the same sentence) |

### 2. UNMARKED — claim carries a `\testref` but no `\witness` mark at all (43 of the 55)

Every one of the 55 outside-span citations has **no `N` tag**; 46 of them have *no mark of any
kind* in the claim's sentence (3 of those are the misfiles above). The remaining 43:

* **28 prose sites**, grouped by file — `03-mechanisms.tex`: 2209, 2437 · `04-bridges.tex`: 171,
  376, 426, 488 (replay half), 546, 549 ×2, 567, 571, 595 ×2, 899, 901, 1071 ×2, 1158, 1306, 1307,
  1488, 1698 ×2, 1719, 1724, 1896. The most exposed are `04-bridges.tex:546/549` and `:567/571`
  (remark `rmk:rigour` and its neighbour carry **no** mark whatsoever while four numerical claims
  are cited inside them) and `:595` (two bare testrefs in a remark with no tag).
* **15 appendix ledger rows** — `appendix.tex:41, 42, 46, 93, 96 ×2, 123 ×2, 126, 175, 190, 192,
  194, 197, 251, 263`. These put the `\testref` in the ids column with no `\witness` wrapper,
  while neighbouring rows of the same table *do* carry one (`appendix.tex:39`:
  `…; \witness[family\_energy\_of\_clock\_layers]{P}`), so the table is internally inconsistent.
* Also uncited (no testref at all where a test exists): `04-bridges.tex:1306` layer densities →
  `test_layer_densities_match_the_manuscript_figures`; `04-bridges.tex:1696` “the restriction count
  for the $300$ primes” → no test exists in `tests/`.

### 3. COMPANION-WITHOUT-N — a numerical testref riding beside a **P** mark (9)

`03-mechanisms.tex:1459, 1496, 1584, 2153, 2176, 3420, 3471, 3517` and `04-bridges.tex:448`.
In each the sentence does carry a mark — but only `P` (or a `P` `\witnessblock`), so a test
citation is attached to a Lean mark and the claim still has no `N`. This is the exact shape
§6.5:583-584 describes (`\witness{N} (\testref{test_x})`) with the `N` missing.

### 4. DUPLICATION (lowest)

* `04-bridges.tex:420` + `:426` — the **same** test (`test_weil_window_chi5_threshold_and_floor`)
  is folded into `\witness[\testref{…}]{N}` at the head of the proposition and cited again bare six
  lines later inside the same proposition. Rule 4 allows one or the other, not both.
* `test_weil_window_chi5_threshold_and_floor` is cited **5** times (see §1.5).
* Gloss duplication in `01`/`04`/`06`/`07`: **none** — those four have no gloss to duplicate
  (§3.2), and no `\witness` mark at all (§3.1).

### Not-a-problem (recorded so the absence is checkable)

* Class (b) `\witness[...]{P} (\testref{...})`: **0** occurrences in the whole family corpus checked.
* All 84 distinct cited ids in 02 resolve to a real test node; `test_cited_ids_match_the_pinned_set`
  passes (`1 passed in 0.95s`).
* 03's 18 named N ids are real `\label`s and greppable in `tests/` — they satisfy 03's own census
  rule, they just do not satisfy contract rule 4's `\testref`.
