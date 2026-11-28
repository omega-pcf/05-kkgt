# AUD-002 — v201 claim-by-claim coverage audit

| Field | Value |
|---|---|
| Document | `docs/reports/20261128_AUD-002_v201_claim_coverage.md` |
| Manuscript | `main.tex` (v201, 2856 lines, 15 sections + appendix) |
| Suite | `tests/` — 339 test functions, 580 collected |
| Standard | `docs/witness-contract.md` §6 (`\witness`, `\testref`, classes `P` / `N`) |
| Date | 2026-11-28 |
| Status | Audit report; read-only over the manuscript and the suite |

## 1. Method

1. The manuscript was read in full, section by section, not grepped for marks. Every
   `\witness` in the body was extracted together with its line, class and id list; the
   five marks of the *Evidence tags* gloss (L534–540) and the two legend marks of the
   notation table (L2829) are definitions, not claims, and are excluded from the count.
2. For every `N` mark the cited test was opened and its assertions read. The question asked
   of each test was **not** "does a number of this magnitude appear?" but "does this test
   compute and assert *this* quantity, at this precision?" Where it does not, the suite was
   searched for the correct test (by the printed number and by the formula) so that the
   finding distinguishes *wrong mark* from *no test*.
3. For every `P` mark the id was resolved against the declarations of
   `lean/TorreKK_LYR_v43.lean` (`theorem`, `lemma`, `def`, `axiom`, …). A name found there
   is recorded `L`; a name absent from the file is recorded `EXT` (it is attributed in the
   prose to `\cite{CW6}`). Whether a Lean declaration *states the same proposition* as the
   English sentence is a human reading of both and is not asserted by the mark
   (`witness-contract.md` §6.2); this audit therefore checks artefact existence and
   locality for `P`, and machine-checkable assertion content for `N`.
4. Numbers in the prose that carry no mark were checked for a test of the same quantity;
   those are the GAP list of §5.
5. Every test cited anywhere (107 unique `\testref` identifiers, 121 occurrences) resolves
   to exactly one pytest node in `tests/`; the 89 distinct tests cited by marks all exist.
   A sample of the disputed nodes was executed (`9 passed`) to confirm the assertions read
   are the assertions that run.
6. No build was run; no file was edited except this report.

**Limits.** A `P` verdict here certifies that the named artefact exists in the local Lean
module; it does not certify that the Lean statement is the English sentence. An `OK` verdict
for `N` certifies that the test asserts the stated quantity at the stated precision; it does
not re-derive the manuscript's prose argument.

## 2. Counts

| Measure | Count |
|---|---|
| Substantive mark sites in the body | **316** |
| — class `P` (formal) | 217 |
| — class `N` (numeric) | 99 |
| Claims checked in total (316 marked + 15 unmarked numeric) | **331** |
| Claims with a passing witness | **281** (208 local `P` + 73 `N`) |
| Claims with a wrong witness | **26** (12 outright wrong, 14 partial) |
| Marked claims whose witness is external and not locally checkable | **9** (`P`, `CW6` names) |
| Unmarked numeric claims audited | **15** |
| — of which a test exists but is not cited | 9 |
| — of which no test exists | 4 |
| — prose / classical, no test required | 2 |
| Meta-claims audited (G16) | 1 |

The headline failure mode is real and is not rare: **12 marks name a test that asserts a
different quantity**, and in 7 of those 12 the correct test exists in the suite and is simply
not cited (a sibling test of the same section). The remaining 5 are marks over a number the
suite never pins. A further **14 marks are partial**: the test asserts the main quantity but
not a figure or count the sentence also states.

## 3. How to read the matrix (§6)

Each section lists its numeric claims (`N`) with the tail of the sentence that carries the
mark (LaTeX macros stripped, for legibility), the cited test, and the verdict:

- **OK** — the test recomputes and asserts the quantity the sentence states.
- **PART** — the test asserts a related quantity or a subset; the sentence states more than
  the test checks.
- **BAD** — the test asserts a *different* quantity; the mark does not witness the claim.
- **L / EXT** (for `P`) — declaration present in the local Lean file / name absent from it.

## 4. Marks whose named test does not assert the claim

### 4.1 Outright wrong witness (12)

| line | claim | cited test asserts | correct witness |
|---|---|---|---|
| 1618 | Coleman–Weinberg extremum "lies $1.07$ levels down" | `test_a_converges_with_the_number_of_exact_zeros` asserts the Casimir sums (0.22327442) and their convergence | none exists |
| 1662 | gluon/graviton $=8600/(3600\text{–}4000)=2.15$–$2.39$ | `test_lyr_gluon_over_graviton` asserts $3600/380=9.47$, $4000/380=10.53$ | `test_vector_ratio_range` (asserts 2.15, 2.39) |
| 1778 | "$0.99990/(\sqrt5 q^2)$ at $q=F_{29}$" | `test_the_hurwitz_ratio_at_f_29_exactly` asserts **1.00000** and records 0.999902 as float64 cancellation | the test contradicts the stated figure; the prose should read 1.00000 |
| 1910 | "the slope in $S$ is 0.997" | `test_cardy_slope_of_the_count` asserts **1.0010** (the $W(L_0)$ slope) | `test_w2_integer_dimension` (asserts 0.9972) |
| 2254 | "the level $583.88\pm0.04$" | `test_lambda_times_s_is_six_pi` asserts only $\Lambda S=6\pi$ at $\sigma=7.3$ | `test_sections_45_46` asymptote test / `test_the_level_along_lcdm_rises_to_the_asymptote` |
| 2254 | curvature in unit $u$ "reads 380.31" | `test_unit_of_f1` asserts $u=4.6258$ MeV | `test_planck_central_value` (asserts 380.315) |
| 2274 | the rational-step comparison ($21/13$, $\sigma$ shift 71, threshold $144/89$) | `test_phi_to_the_s_is_a_unit` asserts $\varphi^s$ is a unit of norm $(-1)^s$ | none exists |
| 2393 | "the history in a universe with matter" | `test_the_whole_of_which_the_patch_is_a_factor` asserts pure-state/factor properties | none exists |
| 2504 | ratio $0.0727$, bound asks $\kappa\ge3.71$ | `test_higuchi_threshold_q` asserts $\pi^3/M_{\mathrm{PCF}}=0.4570$ | `test_higuchi_bound` (asserts 0.0727 / 3.71) |
| 2517 | Regge first state $5.6\times10^{-4}$ GeV and $1.05\times10^{18}$ GeV | `test_first_mode` asserts 387.2 GeV | `test_regge_masses_in_both_units` (asserts 5.616e-4 / 1.048e18) |
| 2551 | gluon/graviton $=\varphi^{5.40}$ to $\varphi^{5.62}$ | `test_gluon_scale_needs_three_levels` asserts **5.39** and $\Delta\sigma=3$ | no test asserts the 5.40–5.62 band (5.39 ≠ 5.40) |
| 2555 | $\sigma_{\mathrm{UV}}=93.02$, $k\pi r=38.99$, width $\ge0.58$ TeV | `test_the_variants_of_the_spectrum` asserts 1.962 / 15.08 / 82 / 1.639 | `test_the_two_tops_the_couplings_exclude` (asserts 38.99 / 0.58) |

