# AUD-006 — citation audit of 05-kkgt: claim↔test over every testref

- **date**: 2026-12-13 (audit run 2026-12-08/13, read-only subagent, findings spot-verified by the operator's session)
- **scope**: every `\testref{...}` in `main.tex` (comment lines skipped): **131 occurrences, 113 distinct ids, 0 dangling**;
  states at audit time: 108 lone N, 14 dual, 9 bare, 0 inside a P bracket.
- **verdicts**: 115 MATCH · 12 MISFILED · 4 UNMARKED (content-correct, no mark).
- **repairs applied** in `dd95384` (panel decisions: dual tags, 8.31→8.30, prose de-duplication) and **`f34deb6`**
  (this audit: 7 re-points, 4 moves, 1 false mark removed, 4 claims witnessed, the testref-set pin regenerated to
  114 ids after per-id verification). Post-state: **0 bare testrefs** except the reproducibility pointer (meta, by
  design); `validate` 591 passed, `manifest ✓ 50`, build 0 errors.
- **assertion gaps reported, not fixed** (no test asserts the figure): `m²=1.3e-11` (1183), `4e-12 / 700 GeV / 1e-21`
  (2444 — its false N mark was removed), `93.02` (2592), `9.41` (1105, docstring only), the golden-coupling
  no-kernel clause (1872), and the caveat at `04-bridges:1825`-equivalent (1825: committed run differs 4× from the
  printed 1e-8, documented in the test). These are the author's call: extend a test or accept the gap.

---

# Citation audit — /mnt/media/dev/05-kkgt · main.tex ↔ tests/  (READ-ONLY, 2026-12-08)

Scope: every `\testref{...}` in `main.tex` (comment lines skipped), its enclosing mark
state, and whether the cited test actually asserts the claim the mark sits beside.
No file in the repository was modified.

## (a) Census

| quantity | value |
|---|---|
| `\testref{...}` occurrences (non-comment lines) | **131** |
| — inside `\witness[...]{N}` (single N tag) | 108 |
| — dual-tagged: N tag placed beside a Lean `\witness[...]{P}` mark on the same claim | 14 |
| — bare: printed as `(\testref{...})` with no mark of its own | 9 |
| — inside a `\witness[...]{P}` bracket | 0 (a P mark never holds a test id) |
| distinct test ids cited | 113 |
| cited ids that do **not** exist as a `def test_*` in `tests/` | **0** (all 131 resolve; verified by `grep -rn 'def <id>' tests/`) |
| verdicts | MATCH 115 · MISFILED 12 · UNMARKED 4  (115+12+4 = 131) |
| `bare` census | 9 — of which 4 are UNMARKED-only (the cited test does assert the claim, only the mark is missing) and 5 are counted MISFILED (both defects); the other 7 MISFILED rows are marked citations |

Notes on the census
- dual-tagged = the form prescribed by docs/witness-contract.md §6.5, `\witness[lean]{P} and \witness[\testref{...}]{N}`; 14 sites (L758, 1111, 1269, 1968, 2033, 2076, 2119, 2137, 2352, 2359, 2368, 2372, 2473, 2550).
- the 9 bare citations are at L1799, 1847, 1862, 1872, 2043, 2103, 2278 (×2), 2730.

## (b) Problems only (MISFILED / UNMARKED / missing test)

| # | verdict | file:line | testref | claim (quoted from main.tex) | what the cited test asserts | suggested repair |
|---|---|---|---|---|---|---|
| 1 | MISFILED | main.tex:1183 | `test_deep_chain_yields_the_j1_zeros` | "a lowest eigenvalue $m^2=1.3\times10^{-11}$, and residual $0.54\%$ \witness[...]{N} against~\eqref{eq:data}" | deep-chain ratios `(1.0, 1.8308, 2.6545, 3.4757)` vs the J1 ratios (rel 2e-3), and the shallow/deep difference `0.011` = `0.6%` — neither `1.3e-11` nor `0.54%` is asserted | `test_residual_of_the_j1_fit_is_half_a_percent` (asserts `rms == 0.54`) for the residual; **no test asserts `m²=1.3×10⁻¹¹`** (assertion gap — the test's own docstring says "the section itself reports rms 0.54% against data") |
| 2 | MISFILED | main.tex:1269 | `test_the_closed_ring_has_a_complex_spectrum_and_the_open_one_does_not` (dual tag) | "the weight $e^{2A}$ is what brings the phase to $\tfrac14$. \witness[D\_conjugated\_hop\_is\_one]{P} and \witness[\testref{...}]{N}" | closed ring of 7 levels has `max\|Im\| > 1.0` (docstring 9.414), opened chain real (`<1e-8`), constant mode `-1/(logφ)² < -4` — nothing about the phase 1/4 or the weight | the sentence's property is asserted by `test_the_measure_that_gives_the_spectrum` (`e^{4A}` → the J1 ratios with the 1/4 offset, `e^{6A}` → spacing with no offset); the spectrum claim the test does assert is stated at main.tex:1262–1266 (unmarked) — move the N tag there |
| 3 | MISFILED | main.tex:1652 | `test_the_free_scale_of_the_two_brane_model` | "…the two masses then need the scale $M\golden^{15.08}$, a level that no condition fixes, and with the bottom at $12$ its first mode would lie at $82$~GeV \witness[...]{N}" (sentence also states 1.831, 1.498, 1.639, 1.962, 1.3σ) | `98.8` GeV free scale, modes `1005/1316` vs `1028/1346`, `2.2%` — figures of the *previous* paragraph (main.tex:1650–1651), none of this sentence | `test_the_variants_of_the_spectrum` (tests/test_v201_sections_b.py:818) asserts exactly `1.962`, `15.08`, `82` GeV, `1.639`, `1.3σ` |
| 4 | MISFILED | main.tex:1847 | `test_layer_growth` | "in $\{6,10\}$ the boundary of the level touches edges at $\sigma=1$ and $\sigma=3$, and in no other tiling at any level drawn \witness[...]{N}" (caption) | per-layer growth ratios `{7,3} 2.618, {3,7} 1.6, {5,4} 2.618, {12,5} 10.824, {6,10} 4.992` — the claim of the *next* sentence, which carries no mark | `test_section41_prints_its_conclusions` → `tilings_strip_statements()` asserts the tangency `disc_tile_records(6,10)[1] == (0,6,0,12,0,0,0)` and all-zero for the other four (and `test_tiles_inside_the_disc` for the "tiles whose centre lies inside" claim) |
| 5 | MISFILED + UNMARKED | main.tex:1847 | `test_pairs_that_give_s_on_average` (bare) | "the edges that a level cuts give $S$ only on average, $2.41$ of them per unit of $S$ (\testref{...})" | `total == 50340`, `counts[s] == 172/22/2/1/0`, `best_pair == (20,3,3)`, `distance == 3.34e-06` — none of them appears in this caption | `test_equivalent_bond_dimensions` (asserts `round(crofton_constant(),2) == 2.41`) or `test_crofton_constant` (`2.4097`); the cited test's figures (`50 340`, `172`, best pair) are stated at main.tex:2278, where a different test is cited |
| 6 | MISFILED + UNMARKED | main.tex:1862 | `test_lattice_points_follow_the_area_on_average` (bare) | "at the bottom of the throat, $\sigma=12$, the lattice points are $1005$ and $\lfloor S(12)\rfloor=1011$ (\testref{...})" | only the ratio sequence `count/S = [1.59, 0.98, 1.09, 0.98, 0.98, 1.06, 1.01]` for σ=0..6 — the figures of the *previous* sentence (main.tex:1862), which is marked `test_ratio_at_sigma_22_is_unity_to_four_decimals` (that one asserts only `0.9998`) | `test_bottom_of_the_throat` asserts `c == 1005` and `floor(π φ^12) == 1011` (also asserted inside `dictionary_statements()`); and the `1.59…1.01` sequence deserves the mark `test_lattice_points_follow_the_area_on_average` — the two citations are swapped |
| 7 | MISFILED + UNMARKED | main.tex:2103 | `test_bragg_peaks_of_the_fibonacci_chain` (bare) | "…is labelled by the unit $\golden^{\sigma+3}=F_{\sigma+2}+F_{\sigma+3}\golden$ \witness[golden\_pow\_fib]{P}, and its word of tiles is a periodic approximant of the cut-and-project set (\testref{...})" | `len(bragg_chain()) == 46368` and Bragg amplitudes `0.95 / 0.88 / 0.70` at `(2,3),(1,2),(1,1)` — the numbers of the **next** sentence ("The Fourier transform of that set … for 46 368 tiles"), which carries only `test_bragg_random_level` (0.010) | for the marked claim: `test_ring_word_is_the_fibonacci_rotations` (asserts `(B,A) = (F_{s+2}, F_{s+3})`); the cited test belongs on the amplitudes sentence of main.tex:2103 |
| 8 | MISFILED + UNMARKED | main.tex:2278 | `test_the_layer_six_rate_tends_to_one_over_root_five` (bare) | "The tensor of the throat is the triad $V$ …, one leg of dimension three, where a holographic code is built from perfect tensors of several legs~\cite{PYHP15} (\testref{...})" | layer-6 rate `0.4457`, limit `1/√5 = 0.4472`, `abs(rate-1/√5) < 2e-3`, `φ² = 2.6180` — nothing about "perfect tensors of several legs" | the test fits the claim "its rate, logical over physical legs, tends to $1/\sqrt5$" (same line), which currently carries `test_the_layer_counts_are_five_f_odd_minus_four_and_five_l_odd` (asserts only the two layer counts); swap or add |
| 9 | MISFILED + UNMARKED | main.tex:2278 | `test_equivalent_bond_dimensions` (bare) | "The discretisation of the dictionary therefore adds no choice to the tower for $S$: what the network selects to match $S$, the structure fixes (\testref{...})" | `e^{π/φ²} = 3.32`, `e^{π/φ³} = 2.099` are not integers, `crofton == 2.41`, arc weights `(1,2,3,3,5,7,10,16,27,41)` total `115` — the first two figures are printed in the **preceding** sentence ("a long tile would need a bond of dimension … $=3.32$ and a short one … $=2.10$"), which carries **no mark at all**; the marked sentence states no number | put `\witness[\testref{test_equivalent_bond_dimensions}]{N}` on the 3.32/2.10 sentence (its own docstring says those are "the two figures the sentences beside this mark state"); for the marked conclusion the nearest existing test is `test_e_to_the_s_is_never_an_integer` (asserts e^S is never χ^{n_b}, cited at main.tex:1944) |
| 10 | MISFILED | main.tex:2444 | `test_the_two_tops_the_couplings_exclude` | "The couplings exclude it: with $k=M\golden^{36}$, $k/\bar M_{\mathrm{Pl}}=4\times10^{-12}$, the candidate at $700$~GeV would have a width of $10^{-21}$~GeV and no production by fusion \witness[...]{N}" | `39.33 / 1.16 TeV`, `38.99 / 0.58 TeV`, `11.55`, `37.72` — the figures of the sentence at main.tex:2592, where the same test is cited correctly | **no test asserts `4×10⁻¹²`, `700 GeV` or `10⁻²¹ GeV`** (assertion gap; grep `10^{-12}`, `10^{-21}`, `fusion` in tests/ finds only `test_the_fusion_rates_ratio`, unrelated) — the mark here needs a new/extended test |
| 11 | MISFILED | main.tex:2598 | `test_black_hole_threshold` | "the first lies a factor $27$, $20$ to $37$, below the black hole whose horizon is the curvature radius of the bottom, and a factor $9$ below the one whose horizon is the five-dimensional Planck length \witness[...]{N}" | `round(1/(x1·k²)) == 26 / 104 / 2610` for `k = 0.1 / 0.05 / 0.01` — different formula and different couplings; none of `27`, `20`, `37`, `9` is asserted | `test_the_threshold_at_the_curvature_radius_and_its_error_bar` (asserts `26.8 [20.4, 36.6]` → `(27, 20, 37)` at `c = 0.76 ± 0.11`) and `test_the_threshold_at_the_five_dimensional_planck_length` (asserts `9.3` → `round == 9`) |
| 12 | MISFILED | main.tex:2635 | `test_three_sigma_criterion` | "within $\Lambda$CDM, $583.789\pm0.028$ lies $7.6$ standard deviations from $584$ (\S\ref{ssec:phys}) \witness[...]{N}" | rational-step deviations from the golden reading: `devs[0] > 70`, `devs[3] > 3`, `devs[4] < 3`, all `< 3` from 144/89 on — `583.789` and `0.028` are only inputs, `584`/`7.6` never asserted | `test_the_worst_case_level_is_583_789_plus_or_minus_0_028` (tests/test_sections_29_38.py:518) asserts `level == 583.789`, `sigma == 0.028`, `(nearest, distance) == (584, 7.6)` — its docstring even names "main.tex L2028/L2330" |
| 13 | UNMARKED | main.tex:1799 | `test_unweighted_count_tends_to_a_fixed_fraction` (bare) | "An unweighted count therefore follows $\pi\golden^{\sigma}$ only as those fractions follow $\golden$, on average, as the tile count does, $F_{\sigma+4}\to0.9757\,\pi\golden^{\sigma}$ (\testref{...})" | `round(PHI**4/(√5·π), 4) == 0.9757` — the claim is asserted exactly | add `\witness[\testref{...}]{N}` (the same id is already marked at main.tex:1797 for the adjacent claim) |
| 14 | UNMARKED | main.tex:1872 | `test_cube_diagonal_projection` (bare) | "whereas the golden coupling, a graph $z=\golden y$ over the plane, carries the third direction without one (\testref{...})" | projected axes at `120.0°`, `sum(p) == 0`, `‖p‖ = √(2/3)` — i.e. the *cube* half of the sentence (its squared length 2/3, its 120°, its kernel) | add `\witness[\testref{...}]{N}`; note the "golden coupling carries the third direction without one" half is asserted by **no** test |
| 15 | UNMARKED | main.tex:2043 | `test_weld_time_at_the_bottom` (bare) | "at the bottom, $\tau(12)=0.2107$ (\testref{...})" | `M_PCF · φ⁻¹² == 0.2107 (abs 5e-5)` — exact match | add `\witness[\testref{...}]{N}` (the previous sentence already carries `\witness[weld\_time\_is\_conjugate]{P}`) |
| 16 | UNMARKED | main.tex:2730 | `test_bottom_of_the_throat` (bare, meta) | "The counts at the bottom of the throat are named by \testref{test\_bottom\_of\_the\_throat};" (reproducibility section) | `c == 1005`, `floor(π φ^12) == 1011` — matches the pointer | verdict only: correct as a meta pointer; no mark required |

`missing_tests`: none — every cited id exists as a test function (0 of 131 dangling).

### Figures the mark sits beside that **no** test asserts (for the record)
- `m² = 1.3×10⁻¹¹` (main.tex:1183)
- `k/M̄_Pl = 4×10⁻¹²`, width `10⁻²¹ GeV`, `700 GeV` fusion bound (main.tex:2444)
- `σ_UV = 93.02` (main.tex:2592 — the same mark's sentence; `38.99` and `0.58 TeV` *are* asserted)
- `imaginary parts up to 9.41` (main.tex:1105 — `test_the_closed_ring…` asserts only `max|Im| > 1.0`; 9.414 lives in its docstring)
- `the golden coupling … carries the third direction without one` (main.tex:1872)

## (c) MATCH count

**115** of 131 citations MATCH: the cited test asserts the number/property the mark sits beside
(possibly at a different precision, e.g. `1.048e18` for the printed `1.05×10¹⁸`, `4.6258` for `4.626`,
`-0.923` for `-0.92`, `2.4448…` for `2.4469…`).

MATCH citations with a partial-coverage note (test asserts one figure of the claim; the other figures of
the same sentence are asserted by a different test — no repair required, listed for completeness):
- main.tex:1105 `test_the_closed_ring_has_a_complex_spectrum_and_the_open_one_does_not` (9.41 not asserted, above)
- main.tex:1482 `test_alternatives_for_the_bottom_level` — asserts the levels `11.96 / 11.97 / 25.3` (the `11.97±0.05/0.06` of the sentence); the `0.6 / 1.1 / 0.3` standard deviations beside the mark are asserted by `test_the_level_moves_with_the_assumed_error_as_it_must` (tests/test_v201_sections_a.py:1136)
- main.tex:1660 `test_the_widths_predicted_at_the_coupling_of_the_fit` — asserts `k = 1.85×10¹⁸ GeV` (beside the mark) and the widths `4.4 / 81.5 / 183.1`; `77.8`, `σ_UV = 89.8`, the `0.5–1.5` factor and `37.41` are asserted by `test_the_top_the_couplings_place`
- main.tex:1686 `test_first_gluon_at_the_background` — asserts `257 / 247` GeV = "about 250 GeV" of the same sentence; the `17.6–17.8` beside the mark are asserted by `test_gluon_background_level`
- main.tex:1862 `test_ratio_at_sigma_22_is_unity_to_four_decimals` — asserts `0.9998` (beside the mark); the `1.59,…,1.01` sequence earlier in the sentence is asserted by `test_lattice_points_follow_the_area_on_average` (see row 6 — the two are swapped)
- main.tex:2103 `test_bragg_random_level` — asserts `0.010` (beside the mark); the `0.95 / 0.88 / 0.70 / 46 368` of the same sentence are asserted by `test_bragg_peaks_of_the_fibonacci_chain` (see row 7)
- main.tex:2278 `test_the_extended_search_does_not_improve_on_20_3_3` — asserts `2 469 348`, best `(20,3,3)`, `3.34e-06` (the clause beside the mark); `50 340` and `172` of the same sentence are asserted by `test_pairs_that_give_s_on_average` (see row 5)
- main.tex:2444 `test_scales` — asserts `M φ¹² = 101.06` and `M φ³⁶ = 1.048×10⁷`, the figures of the sentence immediately before; the marked sentence states no number
- main.tex:2473 `test_the_leading_first_mode_is_397_gev`, main.tex:2592 `test_the_two_tops_the_couplings_exclude` (`38.99`, `0.58 TeV`; `93.02` not asserted), main.tex:2598 → row 11, main.tex:1105 as above.

## Method
1. Parsed main.tex with regex for `\witness[...]{N|P}` spans and `\testref{...}` (comment lines skipped) → 131 citations, 342 marks; classified each citation by span.
2. For each citation: extracted the sentence carrying the mark from main.tex and the cited test's full body *including its `@pytest.mark.parametrize` tables* (350 test functions, 113 distinct ids cited).
3. Verified each id with `grep -rn 'def <id>' tests/`; cross-checked claim numbers against test literals/docstrings/asserts, and grepped `tests/` for every claim figure that the cited test does not assert, to find the test that does.
4. Known-suspicious sites from the brief were all re-checked individually; findings are rows 5–9 above (the `2.41` / `1005,1011` / perfect-tensor / 3.32-2.10 sites), plus rows 1–4, 10–12 found by the sweep.