### 4.2 Partial witness (14)

| line | what the sentence states | what the test asserts |
|---|---|---|
| 1281 | "$2000$ spacings checked" | the first **8** offsets and their monotonicity to $\tfrac14$; the count 2000 is not checked |
| 1778 | "115 in all … no fixed set of weights" | the non-integrality $e^{\pi/\varphi^2}=3.32$, $e^{\pi/\varphi^3}=2.099$ (the *conclusion*), not the 115-arc count |
| 1820 | "each gives $S$ only on average, and only with a bond dimension chosen" | the non-integral bond dimensions again; not the "only on average" clause |
| 870 | a Shannon bit would be $\log2$ per area, not $\tfrac12$ | $\ln2=0.6931$ and the per-area ratios 2.773 / 1.386; the contrast itself is not asserted |
| 1020 | "the scale at which each level sits" is what reads as golden | $\varphi^s$ is a unit and its conjugate length is $\varphi^{-s}$ — related, not the clause |
| 1060 | minima $+0.35$, $-0.06$, $-2.8$ | only the signs ($>0,<0,<0$), not the three values |
| 1169 | $0.011$ (0.6 %) and errors $\pm0.11,\pm0.16,\pm0.21$ | the three errors (0.110/0.159/0.211); 0.011/0.6 % is in `test_deep_chain_yields_the_j1_zeros` |
| 1463 | $0.6/1.1/0.3$ standard deviations; $11.97\pm0.05$ | the levels 11.96 / 11.97 / 25.3 only |
| 1598 | "to $3\times10^{-15}$ at four points" | $10^{-16}$ at three $t$-values |
| 1627 | six masses 387…1982 GeV | the four Bessel zeros 3.8317…13.3237 only |
| 1639 | $k\pi r=37.45$, $k=1.85\times10^{18}$ GeV | the widths 4.4 / 81.5 / 183.1 only |
| 1905 | table of $\log W$ and $S$, and constants 2.73 / 2.50 / 2.44 | the table values; not the three constants |
| 2388 | $\lambda=0$ excluded at "about 3.5" | 0.05 and 4.14; not 3.5 |
| 2561 | factor 27 (20–37), factor 9 | thresholds 26 / 104 / 2610 for three couplings |

## 5. Claims with no witness (GAP list) and disposition

These are **gaps, not defects**: the manuscript asserts a number and no mark names a check.
The disposition says whether a test already exists (undercitation, cheap to fix) or the
number would need a new test.

| # | line | claim | disposition |
|---|---|---|---|
| G1 | 403, 2437 | leading first mode $397$ GeV | **needs a test** — the $P$ mark covers the formula, no numeric assertion exists |
| G2 | 899–905 | $M_{\mathrm{PCF}}=67.846$, $u=4.626$ MeV | test exists (`test_unit_of_f1`, 4.6258), **uncited** |
| G3 | 1020 | ratios $1.99,1.48,\dots,1.02$ for $n=6$ | **needs a test** |
| G4 | 1087 | imaginary parts "up to $9.41$" | **needs a test** — the cited test asserts only $>1.0$ |
| G5 | 1162 | $(1,1.8308,2.6545,3.4757)$ and the $1.0\%$ residual on $[0,6]$ | tests exist (`test_deep_chain_yields_the_j1_zeros`, `test_rms_against_the_lyr_table`), **uncited** |
| G6 | 1221–1224 | residual table $6.25/0.54/4.77/8.83\%$ | test exists (`test_the_residual_table_of_the_dimensions`), **uncited** |
| G7 | 1240 | $\tfrac12\zeta(-1,\theta)$: $-1/24$ and $1/192$ | classical Bernoulli arithmetic; prose, no test required |
| G8 | 1659 | gluon ratio band $2.15$–$2.39$ | test exists (`test_vector_ratio_range`), **uncited** |
| G9 | 1661 | deep limit $2.295=j_{0,2}/j_{0,1}$ | **needs a test** (or an explicit arithmetic note) |
| G10 | 1910 | slope $0.997$ of the dimension count | test exists (`test_w2_integer_dimension`, 0.9972), **uncited** |
| G11 | 2254 | $583.88\pm0.04$; $S_{\mathrm{obs}}=3.3\times10^{122}$ | tests exist (`test_planck_central_value`, `test_monte_carlo_error`, `test_the_level_along_lcdm_rises_to_the_asymptote`), **uncited** |
| G12 | 2255 | the conversion $203.56$ | test exists (`test_the_gap_is_a_unit_conversion`), **uncited** |
| G13 | 2374 | $397$ Planck units at the observer | test exists (`test_canonical_distance_along_the_tower`), **uncited** |
| G14 | 2435 | $S(12)=\pi\varphi^{12}=1011.6$ | test exists (`test_entropy_modes_and_bits`, 1011.58), **uncited** |
| G15 | abstract | every number of the abstract | prose summary of claims witnessed in the body; no mark required |
| G16 | 2723 | "Every number of this note therefore names the test that checks it" | **false as stated** — G1, G3, G4, G9 contradict it; the sentence should be weakened |

## 6. Coverage matrix, section by section

Marks are counted after excluding the gloss and the notation legend. The appendix (Notation)
carries no claims, only the two legend marks.

### Introduction

*Numeric claims (N):* 0 · *formal claims (P):* 4

*Formal claims (P), one per mark site — L = declaration present in `lean/TorreKK_LYR_v43.lean`; EXT = name not in this repository's Lean file (declared as a \cite{CW6} artefact):*

- L314 — fisher_time_eq_decoherence_iff — **L**
- L315 — binEntropy_half — **L**
- L316 — fisher_unit_iff — **L**
- L376 — exp_pi_transcendental, golden_isAlgebraic, log_golden_div_pi_irrational — **L**


### Background

*Numeric claims (N):* 2 · *formal claims (P):* 1

| # | line | claim (tail) | cited test | verdict |
|---|---|---|---|---|
| N1 | 546 | …nal steps checked, spread most evenly, with the smallest worst ratio of gap lengths, ^2 up to 5000 points | `test_worst_gap_ratio_over_the_first_5000_levels` | **OK** |
| N2 | 739 | …=0 and g_2=(1/4)^8/(16^2)=189.0727, and the hexagonal one, of the lattice Z[], with g_2=0 | `test_the_square_torus_has_g3_zero_and_g2_the_gamma_value` | **OK** |

*Formal claims (P), one per mark site — L = declaration present in `lean/TorreKK_LYR_v43.lean`; EXT = name not in this repository's Lean file (declared as a \cite{CW6} artefact):*

- L739 — golden_is_half_mod_five — **L**


### The data

*Numeric claims (N):* 1 · *formal claims (P):* 0

| # | line | claim (tail) | cited test | verdict |
|---|---|---|---|---|
| N3 | 769 | …residual is 0.54\% | `test_residual_of_the_j1_fit_is_half_a_percent` | **OK** |


### What the framework supplies

*Numeric claims (N):* 2 · *formal claims (P):* 11

| # | line | claim (tail) | cited test | verdict |
|---|---|---|---|---|
| N4 | 870 | …that would be 2 per area | `test_shannon_bit_against_the_area_law` | **PART** |
| N5 | 902 | …muon and tau masses to 10^-4~CW6 | `test_reconstruction_is_below_one_part_in_ten_thousand` | **OK** |

*Formal claims (P), one per mark site — L = declaration present in `lean/TorreKK_LYR_v43.lean`; EXT = name not in this repository's Lean file (declared as a \cite{CW6} artefact):*

- L842 — bessel_J1_zeros — **L**
- L845 — exp_pi_mul_algebraic_transcendental, exp_pi_transcendental, level_growth_not_power — **L**
- L848 — stereographic_meridian_deriv — **L**
- L851 — dedekindEta, eta_T — **L**
- L854 — weyl_equidistribution — **L**
- L872 — area_quantum_half_iff — **L**
- L935 — wick_squares_flip_sign — **L**
- L948 — area_law_4d_meets_weld_iff, capacity_exceeded — **L**
- L948 — dS_entropy_law, throat_six_iff_four, two_routes_to_six — **L**
- L948 — flip_level — **L**
- L962 — *(bare P, no id)* — **L**


### First condition: reflection positivity fixes the measure

*Numeric claims (N):* 4 · *formal claims (P):* 10

| # | line | claim (tail) | cited test | verdict |
|---|---|---|---|---|
| N6 | 1020 | … 1.99,1.48,,1.02. What Imported statement~imp:tower reads as golden is the scale at which each level sits | `test_phi_to_the_s_is_a_unit` | **PART** |
| N7 | 1060 | …+0.35 at a=0.05, -0.06 at a=0.2 and -2.8 at a=1 | `test_standard_product_is_not_positive` | **PART** |
| N8 | 1061 | …violates reflection positivity at some a, and so does changed by one part in a thousand at a single level | `test_no_other_diagonal_measure_is_reflection_positive` | **OK** |
| N9 | 1077 | spectra coincide on an interval of any length | `test_the_reflection_carries_one_operator_to_the_other` | **OK** |

*Formal claims (P), one per mark site — L = declaration present in `lean/TorreKK_LYR_v43.lean`; EXT = name not in this repository's Lean file (declared as a \cite{CW6} artefact):*

- L1009 — *(bare P, no id)* — **L**
- L1017 — *(bare P, no id)* — **L**
- L1018 — log_golden_lt_half — **L**
- L1027 — throat_einstein_space — **L**
- L1028 — einstein_null_contraction — **L**
- L1048 — eta_symmetrizes, eta_eq_exp_fourA, D_sq_eq_eta, D_conjugated_hops_equal — **L**
- L1069 — half_gt_quarter — **L**
- L1078 — eta_reflected_symmetrizes — **L**
- L1089 — log_golden_lt_half — **L**
- L1093 — bloch_complexified, bloch_factor_is_hop, bloch_factor_is_hop_inv, ring_constant_mode, ring_mode_below_BF — **L**


### Second condition: four-dimensional gravity fixes the boundaries and the weight

*Numeric claims (N):* 5 · *formal claims (P):* 1

| # | line | claim (tail) | cited test | verdict |
|---|---|---|---|---|
| N10 | 1115 | …conditions there is no zero mode and no four-dimensional gravity | `test_dirichlet_lowest_eigenvalue_is_positive` | **OK** |
| N11 | 1137 | …=-60. With Dirichlet conditions instead, the lowest m^2 on [0,12] is 26.4. | `test_dirichlet_lowest_eigenvalue_is_positive` | **OK** |
| N12 | 1146 | …convergence of the three-point scheme to its eigenvalues is classical~Pry94; | `test_second_order_convergence_on_the_golden_grid` | **OK** |
| N13 | 1169 | …(the other ratios carry 0.16 and 0.21) | `test_error_on_the_ratios` | **PART** |
| N14 | 1174 | the number of nodes is a resolution, not a physical parameter | `test_one_node_per_level_degrades_the_residual` | **OK** |

*Formal claims (P), one per mark site — L = declaration present in `lean/TorreKK_LYR_v43.lean`; EXT = name not in this repository's Lean file (declared as a \cite{CW6} artefact):*

- L1148 — bessel_J1_zeros — **L**


### Third condition: the arity fixes the phase

*Numeric claims (N):* 8 · *formal claims (P):* 7

| # | line | claim (tail) | cited test | verdict |
|---|---|---|---|---|
| N15 | 1211 | …ngle, and by (ii) that reading, if it respects the conjugation, places the real eigenvalue on the grade~1 | `test_three_grades_only_at_four_dimensions` | **OK** |
| N16 | 1229 | …by the arity, through (F2), rather than assumed | `test_the_arity_reads_the_sum_and_gets_b_to_the_m_plus_its_inverse_plus_one` | **OK** |
| N17 | 1233 | …J_1, while a measure e^6A would give a spacing without offset | `test_the_measure_that_gives_the_spectrum` | **OK** |
| N18 | 1234 | …. With b= they agree at m=2, the hoppings of~eq:K, and at m=4, where 8=7+1, and at no other m | `test_neither_reading_fixes_the_other` | **OK** |
| N19 | 1241 | …order 4. The value (-1) thus enters the spectrum through its angle | `test_the_ten_moduli_of_clock_24_are_the_divisors_of_144` | **OK** |
| N20 | 1261 | …0.08 (210^5 ratios drawn log-uniformly, seed 1, against k=1,,8) | `test_probability_of_a_phi_coincidence` | **OK** |
| N21 | 1265 | …statistics of that ensemble~Mon73,Odl87 | `test_the_three_spacings_have_the_variance_of_the_ensemble` | **OK** |
| N22 | 1281 | …limit is that of the asymptotic form j_1,k-(k+14)0 | `test_offset_of_j1_zeros_tends_to_one_quarter` | **PART** |

*Formal claims (P), one per mark site — L = declaration present in `lean/TorreKK_LYR_v43.lean`; EXT = name not in this repository's Lean file (declared as a \cite{CW6} artefact):*

- L1188 — spectral_uniqueness — **EXT**
- L1188 — sq_add_inv_sq — **L**
- L1195 — phase_of_dimension, phase_quarter_iff, phase_from_arity — **L**
- L1204 — screen_grades_iff, hodge_intertwiner_real_to_one — **L**
- L1250 — D_conjugated_hop_is_one — **L**
- L1272 — *(bare P, no id)* — **L**
- L1281 — bessel_J1_zeros — **L**


### The factor $\golden$: the scale

*Numeric claims (N):* 3 · *formal claims (P):* 10

| # | line | claim (tail) | cited test | verdict |
|---|---|---|---|---|
| N23 | 1371 | …read as a scale, would be M^11=62.5~GeV, below the bottom of the throat | `test_m_phi_11_is_62_5_gev` | **OK** |
| N24 | 1413 | …x[0.5,15] and refined by Brent's method | `test_vector_zeros_against_the_lyr_table` | **OK** |
| N25 | 1436 | second order: the error falls by four when $Q$ doubles | `test_second_order_convergence_on_the_golden_grid` | **OK** |

*Formal claims (P), one per mark site — L = declaration present in `lean/TorreKK_LYR_v43.lean`; EXT = name not in this repository's Lean file (declared as a \cite{CW6} artefact):*

- L1309 — certainty_principle, log_from_scale — **L**
- L1318 — tower_first_law, H_half_one_bit, fisher_unit_iff — **EXT**
- L1325 — colour_gap_pos, tension_welded_to_tower, self_dual_charges — **EXT**
- L1329 — hubble_descends_tower — **EXT**
- L1337 — tension_times_entropy_const — **L**
- L1343 — additive_law_forces_golden — **L**
- L1405 — rs_warp_is_golden, rs_depth_is_levels, rs_scale_is_H_at_bottom, rs_kpir_from_uv — **L**
- L1423 — scale_operator_at_bottom — **L**
- L1429 — rs_scale_is_H_at_bottom — **L**
- L1442 — lattice_radius_conjugate — **L**


### Fourth condition: the clock fixes the bottom

*Numeric claims (N):* 7 · *formal claims (P):* 17

| # | line | claim (tail) | cited test | verdict |
|---|---|---|---|---|
| N26 | 1463 | …ce that scales inversely with the assumed errors, 1.1 standard deviations with 10~GeV and 0.3 with 40~GeV | `test_alternatives_for_the_bottom_level` | **PART** |
| N27 | 1475 | …11.98 | `test_gluon_background_level` | **OK** |
| N28 | 1477 | …would put the bottom at 25.3 | `test_alternatives_for_the_bottom_level` | **OK** |
| N29 | 1505 | orders of $S$ and $ST$ in $SL_2(\mathbb Z)$: 4 and 6, and $\chi=\tfrac14+\tfrac16-\tfrac12$ | `test_sl2z_orders` | **OK** |
| N30 | 1552 | the ten moduli with clock 24; $\varphi^{12}\equiv-1$ mod 6, 9, 18 | `test_the_ten_moduli_of_clock_24_are_the_divisors_of_144` | **OK** |
| N31 | 1598 | …and the value of the modulus =12 of the microstate (W5) | `test_the_lambda_transformation_laws_hold_to_1e_16` | **PART** |
| N32 | 1618 | …,j_k, regularised with the exact zeros of J_1 for k60 and McMahon's expansion summed by Hurwitz beyond. | `test_a_converges_with_the_number_of_exact_zeros` | **BAD** |

*Formal claims (P), one per mark site — L = declaration present in `lean/TorreKK_LYR_v43.lean`; EXT = name not in this repository's Lean file (declared as a \cite{CW6} artefact):*

- L1470 — golden_valuation_on_tower, two_adic_is_level — **L**
- L1491 — golden_eq_two_cos_pi_div_five, golden_self_reference — **L**
- L1506 — pisano_orders, modular_orders — **L**
- L1515 — *(bare P, no id)* — **L**
- L1516 — fibre_half_turn — **L**
- L1521 — exponent_angle_radius, angle_has_modulus_one — **L**
- L1525 — spectral_angle_ratio — **L**
- L1533 — critical_dimension — **L**
- L1537 — eta_T, partition_T_invariant — **L**
- L1541 — eta_T, eta_power_T_phase — **L**
- L1548 — euler_char_amalgam, modular_orders, twelve_of_the_icosahedron — **L**
- L1552 — half_turn_of_clock24, not_half_turn_of_clock20 — **L**
- L1585 — pairing_FP_modulus_half — **L**
- L1588 — crossing_group_mod_two — **L**
- L1595 — crossing_point_half — **L**
- L1598 — pairing_FP_modulus_half — **L**
- L1602 — flip_level — **L**


### Contrast with the data

*Numeric claims (N):* 8 · *formal claims (P):* 0

| # | line | claim (tail) | cited test | verdict |
|---|---|---|---|---|
| N33 | 1627 | …with no free parameter | `test_the_four_graviton_zeros_are_the_printed_four` | **PART** |
| N34 | 1629 | …he uncertainty of the 11.970.05 that :bottom reads from the two reported candidates with assumed errors | `test_the_measured_second_mode_fixes_the_bottom` | **OK** |
| N35 | 1631 | …e M^15.08, a level that no condition fixes, and with the bottom at 12 its first mode would lie at 82~GeV | `test_the_free_scale_of_the_two_brane_model` | **OK** |
| N36 | 1631 | …ma=0.19, inside the bound 1 that excludes a ghost of the radion, and then puts the bottom at 12.280.02 | `test_the_curvature_term_on_the_infrared_brane` | **OK** |
| N37 | 1639 | …ncertainty a factor 0.5 to 1.5 on the cross sections for the acceptance of spin two and the approximation | `test_the_widths_predicted_at_the_coupling_of_the_fit` | **PART** |
| N38 | 1662 | …ane-localised kinetic terms shift the vector spectrum and can~DHR03. The present data do not discriminate | `test_lyr_gluon_over_graviton` | **BAD** |
| N39 | 1665 | …17.6--17.8 | `test_first_gluon_at_the_background` | **OK** |
| N40 | 1675 | vector zeros 2.4469, 5.5637, 8.6980, 11.8362 and their ratio 2.274 | `test_vector_zeros_against_the_lyr_table` | **OK** |


### Discussion

*Numeric claims (N):* 55 · *formal claims (P):* 146

| # | line | claim (tail) | cited test | verdict |
|---|---|---|---|---|
| N41 | 1776 | …is the horocycle t=^-, of length 2^, at the distance from the next | `test_two_prototiles_keep_their_areas` | **OK** |
| N42 | 1776 | …ht)=(smallmatrix0&1\\1&0smallmatrix)(smallmatrix1&0\\1&1smallmatrix) | `test_unweighted_count_tends_to_a_fixed_fraction` | **OK** |
| N43 | 1778 | …115 in all, so up to the levels computed no fixed set of weights turns a count of its arcs into ^ | `test_equivalent_bond_dimensions` | **PART** |
| N44 | 1778 | …i numbers, and they miss it by about 1/(5\,q^2) for a denominator q, 0.99990/(5\,q^2) at q=F_29 | `test_the_hurwitz_ratio_at_f_29_exactly` | **BAD** |
| N45 | 1778 | Pisot unit: its conjugate lies inside the unit circle, abs(phibar) = phi^-1 | `test_the_three_columns_of_irrational_unimodular_pisot` | **OK** |
| N46 | 1778 | …1+2 of the substitution A AAB, B A; the trace 1, the additive law, is what leaves | `test_trace_three_and_the_shortest_geodesic` | **OK** |
| N47 | 1805 | at most three gap lengths, filling the ring evenly | `test_three_gaps_of_the_marks` | **OK** |
| N48 | 1820 | …6,10\ the boundary of the level touches edges at =1 and =3, and in no other tiling at any level drawn | `test_layer_growth` | **OK** |
| N49 | 1820 | …and is not a fraction, so each gives S only on average, and only with a bond dimension chosen to that end | `test_equivalent_bond_dimensions` | **PART** |
| N50 | 1828 | …f lower order~Hux03, and its ratio to S, 1.59,0.98,1.09,0.98,0.98,1.06,1.01 here, is 0.9998 at =22 | `test_ratio_at_sigma_22_is_unity_to_four_decimals` | **OK** |
| N51 | 1863 | …M\"obius band, one-sided~[4.2]CW6: its normal comes back with the opposite sign | `test_the_diameter_returns_reflected_and_the_band_has_one_face` | **OK** |
| N52 | 1882 | …discrepancy stays below 0.005 | `test_discrepancy_stays_below_half_a_percent` | **OK** |
| N53 | 1905 | …2.44), the logarithmic correction (c+3)/4 of Cardy's formula at c=3 | `test_count_against_the_entropy` | **PART** |
| N54 | 1910 | …s formula~Car86, with a correction of order N: fitted over =3,,9, the slope in S is 0.997 | `test_cardy_slope_of_the_count` | **BAD** |
| N55 | 1910 | …, with ^/n_b algebraic and non-zero, is transcendental by the Gelfond--Schneider theorem~Sch35 | `test_e_to_the_s_is_never_an_integer` | **OK** |
| N56 | 1937 | …more factor , and no new dimension is added | `test_worst_gap_ratio_over_the_first_5000_levels` | **OK** |
| N57 | 1942 | …2, 9.52 for e and 293.6 for | `test_worst_gap_ratio_over_the_first_5000_levels` | **OK** |
| N58 | 1983 | …pentagon of =2(/5) | `test_the_icosahedron_has_three_distances_thirty_edges_and_five_neighbours` | **OK** |
| N59 | 2046 | $\vartheta_3(e^{-\pi})=\pi^{1/4}/\Gamma(3/4)$ | `test_theta3_at_tau_i` | **OK** |
| N60 | 2060 | the integer 12 has weight $10^{-196}$; that form is eliminated | `test_the_integer_12_kills_the_cut` | **OK** |
| N61 | 2064 | …12, the value that W1 identifies as the threshold, is n=2, for every threshold between 0.301 and 0.632 | `test_first_active_level_is_two` | **OK** |
| N62 | 2069 | …+3 long and F_+2 short tiles, is labelled by the unit ^+3=F_+2+F_+3 | `test_bragg_random_level` | **OK** |
| N63 | 2079 | …quarter-turn /2=1.570796, and w(/2)=0.50018 | `test_weight_crossing_is_a_quarter_turn` | **OK** |
| N64 | 2085 | …_n=i^-2n; the two towers of tori meet only at the level 0, where the window torus is the Clifford torus | `test_the_radius_ratio_is_sqrt_one_plus_phi_four_n` | **OK** |
| N65 | 2139 | …falls after, j_1,k/-k=0.2197,0.2331,0.2383,14 | `test_offsets_against_the_printed_column` | **OK** |
| N66 | 2171 | …while S Shannon bits would carry only a fraction 2=0.693 of it | `test_entropy_modes_and_bits` | **OK** |
| N67 | 2227 | …); with the patch and the throat taken in the same dimension, d=4 is the only integer at which they agree | `test_only_four_dimensions_share_the_two_constants` | **OK** |
| N68 | 2244 | …, within 310^-6, which a search of the 2\,469\,348 pairs with p,q200 and 64 does not improve | `test_the_extended_search_does_not_improve_on_20_3_3` | **OK** |
| N69 | 2244 | …x1-x (:inputs), identified with G_N (Imported statement~imp:adscft, item (d) of its proof) | `test_the_layer_counts_are_five_f_odd_minus_four_and_five_l_odd` | **OK** |
| N70 | 2254 | …the local H_0 | `test_lambda_times_s_is_six_pi` | **BAD** |
| N71 | 2254 | …s[test_lambda_times_s_is_six_pi]N. The same curvature measured in the unit u of (F1) reads 380.31 | `test_unit_of_f1` | **BAD** |
| N72 | 2257 | …, with H_0 in place of H_0_^1/2, is 583.09, below it, and rises towards it as the universe expands | `test_the_level_along_lcdm_rises_to_the_asymptote` | **OK** |
| N73 | 2273 | …reconcile, gives 583.40, nearest to 583 and 5.0 standard deviations from it | `test_the_worst_case_is_deci` | **OK** |
| N74 | 2274 | …recision, so it does not favour 584; the local H_0 moves the nearest integer to 583 and excludes that one | `test_desi_against_planck` | **OK** |
| N75 | 2274 | …steps with each other, not with a datum: what singles out is the clock and the additive law, not the data | `test_phi_to_the_s_is_a_unit` | **BAD** |
| N76 | 2289 | …its worldline and covers one of the two halves of the hyperboloid that the antipodal map of W10 exchanges | `test_the_static_patch_is_a_quarter` | **OK** |
| N77 | 2291 | …inverse Gibbons--Hawking temperature grows as ^3/2 | `test_the_entropy_over_the_gibbons_hawking_temperature_is_constant` | **OK** |
| N78 | 2310 | screen radius $R\tanh(\tau/R)$; the diamond levels increase with $\sigma$ | `test_the_diamond_screen_is_r_tanh_tau_over_r` | **OK** |
| N79 | 2317 | …(+1)/2-^/2) Planck times, is one at =-2_(2(-1))=2.53 | `test_the_planck_step_between_levels` | **OK** |
| N80 | 2324 | …For (i)--(iii), see~NC00,Pag93; for (iv), | `test_the_antipodal_map_is_unique` | **OK** |
| N81 | 2346 | conjugate generators translate; equal-proper-time diamonds share one spectrum | `test_the_isometries_of_ds4_keep_one_spectrum` | **OK** |
| N82 | 2353 | …gate by a unitary, without an action of the non-compact group on the finite Hilbert space, as W7 requires | `test_the_isometries_of_ds4_keep_one_spectrum` | **OK** |
| N83 | 2375 | …at the observer | `test_canonical_distance_along_the_tower` | **OK** |
| N84 | 2382 | …thaws to w-0.92 today | `test_cpl_projection` | **OK** |
| N85 | 2388 | …below the bound of trans-Planckian censorship | `test_distance_to_the_measured_lambda` | **PART** |
| N86 | 2393 | …t which the tower of~CW6 begins (:math); there S=/2, half a cell, and below it 2 z^2< z | `test_the_number_of_pi_cells_is_122` | **OK** |
| N87 | 2393 | the constant of the first patch, Lambda(0) = abs(Lambda_5) = 6, which agree only at d=4 | `test_the_number_of_pi_cells_is_122` | **OK** |
| N88 | 2397 | …between its two dimensionful data is one number, _(M_Pl/M)=93.737 | `test_the_number_is_the_top_plus_the_distance_to_the_planck_mass` | **OK** |
| N89 | 2408 | …umber moves to G_N, and the identification of the depth is a further one, not a consequence of the mirror | `test_scales` | **OK** |
| N90 | 2408 | …thrmPl=410^-12, the candidate at 700~GeV would have a width of 10^-21~GeV and no production by fusion | `test_the_two_tops_the_couplings_exclude` | **OK** |
| N91 | 2460 | …ry DOF'', and their entropy must stay below S^3/4, here S(12)^3/4=179.4, for no black hole to form~Ban20 | `test_the_bound_at_the_bottom_and_the_bridges` | **OK** |
| N92 | 2504 | …0.0727 and the bound asks 3.71 | `test_higuchi_threshold_q` | **BAD** |
| N93 | 2513 | $N\simeq E_{\mathrm{UV}}/(\pi M\varphi^{12})$: 3149 modes below 1000 TeV | `test_graviton_modes_below_1000_tev` | **OK** |
| N94 | 2517 | …1.0510^18~GeV, far above it | `test_first_mode` | **BAD** |
| N95 | 2536 | … its stages is fixed by more than one condition, and the conditions hold together only at d=4 with G_N=12 | `test_only_four_dimensions_satisfy_all_four_conditions` | **OK** |

*Formal claims (P), one per mark site — L = declaration present in `lean/TorreKK_LYR_v43.lean`; EXT = name not in this repository's Lean file (declared as a \cite{CW6} artefact):*

- L1705 — quarter_and_half_turn — **L**
- L1725 — pseudosphere_unit_speed — **L**
- L1726 — section_shift_isometry — **L**
- L1730 — ring_ratio — **L**
- L1739 — omega_flow_invariant, worldline_modulus_is_GN, hinge_central_charge — **EXT**
- L1749 — worldline_modulus — **L**
- L1751 — triad_modulus — **L**
- L1753 — bulk_boundary_isometry — **L**
- L1755 — binEntropy_half — **L**
- L1756 — area_quantum_half — **L**
- L1758 — brown_henneaux_three_iff — **L**
- L1765 — single_theory_factorizes — **L**
- L1768 — projection_of_isometry — **L**
- L1770 — idempotent_splits_identity — **L**
- L1773 — fisher_unit_iff — **L**
- L1776 — cusp_metric — **L**
- L1776 — level_step_is_exchange_shift — **L**
- L1776 — fibonacci_substitution_unique — **L**
- L1776 — two_tile_entropy — **L**
- L1778 — tile_count_deviation — **L**
- L1778 — golden_matrix_sq — **L**
- L1778 — golden_square_trace — **L**
- L1789 — closure_each_level — **L**
- L1793 — ring_resolution_is_square — **L**
- L1793 — ring_resolution_irrational — **L**
- L1795 — cardy_saturates_bound — **L**
- L1812 — fibonacci_substitution_unique — **L**
- L1812 — two_tile_entropy — **L**
- L1827 — lattice_tower_tau — **L**
- L1836 — *(bare P, no id)* — **L**
- L1838 — cube_diagonal_kernel — **L**
- L1841 — clifford_square — **L**
- L1842 — clifford_stereographic_torus — **L**
- L1843 — stereographic_meridian_deriv, stereographic_conformal — **L**
- L1850 — closure_each_level — **L**
- L1850 — orthogonal_at_half_turn — **L**
- L1853 — phase_on_cell, phase_on_cell_halfturn_iff — **L**
- L1855 — worldline_modulus — **L**
- L1856 — fibre_half_turn — **L**
- L1861 — half_turn_preserves_fibre_plane, half_turn_reverses_diameter — **L**
- L1874 — ring_resolution_is_square — **L**
- L1878 — golden_pow_fib, ring_resolution_irrational — **L**
- L1885 — cardy_entropy, cardy_is_tower_entropy, cardy_saturates_bound — **L**
- L1887 — closed_string_invariance — **L**
- L1888 — dual_radius_is_loop — **L**
- L1890 — golden_cube_gt_pi — **L**
- L1891 — ring_count_exceeds_bound, ring_count_exceeds_bound_from_three — **L**
- L1893 — area_law_4d_meets_weld_iff — **L**
- L1910 — level_growth_not_power — **L**
- L1910 — witten_finite_rank — **L**
- L1921 — lattice_tower_tau — **L**
- L1921 — closure_each_level — **L**
- L1923 — cusp_metric, pseudosphere_unit_speed, section_shift_isometry, ring_ratio — **L**
- L1934 — golden_irrational, golden_rotation_aperiodic — **L**
- L1934 — rational_step_kernel — **L**
- L1950 — weyl_equidistribution, orbit_connected_part, single_theory_factorizes — **L**
- L1959 — golden_rotation_aperiodic — **L**
- L1966 — hexagonal_contact — **L**
- L1972 — icosahedron_vertex_norm, icosahedron_edges — **L**
- L1974 — icosahedral_kissing — **L**
- L1974 — golden_is_icosahedral_trace — **L**
- L1977 — twelve_of_the_icosahedron — **L**
- L1978 — pisano_orders — **L**
- L1990 — *(bare P, no id)* — **L**
- L1997 — znorm_mul — **L**
- L1998 — znorm_zpow — **L**
- L1999 — bottom_is_lattice_point — **L**
- L2002 — no_unit_below_golden — **L**
- L2006 — conjugate_is_mirror — **L**
- L2009 — weld_time_is_conjugate — **L**
- L2013 — cpt_involution, cpt_preserves_modulus, cpt_swaps_and_fixes — **L**
- L2025 — *(bare P, no id)* — **L**
- L2028 — gauss_normalised_iff, gaussian_integral_one_iff — **L**
- L2030 — fourier_width_iff — **L**
- L2039 — S_acts_as_mirror — **L**
- L2042 — theta_S_law — **L**
- L2062 — window_half_iff — **L**
- L2063 — window_crosses_half — **L**
- L2066 — hubble_below_bulk_crossing — **L**
- L2069 — golden_pow_fib — **L**
- L2071 — golden_rotation_aperiodic, level_step_is_exchange_shift — **L**
- L2085 — tan_eta, level_zero_is_clifford, clifford_square — **L**
- L2085 — swap_is_mirror, S_acts_as_mirror — **L**
- L2085 — stereo_ratio, clifford_stereographic_torus — **L**
- L2085 — antipodal_involution — **L**
- L2085 — J_sq, J_four — **L**
- L2085 — J_lifts_W10 — **L**
- L2085 — J_swaps_moduli — **L**
- L2085 — antipode_is_half_turn, hopf_blind_to_half_turn — **L**
- L2085 — level_zero_is_clifford — **L**
- L2088 — invariant_interval_symmetric — **L**
- L2091 — symmetric_throat_is_clock — **L**
- L2094 — kk_hubble_norm — **L**
- L2095 — mass_level_even_curvature — **L**
- L2096 — two_not_unit — **L**
- L2103 — moduli_slope — **L**
- L2109 — lambda_times_entropy, dS_entropy_law — **L**
- L2113 — gibbons_hawking_entropy — **L**
- L2116 — energy_per_bit_constant — **L**
- L2124 — two_routes_to_six — **L**
- L2128 — dS_entropy_law, throat_six_iff_four, two_routes_to_six — **L**
- L2135 — phase_equals_inverse_dimension_iff — **L**
- L2137 — bessel_zero_mode — **L**
- L2138 — zero_mode_vs_asymptotic — **L**
- L2141 — bottom_twice_lambda_iff — **L**
- L2145 — worldline_modulus — **L**
- L2152 — eisenstein_cube — **L**
- L2159 — area_coefficient_every_level — **L**
- L2174 — einstein_null_contraction — **L**
- L2189 — binEntropy_half, fibre_half_turn, cpt_involution — **L**
- L2205 — closure_each_level — **L**
- L2205 — bulk_boundary_isometry — **L**
- L2244 — area_quantum_half — **L**
- L2244 — pentagon_side_golden — **L**
- L2289 — dS_covers_half_hyperboloid, planar_patch_positive — **EXT**
- L2289 — observer_half_from_norms — **EXT**
- L2289 — fisher_unit_iff — **L**
- L2289 — wick_squares_flip_sign — **L**
- L2310 — diamond_level_iff — **L**
- L2317 — planck_step_level — **L**
- L2324 — mirror_factor_unique, pairing_orthogonal_iff_antisymmetric, antisymmetric_pairing_is_J — **L**
- L2333 — partial_trace_mixed — **L**
- L2333 — page_deficit_factor, smaller_factor_iff, doubled_deficit_le_half — **L**
- L2337 — antipode_commutes — **L**
- L2346 — conj_generator_translates — **L**
- L2369 — window_crosses_half, hubble_below_bulk_crossing — **L**
- L2373 — moduli_slope_below_tcc — **L**
- L2378 — tcc_iff_k — **L**
- L2393 — capacity_exceeded — **L**
- L2393 — flip_level — **L**
- L2437 — mass_is_bottom_information — **L**
- L2450 — mass_is_bottom_information — **L**
- L2451 — *(bare P, no id)* — **L**
- L2460 — bridge_cocycle, bridge_inverse, bridge_compose — **EXT**
- L2485 — area_law_4d_meets_weld_iff — **L**
- L2490 — hubble_lambda — **L**
- L2491 — tower_is_root_lambda — **L**
- L2497 — tower_exponent_half_iff — **L**
- L2500 — higuchi_ratio_level_free — **L**
- L2501 — higuchi_iff_charge — **L**
- L2513 — bessel_J1_zeros — **L**
- L2530 — golden_rotation_aperiodic — **L**
- L2534 — fisher_unit_iff — **L**
- L2536 — capacity_point_eq_G — **L**
- L2536 — throat_six_iff_four — **L**
- L2536 — two_routes_to_six — **L**


### Limitations and future work

*Numeric claims (N):* 4 · *formal claims (P):* 4

| # | line | claim (tail) | cited test | verdict |
|---|---|---|---|---|
| N96 | 2551 | …ales, these levels of activation would give gluon/graviton =^3, against ^5.40 to ^5.62 | `test_gluon_scale_needs_three_levels` | **BAD** |
| N97 | 2555 | … the couplings exclude it as they exclude that top, with a width of at least 0.58~TeV for the second mode | `test_the_variants_of_the_spectrum` | **BAD** |
| N98 | 2561 | …re radius of the bottom, and a factor 9 below the one whose horizon is the five-dimensional Planck length | `test_black_hole_threshold` | **PART** |
| N99 | 2565 | …eter'' and ``Israel junction: the back-reaction of each level'', Remark ``The cumulative back-reaction'') | `test_the_modes_and_the_israel_jump_of_the_back_reaction` | **OK** |

*Formal claims (P), one per mark site — L = declaration present in `lean/TorreKK_LYR_v43.lean`; EXT = name not in this repository's Lean file (declared as a \cite{CW6} artefact):*

- L2565 — shell_tension_determined, israel_jump_determined, backreaction_cumulative — **EXT**
- L2565 — *(bare P, no id)* — **L**
- L2565 — *(bare P, no id)* — **L**
- L2580 — old_symmetrizer_fails — **L**


### Conclusions and summary of results

*Numeric claims (N):* 0 · *formal claims (P):* 1

*Formal claims (P), one per mark site — L = declaration present in `lean/TorreKK_LYR_v43.lean`; EXT = name not in this repository's Lean file (declared as a \cite{CW6} artefact):*

- L2616 — lambda_times_entropy — **L**


### Code and data

*Numeric claims (N):* 0 · *formal claims (P):* 5

*Formal claims (P), one per mark site — L = declaration present in `lean/TorreKK_LYR_v43.lean`; EXT = name not in this repository's Lean file (declared as a \cite{CW6} artefact):*

- L2758 — bessel_J1_zeros — **L**
- L2758 — exp_pi_mul_algebraic_transcendental — **L**
- L2758 — stereographic_meridian_deriv — **L**
- L2758 — dedekindEta, eta_T — **L**
- L2758 — weyl_equidistribution — **L**


### Appendix — Notation

*Numeric claims (N):* 0 · *formal claims (P):* 0

The appendix makes no claim. Its only marks are the two legend entries at L2829
(`\witness{P}, \witness{N}` in the "Criteria and marks" row), which define the classes and
are excluded from the count with the gloss.

## 7. Structural findings

1. **`P*` in the gloss.** L537–538 define `\witness{P*}` in the *Evidence tags* paragraph.
   `witness-contract.md` §6.5 rule 6 says the gloss "never mentions `P*`", and §5 and
   §6.9 say the printed text does not speak of it. This is a device-level deviation, not a
   claim-coverage defect; it is recorded here because it sits at the first mark of the body.
2. **External `P` ids.** Nine `P` sites (18 distinct names, all in `\S\ref{ssec:phys}` and
   `\S\ref{sec:inputs}`) name declarations that are not in `lean/TorreKK_LYR_v43.lean`:
   `spectral_uniqueness`, `tower_first_law`, `H_half_one_bit`, `colour_gap_pos`,
   `tension_welded_to_tower`, `self_dual_charges`, `hubble_descends_tower`,
   `omega_flow_invariant`, `worldline_modulus_is_GN`, `hinge_central_charge`,
   `dS_covers_half_hyperboloid`, `observer_half_from_norms`, `bridge_cocycle`,
   `bridge_inverse`, `bridge_compose`, `shell_tension_determined`,
   `israel_jump_determined`, `backreaction_cumulative`. Most sites say "in `\cite{CW6}`"
   explicitly, and L962 declares this convention ("in this note's Lean module or, where
   their source is cited, in that of `\cite{CW6}`"). The contract's §6.5 prefers an
   external result to be the citation alone (`[P] in~\cite{key}`), not a name in the
   bracket; the divergence is declared in the text, so it is a consistency item, not an
   unresolved witness.
3. **The one contradiction between text and witness** is the Hurwitz ratio (L1778): the
   text states 0.99990, the test asserts 1.00000 and its docstring identifies 0.999902 as a
   float64 cancellation artifact. §6.0 ("the manuscript is king") makes the text the
   judge of a mark; that presupposes the text is right. Here the *test* is right and the
   sentence should be corrected to 1.00000.
4. **The dispersion of correct tests.** Seven of the twelve wrong marks have their correct
   witness one line away in the same section (2.15–2.39, 0.997, 0.0727/3.71, 5.6e-4/1.05e18,
   38.99/0.58, 380.31, 583.88). The failure is one of *binding*, not of coverage:
   the suite checks the number, the bracket points at the neighbouring claim.
5. **No script pointers survive in the body.** The only `scripts/` and `.py` strings are in
   preamble comments and in `\S\ref{sec:code}`, which is the declared code section; the
   round that migrated script pointers left nothing to flag.

## 8. Counts of the matrix, restated

| Verdict | `N` | `P` | total |
|---|---|---|---|
| OK / L (passing witness) | 73 | 208 | **281** |
| PART | 14 | 0 | 14 |
| BAD | 12 | 0 | 12 |
| EXT (declared external, not locally checkable) | 0 | 9 | 9 |
| **Total** | **99** | **217** | **316** |

Unmarked claims: 16 audited; 9 undercited (a test exists), 5 needing a test, 2 prose/classical.
