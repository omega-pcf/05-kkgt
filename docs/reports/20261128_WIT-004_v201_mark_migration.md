# W7 — the v201 mark migration: census, map and applied state

| Field | Value |
|---|---|
| **id** | `WIT-004` |
| **title** | The v201 mark migration — census, target forms and applied state |
| **status** | applied — gates run in the same wave |
| **date** | 2026-11-28 |
| **version** | 1.0 |

**Scope.** `05-kk-golden-throat`, `main.tex` at the W7 base (`d9dec63`, after
waves W1–W6 of `MRG-003`). This report holds the census of every mark of the
v201 body in the author's forms, the target form of each site under
`docs/witness-contract.md` §6, the test identifier each numerical site earned,
and the applied state at the end of the wave. Nothing here is a rule: the rules
are §6 of the contract; this is one repository's measurement and the record of
one pass.

**Method.** The census was taken with a script over `main.tex` before any edit:
every `\tier{…}`, every `\Lean{…}`/`\LeanCW{…}`, every
`sections?~N` and every `\item[W…]` was located by offset, keyed by
`line:column`, and given a target *before* the prose pass. The pass itself ran
as one scripted edit over those keys: a dry run wrote a copy, counted the
classes before and after, and the file was only written when every count
reached its target (0 for the retired forms, 0 for `reproduce`). No blind
substitution was used. The eight `counts:` regions and the selfcite markers are
byte-identical before and after (checked).

## 1. The census, per class

| class | before | after | target form |
|---|--:|--:|---|
| `\tier{P}` | 16 | 0 | `\witness{P}` (the `in~\cite{…}` stays), 14 sites; 1 legend, 1 table row |
| `\tier{P*}` | 28 | 0 | `\witness[names]{P}` for the 22 that carry a Lean list, and for the one whose proposition names it; 3 kept as `\witness{P*}`; 2 in the apparatus |
| `\tier{N}` | 112 | 0 | `\witness[\testref{…}]{N}` (109 sites); 3 removed as no-id-possible |
| `\tier{L}` | 22 | 0 | deleted — the citation stays (citations.md §8.3) |
| `\tier{R}` | 38 | 0 | deleted — the reading stays in the prose |
| `\Lean{…}` | 195 | 0 | `\witness[names]{P}` |
| `\LeanCW{…}` | 9 | 0 | `\witness[names]{P}` + adjacent `\cite{CW6}` where the sentence had none |
| section-pointers | 113 (129 `section~N` tokens) | 0 | `(\testref{…})`, or the id folded into the mark of the same claim |
| caption labels | 4 | 0 | deleted (retired; precedent `cebd4f5`) |
| front-matter `Tiers:` legend | 1 | 0 | the family gloss at the first mark of the body |
| CW6 tag-gloss note | 1 | 0 | the same gloss |
| item labels `\item[Wn (…).]` | 12 | 0 | `\item[\wtag{Wn}{…}.]` |
| manual `thebibliography` | 1 | 0 | `\printbibliography` |
| deprecated shim block | 1 | 0 | removed with its last caller |

Marks after the wave: the generated census in `docs/witness-inventory.md`
counts 324 `\witness` calls in `main.tex` (it excludes comment lines and the
definition), and it was regenerated in this wave. The retired tokens are zero:
`tier{` 0, `Lean{` 0, `LeanCW{` 0, `section~N` 0, `reproduce` 0.

## 2. The section → test map applied

One row per pointer site: the section of the v201 script named there, the test
that this repository's suite runs for that section, and how the id travelled
into the sentence (`fold` = the parenthetical was deleted and the mark of the
same claim carries the id; `paren` = the parenthetical became
`(\testref{…})`; `prose` = the sentence was reworded because no test names
that particular check).

| section | site | test cited | form |
|---:|---|---|---|
| 1 | `main.tex:773` | `test_residual_of_the_j1_fit_is_half_a_percent` | fold |
| 1 | `main.tex:1098` | `test_the_closed_ring_has_a_complex_spectrum_and_the_open_one_does_not` | fold |
| 1 | `main.tex:1120` | `test_dirichlet_lowest_eigenvalue_is_positive` | fold |
| 1 | `main.tex:1142` | `test_dirichlet_lowest_eigenvalue_is_positive` | fold |
| 1 | `main.tex:1174` | `test_error_on_the_ratios` | fold |
| 1 | `main.tex:1179` | `test_one_node_per_level_degrades_the_residual` | fold |
| 1 | `main.tex:1249` | `test_the_ten_moduli_of_clock_24_are_the_divisors_of_144` | fold |
| 1 | `main.tex:1258` | `test_the_closed_ring_has_a_complex_spectrum_and_the_open_one_does_not` | paren |
| 1 | `main.tex:1273` | `test_the_three_spacings_have_the_variance_of_the_ensemble` | fold |
| 1 | `main.tex:1290` | `test_offset_of_j1_zeros_tends_to_one_quarter` | fold |
| 1 | `main.tex:1380` | `test_m_phi_11_is_62_5_gev` | fold |
| 1 | `main.tex:1423` | `test_vector_zeros_against_the_lyr_table` | fold |
| 1 | `main.tex:1446` | `test_second_order_convergence_on_the_golden_grid` | fold |
| 1 | `main.tex:1473` | `test_alternatives_for_the_bottom_level` | fold |
| 1 | `main.tex:1488` | `test_alternatives_for_the_bottom_level` | fold |
| 1 | `main.tex:1516` | `test_sl2z_orders` | fold |
| 1 | `main.tex:1564` | `test_the_ten_moduli_of_clock_24_are_the_divisors_of_144` | fold |
| 1 | `main.tex:1611` | `test_the_lambda_transformation_laws_hold_to_1e_16` | fold |
| 1 | `main.tex:1622` | `test_a_random_scale_lands_within_point_zero_four_of_an_integer_level` | paren |
| 1 | `main.tex:1624` | `test_the_log_pi_of_the_scale_is_the_printed_5_03` | paren |
| 1 | `main.tex:1640` | `test_the_four_graviton_zeros_are_the_printed_four` | fold |
| 1 | `main.tex:1675` | `test_lyr_gluon_over_graviton` | fold |
| 1 | `main.tex:1687` | `test_vector_zeros_against_the_lyr_table` | fold |
| 2 | `main.tex:743` | `test_the_square_torus_has_g3_zero_and_g2_the_gamma_value` | fold |
| 2 | `main.tex:1631` | `test_a_converges_with_the_number_of_exact_zeros` | fold |
| 4 | `main.tex:1006` | `test_the_modes_are_orthogonal_only_in_the_eta_product` | paren |
| 4 | `main.tex:1064` | `test_standard_product_is_not_positive` | fold |
| 4 | `main.tex:1065` | `test_no_other_diagonal_measure_is_reflection_positive` | fold |
| 4 | `main.tex:1081` | `test_the_reflection_carries_one_operator_to_the_other` | fold |
| 5 | `main.tex:1236` | `test_the_arity_reads_the_sum_and_gets_b_to_the_m_plus_its_inverse_plus_one` | fold |
| 5 | `main.tex:1242` | `test_neither_reading_fixes_the_other` | fold |
| 6 | `main.tex:1152` | `test_second_order_convergence_on_the_golden_grid` | fold |
| 7 | `main.tex:2571` | `test_gluon_scale_needs_three_levels` | fold |
| 8 | `main.tex:1269` | `test_probability_of_a_phi_coincidence` | fold |
| 9 | `main.tex:549` | `test_gap_structure_at_n1000` | paren |
| 10 | `main.tex:550` | `test_worst_gap_ratio_over_the_first_5000_levels` | fold |
| 10 | `main.tex:1954` | `test_worst_gap_ratio_over_the_first_5000_levels` | fold |
| 10 | `main.tex:1959` | `test_worst_gap_ratio_over_the_first_5000_levels` | fold |
| 11 | `main.tex:2001` | `test_the_icosahedron_has_three_distances_thirty_edges_and_five_neighbours` | fold |
| 12 | `main.tex:1842` | `test_ratio_at_sigma_22_is_unity_to_four_decimals` | fold |
| 12 | `main.tex:1842` | `test_lattice_points_follow_the_area_on_average` | paren |
| 13 | `main.tex:1878` | `test_diameter_returns_reflected_and_the_band_has_one_face` | fold |
| 14 | `main.tex:1819` | `test_three_gaps_of_the_marks` | fold |
| 14 | `main.tex:1898` | `test_discrepancy_stays_below_half_a_percent` | fold |
| 15 | `main.tex:1922` | `test_count_against_the_entropy` | fold |
| 16 | `main.tex:906` | `test_reconstruction_is_below_one_part_in_ten_thousand` | fold |
| 17 | `main.tex:2274` | `test_unit_of_f1` | fold |
| 18 | `main.tex:2274` | `test_lambda_times_s_is_six_pi` | fold |
| 19 | `main.tex:2158` | `test_offsets_against_the_printed_column` | fold |
| 20 | `main.tex:1484` | `test_the_scale_in_powers_of_two_is_the_printed_8_30` | paren |
| 23 | `main.tex:2017` | `test_powers_of_phi_are_fibonacci_units` | paren |
| 24 | `main.tex:2417` | `test_the_number_is_the_top_plus_the_distance_to_the_planck_mass` | fold |
| 25 | `main.tex:2079` | `test_the_integer_12_kills_the_cut` | fold |
| 26 | `main.tex:2083` | `test_first_active_level_is_two` | fold |
| 27 | `main.tex:2098` | `test_weight_crossing_is_a_quarter_turn` | fold |
| 28 | `main.tex:2061` | `test_the_lambda_transformation_laws_hold_to_1e_16` | fold |
| 28 | `main.tex:2064` | `test_theta3_at_tau_i` | fold |
| 29 | `main.tex:2294` | `test_desi_against_planck` | fold |
| 30 | `main.tex:2428` | `test_scales` | fold |
| 31 | `main.tex:2122` | `test_canonical_slope` | fold |
| 31 | `main.tex:2395` | `test_canonical_distance_along_the_tower` | fold |
| 32 | `main.tex:2293` | `test_the_worst_case_is_deci` | fold |
| 33 | `main.tex:2524` | `test_higuchi_threshold_q` | fold |
| 33 | `main.tex:2533` | `test_graviton_modes_below_1000_tev` | fold |
| 33 | `main.tex:2537` | `test_first_mode` | fold |
| 34 | `main.tex:2402` | `test_cpl_projection` | fold |
| 34 | `main.tex:2408` | `test_distance_to_the_measured_lambda` | fold |
| 35 | `main.tex:2311` | `test_entropy_over_the_gibbons_hawking_temperature_is_constant` | fold |
| 36 | `main.tex:2581` | `test_black_hole_threshold` | fold |
| 37 | `main.tex:1240` | `test_the_measure_that_gives_the_spectrum` | fold |
| 37 | `main.tex:1486` | `test_gluon_background_level` | fold |
| 37 | `main.tex:1678` | `test_first_gluon_at_the_background` | fold |
| 37 | `main.tex:1927` | `test_cardy_slope_of_the_count` | fold |
| 37 | `main.tex:1927` | `test_e_to_the_s_is_never_an_integer` | fold |
| 37 | `main.tex:2190` | `test_entropy_modes_and_bits` | fold |
| 37 | `main.tex:2426` | `test_vector_ratio_depends_only_on_the_depth` | paren |
| 38 | `main.tex:874` | `test_shannon_bit_against_the_area_law` | fold |
| 39 | `main.tex:1826` | `test_boundaries_nest` | caption-delete |
| 40 | `main.tex:1790` | `test_two_prototiles_keep_their_areas` | fold |
| 40 | `main.tex:1790` | `test_unweighted_count_tends_to_a_fixed_fraction` | fold |
| 40 | `main.tex:1792` | `test_equivalent_bond_dimensions` | fold |
| 40 | `main.tex:1792` | `test_unweighted_count_tends_to_a_fixed_fraction` | paren |
| 40 | `main.tex:1834` | `test_pairs_that_give_s_on_average` | paren |
| 40 | `main.tex:2264` | `test_the_extended_search_does_not_improve_on_20_3_3` | fold |
| 40 | `main.tex:2264` | `test_equivalent_bond_dimensions` | paren |
| 41 | `main.tex:1792` | `test_the_hurwitz_ratio_at_f_29_exactly` | fold |
| 42 | `main.tex:1024` | `test_phi_to_the_s_is_a_unit` | fold |
| 42 | `main.tex:1792` | `test_trace_three_and_the_shortest_geodesic` | fold |
| 42 | `main.tex:2027` | `test_weld_time_at_the_bottom` | paren |
| 42 | `main.tex:2088` | `test_bragg_peaks_of_the_fibonacci_chain` | paren |
| 42 | `main.tex:2294` | `test_phi_to_the_s_is_a_unit` | fold |
| 43 | `main.tex:1792` | `test_the_three_columns_of_irrational_unimodular_pisot` | fold |
| 43 | `main.tex:1852` | `test_cube_diagonal_projection` | paren |
| 43 | `main.tex:1951` | `test_rational_step_has_a_kernel` | fold |
| 43 | `main.tex:2088` | `test_bragg_random_level` | fold |
| 45 | `main.tex:2247` | `test_only_four_dimensions_share_the_two_constants` | fold |
| 45 | `main.tex:2277` | `test_the_level_along_lcdm_rises_to_the_asymptote` | fold |
| 45 | `main.tex:2309` | `test_the_static_patch_is_a_quarter` | fold |
| 45 | `main.tex:2413` | `test_the_number_of_pi_cells_is_122` | fold |
| 46 | `main.tex:2104` | `test_radius_ratio_is_sqrt_one_plus_phi_four_n` | fold |
| 47 | `main.tex:2264` | `test_the_layer_six_rate_tends_to_one_over_root_five` | paren |
| 47 | `main.tex:2264` | `test_the_layer_counts_are_five_f_odd_minus_four_and_five_l_odd` | fold |
| 48 | `main.tex:743` | `test_the_double_root_at_five_is_the_inverse_of_two` | fold |
| 49 | `main.tex:2517` | `test_tower_exponents_in_d_dimensions` | fold |
| 49 | `main.tex:2556` | `test_only_four_dimensions_satisfy_all_four_conditions` | fold |
| 49 | `main.tex:2585` | `test_the_modes_and_the_israel_jump_of_the_back_reaction` | fold |
| 50 | `main.tex:1642` | `test_the_measured_second_mode_fixes_the_bottom` | fold |
| 50 | `main.tex:1644` | `test_the_free_scale_of_the_two_brane_model` | fold |
| 50 | `main.tex:1644` | `test_the_curvature_term_on_the_infrared_brane` | fold |
| 50 | `main.tex:1652` | `test_the_widths_predicted_at_the_coupling_of_the_fit` | fold |
| 50 | `main.tex:2428` | `test_the_two_tops_the_couplings_exclude` | fold |
| 50 | `main.tex:2575` | `test_the_variants_of_the_spectrum` | fold |
| 50 | `main.tex:2725` | `test_the_measured_second_mode_fixes_the_bottom` | prose |
| 51 | `main.tex:1218` | `test_three_grades_only_at_four_dimensions` | fold |
| 52 | `main.tex:2330` | `test_the_diamond_screen_is_r_tanh_tau_over_r` | fold |
| 52 | `main.tex:2337` | `test_the_planck_step_between_levels` | fold |
| 52 | `main.tex:2344` | `test_the_antipodal_map_is_unique` | fold |
| 52 | `main.tex:2353` | `test_the_page_deficit_of_a_typical_state` | fold |
| 52 | `main.tex:2357` | `test_the_antipodal_map_and_j` | fold |
| 52 | `main.tex:2366` | `test_the_isometries_of_ds4_keep_one_spectrum` | paren |
| 52 | `main.tex:2373` | `test_the_isometries_of_ds4_keep_one_spectrum` | fold |
| 52 | `main.tex:2413` | `test_the_whole_of_which_the_patch_is_a_factor` | fold |
| 52 | `main.tex:2480` | `test_the_bound_at_the_bottom_and_the_bridges` | fold |

## 3. The census, site by site

The `before` column is the author's form as it stood at the base commit; the
`after` column is the form applied. Line numbers are the base commit's; a
report is a snapshot and does not follow later edits.
| line | before | after | note |
|---|---|---|---|

**tier P — 16 sites**

| `main.tex:264` | `\tier{P}` | `deleted with the legend` | front-matter legend -> gloss at the first mark |
| `main.tex:1013` | `\tier{P}` | `\witness{P}` | in~\cite{...} stays beside the tag |
| `main.tex:1021` | `\tier{P}` | `\witness{P}` | in~\cite{...} stays beside the tag |
| `main.tex:1193` | `\tier{P}` | `\witness[names]{P}` | LeanCW names folded into the tag; the cite stays |
| `main.tex:1280` | `\tier{P}` | `\witness{P}` | in~\cite{...} stays beside the tag |
| `main.tex:1326` | `\tier{P}` | `\witness[names]{P}` | LeanCW names folded into the tag; the cite stays |
| `main.tex:1334` | `\tier{P}` | `\witness[names]{P}` | LeanCW names folded into the tag; the cite stays |
| `main.tex:1527` | `\tier{P}` | `\witness{P}` | in~\cite{...} stays beside the tag |
| `main.tex:1752` | `\tier{P}` | `\witness[names]{P}` | LeanCW names folded into the tag; the cite stays |
| `main.tex:1850` | `\tier{P}` | `\witness{P}` | in~\cite{...} stays beside the tag |
| `main.tex:2008` | `\tier{P}` | `\witness{P}` | in~\cite{...} stays beside the tag |
| `main.tex:2044` | `\tier{P}` | `\witness{P}` | in~\cite{...} stays beside the tag |
| `main.tex:2471` | `\tier{P}` | `\witness{P}` | in~\cite{...} stays beside the tag |
| `main.tex:2585` | `\tier{P}` | `\witness{P}` | status list about CW6; prose keeps the cite |
| `main.tex:2585` | `\tier{P}` | `\witness{P}` | in~\cite{...} stays beside the tag |
| `main.tex:2850` | `\tier{P}` | `notation table row rewritten` | table quoted the retired alphabet |

**tier P\* — 28 sites**

| `main.tex:264` | `\tier{P*}` | `deleted with the legend` | legend -> gloss |
| `main.tex:966` | `\tier{P*}` | `\witness{P*} in prose` | the module now compiles (W4) |
| `main.tex:1052` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:1097` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:1193` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:1201` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:1211` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:1258` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:1317` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:1352` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:1414` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:1433` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:1439` | `\tier{P*}` | `\witness[rs\_scale\_is\_H\_at\_bottom]{P}` | name from the proposition it closes |
| `main.tex:1452` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:1480` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:1502` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:1533` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:1537` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:2104` | `\tier{P*}` | `\witness{P*} (kept)` | no declaration identifiable — reported, not invented |
| `main.tex:2330` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:2344` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:2366` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:2389` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:2470` | `\tier{P*}` | `\witness{P*} (kept)` | no declaration identifiable — reported, not invented |
| `main.tex:2505` | `\tier{P*}` | `\witness{P*} (kept)` | no declaration identifiable — reported, not invented |
| `main.tex:2517` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:2600` | `\tier{P*}` | `\witness[names]{P}` | merged with its adjacent Lean list (W4 compiled) |
| `main.tex:2850` | `\tier{P*}` | `notation table row rewritten` | table quoted the retired alphabet |

**tier N — 112 sites**

| `main.tex:265` | `\tier{N}` | `deleted with the legend` |  |
| `main.tex:550` | `\tier{N}` | `\witness[\testref{test_worst_gap_ratio_over_the_first_5000_levels}]{N}` |  |
| `main.tex:743` | `\tier{N}` | `\witness[\testref{test_the_square_torus_has_g3_zero_and_g2_the_gamma_value}]{N}` |  |
| `main.tex:743` | `\tier{N}` | `\witness[\testref{test_the_double_root_at_five_is_the_inverse_of_two}]{N}` |  |
| `main.tex:773` | `\tier{N}` | `\witness[\testref{test_residual_of_the_j1_fit_is_half_a_percent}]{N}` |  |
| `main.tex:874` | `\tier{N}` | `\witness[\testref{test_shannon_bit_against_the_area_law}]{N}` |  |
| `main.tex:906` | `\tier{N}` | `\witness[\testref{test_reconstruction_is_below_one_part_in_ten_thousand}]{N}` |  |
| `main.tex:1024` | `\tier{N}` | `\witness[\testref{test_phi_to_the_s_is_a_unit}]{N}` |  |
| `main.tex:1064` | `\tier{N}` | `\witness[\testref{test_standard_product_is_not_positive}]{N}` |  |
| `main.tex:1065` | `\tier{N}` | `\witness[\testref{test_no_other_diagonal_measure_is_reflection_positive}]{N}` |  |
| `main.tex:1081` | `\tier{N}` | `\witness[\testref{test_the_reflection_carries_one_operator_to_the_other}]{N}` |  |
| `main.tex:1098` | `\tier{N}` | `\witness[\testref{test_the_closed_ring_has_a_complex_spectrum_and_the_open_one_does_not}]{N}` |  |
| `main.tex:1120` | `\tier{N}` | `\witness[\testref{test_dirichlet_lowest_eigenvalue_is_positive}]{N}` |  |
| `main.tex:1142` | `\tier{N}` | `\witness[\testref{test_dirichlet_lowest_eigenvalue_is_positive}]{N}` |  |
| `main.tex:1151` | `\tier{N}` | `\witness[\testref{test_second_order_convergence_on_the_golden_grid}]{N}` |  |
| `main.tex:1174` | `\tier{N}` | `\witness[\testref{test_error_on_the_ratios}]{N}` |  |
| `main.tex:1179` | `\tier{N}` | `\witness[\testref{test_one_node_per_level_degrades_the_residual}]{N}` |  |
| `main.tex:1218` | `\tier{N}` | `\witness[\testref{test_three_grades_only_at_four_dimensions}]{N}` |  |
| `main.tex:1236` | `\tier{N}` | `\witness[\testref{test_the_arity_reads_the_sum_and_gets_b_to_the_m_plus_its_inverse_plus_one}]{N}` |  |
| `main.tex:1241` | `\tier{N}` | `\witness[\testref{test_the_measure_that_gives_the_spectrum}]{N}` |  |
| `main.tex:1242` | `\tier{N}` | `\witness[\testref{test_neither_reading_fixes_the_other}]{N}` |  |
| `main.tex:1249` | `\tier{N}` | `\witness[\testref{test_the_ten_moduli_of_clock_24_are_the_divisors_of_144}]{N}` |  |
| `main.tex:1258` | `\tier{N}` | `\witness[D\_conjugated\_hop\_is\_one]{P} (\testref{...})` | P mark + test, DEC-001 form |
| `main.tex:1269` | `\tier{N}` | `\witness[\testref{test_probability_of_a_phi_coincidence}]{N}` |  |
| `main.tex:1273` | `\tier{N}` | `\witness[\testref{test_the_three_spacings_have_the_variance_of_the_ensemble}]{N}` |  |
| `main.tex:1281` | `\tier{N}` | `deleted` | F1's own measurement, not a check of ours — no-id-possible |
| `main.tex:1289` | `\tier{N}` | `\witness[\testref{test_offset_of_j1_zeros_tends_to_one_quarter}]{N}` |  |
| `main.tex:1316` | `\tier{N}` | `deleted` | no test asserts the Lenz relation 6 pi^5 = 1836.12 — no-id-possible |
| `main.tex:1380` | `\tier{N}` | `\witness[\testref{test_m_phi_11_is_62_5_gev}]{N}` |  |
| `main.tex:1423` | `\tier{N}` | `\witness[\testref{test_vector_zeros_against_the_lyr_table}]{N}` |  |
| `main.tex:1446` | `\tier{N}` | `\witness[\testref{test_second_order_convergence_on_the_golden_grid}]{N}` |  |
| `main.tex:1473` | `\tier{N}` | `\witness[\testref{test_alternatives_for_the_bottom_level}]{N}` |  |
| `main.tex:1486` | `\tier{N}` | `\witness[\testref{test_gluon_background_level}]{N}` |  |
| `main.tex:1488` | `\tier{N}` | `\witness[\testref{test_alternatives_for_the_bottom_level}]{N}` |  |
| `main.tex:1517` | `\tier{N}` | `\witness[\testref{test_sl2z_orders}]{N}` |  |
| `main.tex:1564` | `\tier{N}` | `\witness[\testref{test_the_ten_moduli_of_clock_24_are_the_divisors_of_144}]{N}` |  |
| `main.tex:1610` | `\tier{N}` | `\witness[\testref{test_the_lambda_transformation_laws_hold_to_1e_16}]{N}` |  |
| `main.tex:1631` | `\tier{N}` | `\witness[\testref{test_a_converges_with_the_number_of_exact_zeros}]{N}` |  |
| `main.tex:1640` | `\tier{N}` | `\witness[\testref{test_the_four_graviton_zeros_are_the_printed_four}]{N}` |  |
| `main.tex:1642` | `\tier{N}` | `\witness[\testref{test_the_measured_second_mode_fixes_the_bottom}]{N}` |  |
| `main.tex:1644` | `\tier{N}` | `\witness[\testref{test_the_free_scale_of_the_two_brane_model}]{N}` |  |
| `main.tex:1644` | `\tier{N}` | `\witness[\testref{test_the_curvature_term_on_the_infrared_brane}]{N}` |  |
| `main.tex:1652` | `\tier{N}` | `\witness[\testref{test_the_widths_predicted_at_the_coupling_of_the_fit}]{N}` |  |
| `main.tex:1675` | `\tier{N}` | `\witness[\testref{test_lyr_gluon_over_graviton}]{N}` |  |
| `main.tex:1678` | `\tier{N}` | `\witness[\testref{test_first_gluon_at_the_background}]{N}` |  |
| `main.tex:1688` | `\tier{N}` | `\witness[\testref{test_vector_zeros_against_the_lyr_table}]{N}` |  |
| `main.tex:1790` | `\tier{N}` | `\witness[\testref{test_two_prototiles_keep_their_areas}]{N}` |  |
| `main.tex:1790` | `\tier{N}` | `\witness[\testref{test_unweighted_count_tends_to_a_fixed_fraction}]{N}` |  |
| `main.tex:1792` | `\tier{N}` | `\witness[\testref{test_equivalent_bond_dimensions}]{N}` |  |
| `main.tex:1792` | `\tier{N}` | `\witness[\testref{test_the_hurwitz_ratio_at_f_29_exactly}]{N}` |  |
| `main.tex:1792` | `\tier{N}` | `\witness[\testref{test_the_three_columns_of_irrational_unimodular_pisot}]{N}` |  |
| `main.tex:1792` | `\tier{N}` | `\witness[\testref{test_trace_three_and_the_shortest_geodesic}]{N}` |  |
| `main.tex:1819` | `\tier{N}` | `\witness[\testref{test_three_gaps_of_the_marks}]{N}` |  |
| `main.tex:1834` | `\tier{N}` | `\witness[\testref{test_layer_growth}]{N}` |  |
| `main.tex:1834` | `\tier{N}` | `\witness[\testref{test_equivalent_bond_dimensions}]{N}` |  |
| `main.tex:1842` | `\tier{N}` | `\witness[\testref{test_ratio_at_sigma_22_is_unity_to_four_decimals}]{N}` |  |
| `main.tex:1879` | `\tier{N}` | `\witness[\testref{test_diameter_returns_reflected_and_the_band_has_one_face}]{N}` |  |
| `main.tex:1898` | `\tier{N}` | `\witness[\testref{test_discrepancy_stays_below_half_a_percent}]{N}` |  |
| `main.tex:1922` | `\tier{N}` | `\witness[\testref{test_count_against_the_entropy}]{N}` |  |
| `main.tex:1927` | `\tier{N}` | `\witness[\testref{test_cardy_slope_of_the_count}]{N}` |  |
| `main.tex:1927` | `\tier{N}` | `\witness[\testref{test_e_to_the_s_is_never_an_integer}]{N}` |  |
| `main.tex:1951` | `\tier{N}` | `\witness[\testref{test_rational_step_has_a_kernel}]{N}` |  |
| `main.tex:1954` | `\tier{N}` | `\witness[\testref{test_worst_gap_ratio_over_the_first_5000_levels}]{N}` |  |
| `main.tex:1959` | `\tier{N}` | `\witness[\testref{test_worst_gap_ratio_over_the_first_5000_levels}]{N}` |  |
| `main.tex:2001` | `\tier{N}` | `\witness[\testref{test_the_icosahedron_has_three_distances_thirty_edges_and_five_neighbours}]{N}` |  |
| `main.tex:2061` | `\tier{N}` | `\witness[\testref{test_the_lambda_transformation_laws_hold_to_1e_16}]{N}` |  |
| `main.tex:2065` | `\tier{N}` | `\witness[\testref{test_theta3_at_tau_i}]{N}` |  |
| `main.tex:2079` | `\tier{N}` | `\witness[\testref{test_the_integer_12_kills_the_cut}]{N}` |  |
| `main.tex:2083` | `\tier{N}` | `\witness[\testref{test_first_active_level_is_two}]{N}` |  |
| `main.tex:2088` | `\tier{N}` | `\witness[\testref{test_bragg_random_level}]{N}` |  |
| `main.tex:2098` | `\tier{N}` | `\witness[\testref{test_weight_crossing_is_a_quarter_turn}]{N}` |  |
| `main.tex:2104` | `\tier{N}` | `\witness[\testref{test_radius_ratio_is_sqrt_one_plus_phi_four_n}]{N}` |  |
| `main.tex:2122` | `\tier{N}` | `\witness[\testref{test_canonical_slope}]{N}` |  |
| `main.tex:2158` | `\tier{N}` | `\witness[\testref{test_offsets_against_the_printed_column}]{N}` |  |
| `main.tex:2191` | `\tier{N}` | `\witness[\testref{test_entropy_modes_and_bits}]{N}` |  |
| `main.tex:2247` | `\tier{N}` | `\witness[\testref{test_only_four_dimensions_share_the_two_constants}]{N}` |  |
| `main.tex:2264` | `\tier{N}` | `\witness[\testref{test_the_extended_search_does_not_improve_on_20_3_3}]{N}` |  |
| `main.tex:2264` | `\tier{N}` | `\witness[\testref{test_the_layer_counts_are_five_f_odd_minus_four_and_five_l_odd}]{N}` |  |
| `main.tex:2274` | `\tier{N}` | `\witness[\testref{test_lambda_times_s_is_six_pi}]{N}` |  |
| `main.tex:2274` | `\tier{N}` | `\witness[\testref{test_unit_of_f1}]{N}` |  |
| `main.tex:2277` | `\tier{N}` | `\witness[\testref{test_the_level_along_lcdm_rises_to_the_asymptote}]{N}` |  |
| `main.tex:2293` | `\tier{N}` | `\witness[\testref{test_the_worst_case_is_deci}]{N}` |  |
| `main.tex:2294` | `\tier{N}` | `\witness[\testref{test_desi_against_planck}]{N}` |  |
| `main.tex:2294` | `\tier{N}` | `\witness[\testref{test_phi_to_the_s_is_a_unit}]{N}` |  |
| `main.tex:2309` | `\tier{N}` | `\witness[\testref{test_the_static_patch_is_a_quarter}]{N}` |  |
| `main.tex:2311` | `\tier{N}` | `\witness[\testref{test_entropy_over_the_gibbons_hawking_temperature_is_constant}]{N}` |  |
| `main.tex:2330` | `\tier{N}` | `\witness[\testref{test_the_diamond_screen_is_r_tanh_tau_over_r}]{N}` |  |
| `main.tex:2337` | `\tier{N}` | `\witness[\testref{test_the_planck_step_between_levels}]{N}` |  |
| `main.tex:2344` | `\tier{N}` | `\witness[\testref{test_the_antipodal_map_is_unique}]{N}` |  |
| `main.tex:2353` | `\tier{N}` | `\witness[\testref{test_the_page_deficit_of_a_typical_state}]{N}` |  |
| `main.tex:2357` | `\tier{N}` | `\witness[\testref{test_the_antipodal_map_and_j}]{N}` |  |
| `main.tex:2366` | `\tier{N}` | `\witness[\testref{test_the_isometries_of_ds4_keep_one_spectrum}]{N}` |  |
| `main.tex:2373` | `\tier{N}` | `\witness[\testref{test_the_isometries_of_ds4_keep_one_spectrum}]{N}` |  |
| `main.tex:2395` | `\tier{N}` | `\witness[\testref{test_canonical_distance_along_the_tower}]{N}` |  |
| `main.tex:2402` | `\tier{N}` | `\witness[\testref{test_cpl_projection}]{N}` |  |
| `main.tex:2408` | `\tier{N}` | `\witness[\testref{test_distance_to_the_measured_lambda}]{N}` |  |
| `main.tex:2413` | `\tier{N}` | `\witness[\testref{test_the_number_of_pi_cells_is_122}]{N}` |  |
| `main.tex:2413` | `\tier{N}` | `\witness[\testref{test_the_whole_of_which_the_patch_is_a_factor}]{N}` |  |
| `main.tex:2417` | `\tier{N}` | `\witness[\testref{test_the_number_is_the_top_plus_the_distance_to_the_planck_mass}]{N}` |  |
| `main.tex:2428` | `\tier{N}` | `\witness[\testref{test_scales}]{N}` |  |
| `main.tex:2428` | `\tier{N}` | `\witness[\testref{test_the_two_tops_the_couplings_exclude}]{N}` |  |
| `main.tex:2480` | `\tier{N}` | `\witness[\testref{test_the_bound_at_the_bottom_and_the_bridges}]{N}` |  |
| `main.tex:2524` | `\tier{N}` | `\witness[\testref{test_higuchi_threshold_q}]{N}` |  |
| `main.tex:2533` | `\tier{N}` | `\witness[\testref{test_graviton_modes_below_1000_tev}]{N}` |  |
| `main.tex:2537` | `\tier{N}` | `\witness[\testref{test_first_mode}]{N}` |  |
| `main.tex:2556` | `\tier{N}` | `\witness[\testref{test_only_four_dimensions_satisfy_all_four_conditions}]{N}` |  |
| `main.tex:2571` | `\tier{N}` | `\witness[\testref{test_gluon_scale_needs_three_levels}]{N}` |  |
| `main.tex:2575` | `\tier{N}` | `\witness[\testref{test_the_variants_of_the_spectrum}]{N}` |  |
| `main.tex:2581` | `\tier{N}` | `\witness[\testref{test_black_hole_threshold}]{N}` |  |
| `main.tex:2585` | `\tier{N}` | `deleted` | status list about CW6 — no-id-possible; prose keeps the cite |
| `main.tex:2585` | `\tier{N}` | `\witness[\testref{test_the_modes_and_the_israel_jump_of_the_back_reaction}]{N}` |  |
| `main.tex:2850` | `\tier{N}` | `table row rewritten` |  |

**tier L — 22 sites**

| `main.tex:265` | `\tier{L}` | `deleted with the legend` |  |
| `main.tex:958` | `\tier{L}` | `prose: "the classical results cited where they are used"` |  |
| `main.tex:1030` | `\tier{L}` | `deleted` | citations.md §8.3: the citation stays, the class does not |
| `main.tex:1123` | `\tier{L}` | `deleted` | citations.md §8.3: the citation stays, the class does not |
| `main.tex:1149` | `\tier{L}` | `deleted; the clause reworded with its citation` |  |
| `main.tex:1201` | `\tier{L}` | `deleted; the clause reworded with its citation` |  |
| `main.tex:1282` | `\tier{L}` | `deleted` | citations.md §8.3: the citation stays, the class does not |
| `main.tex:1288` | `\tier{L}` | `deleted; the clause reworded with its citation` |  |
| `main.tex:1294` | `\tier{L}` | `deleted` | citations.md §8.3: the citation stays, the class does not |
| `main.tex:1438` | `\tier{L}` | `deleted` | citations.md §8.3: the citation stays, the class does not |
| `main.tex:1517` | `\tier{L}` | `deleted` | citations.md §8.3: the citation stays, the class does not |
| `main.tex:1553` | `\tier{L}` | `deleted; the clause reworded with its citation` |  |
| `main.tex:1560` | `\tier{L}` | `deleted; the clause reworded with its citation` |  |
| `main.tex:1865` | `\tier{L}` | `deleted` | citations.md §8.3: the citation stays, the class does not |
| `main.tex:2010` | `\tier{L}` | `deleted` | citations.md §8.3: the citation stays, the class does not |
| `main.tex:2064` | `\tier{L}` | `deleted` | citations.md §8.3: the citation stays, the class does not |
| `main.tex:2104` | `\tier{L}` | `deleted` | citations.md §8.3: the citation stays, the class does not |
| `main.tex:2344` | `\tier{L}` | `deleted; the clause reworded with its citation` |  |
| `main.tex:2408` | `\tier{L}` | `deleted` | citations.md §8.3: the citation stays, the class does not |
| `main.tex:2517` | `\tier{L}` | `deleted` | citations.md §8.3: the citation stays, the class does not |
| `main.tex:2585` | `\tier{L}` | `absorbed: "the junction condition is cited"` |  |
| `main.tex:2850` | `\tier{L}` | `table row rewritten` |  |

**tier R — 38 sites**

| `main.tex:265` | `\tier{R}` | `deleted with the legend` |  |
| `main.tex:355` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:698` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:1218` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:1242` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:1246` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:1273` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:1525` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:1574` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:1700` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:1706` | `\tier{R}` | `deleted` | prose: "carries no mark" |
| `main.tex:1719` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2000` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2090` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2225` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2225` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2251` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2258` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2264` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2264` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2264` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2264` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2309` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2337` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2355` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2357` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2373` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2387` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2438` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2449` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2470` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2480` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2548` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2554` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2556` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2556` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2636` | `\tier{R}` | `deleted` | prose only; the reading stays in the sentence |
| `main.tex:2850` | `\tier{R}` | `table row rewritten` |  |

**Lean — 195 sites**

| `main.tex:328` | `\Lean{fisher\_time\_eq\_decoherence\_iff}` | `\witness[fisher\_time\_eq\_decoherence\_iff]{P}` |  |
| `main.tex:329` | `\Lean{binEntropy\_half}` | `\witness[binEntropy\_half]{P}` |  |
| `main.tex:330` | `\Lean{fisher\_unit\_iff}` | `\witness[fisher\_unit\_iff]{P}` |  |
| `main.tex:390` | `\Lean{exp\_pi\_transcendental, golden\_isAlgebraic, log\_golden\_div\_pi\_irrational}` | `\witness[exp\_pi\_transcendental, golden\_isAlgebraic, log\_golden\_div\_pi\_irrational]{P}` |  |
| `main.tex:743` | `\Lean{golden\_is\_half\_mod\_five}` | `\witness[golden\_is\_half\_mod\_five]{P}` |  |
| `main.tex:846` | `\Lean{bessel\_J1\_zeros}` | `\witness[bessel\_J1\_zeros]{P}` |  |
| `main.tex:849` | `\Lean{exp\_pi\_mul\_algebraic\_transcendental, exp\_pi\_transcendental, level\_growth\_not\_power}` | `\witness[exp\_pi\_mul\_algebraic\_transcendental, exp\_pi\_transcendental, level\_growth\_not\_power]{P}` |  |
| `main.tex:852` | `\Lean{stereographic\_meridian\_deriv}` | `\witness[stereographic\_meridian\_deriv]{P}` |  |
| `main.tex:855` | `\Lean{dedekindEta, eta\_T}` | `\witness[dedekindEta, eta\_T]{P}` |  |
| `main.tex:858` | `\Lean{weyl\_equidistribution}` | `\witness[weyl\_equidistribution]{P}` |  |
| `main.tex:876` | `\Lean{area\_quantum\_half\_iff}` | `\witness[area\_quantum\_half\_iff]{P}` |  |
| `main.tex:939` | `\Lean{wick\_squares\_flip\_sign}` | `\witness[wick\_squares\_flip\_sign]{P}` |  |
| `main.tex:952` | `\Lean{area\_law\_4d\_meets\_weld\_iff, capacity\_exceeded}` | `\witness[area\_law\_4d\_meets\_weld\_iff, capacity\_exceeded]{P}` |  |
| `main.tex:952` | `\Lean{dS\_entropy\_law, throat\_six\_iff\_four, two\_routes\_to\_six}` | `\witness[dS\_entropy\_law, throat\_six\_iff\_four, two\_routes\_to\_six]{P}` |  |
| `main.tex:952` | `\Lean{flip\_level}` | `\witness[flip\_level]{P}` |  |
| `main.tex:1022` | `\Lean{log\_golden\_lt\_half}` | `\witness[log\_golden\_lt\_half]{P}` |  |
| `main.tex:1031` | `\Lean{throat\_einstein\_space}` | `\witness[throat\_einstein\_space]{P}` |  |
| `main.tex:1032` | `\Lean{einstein\_null\_contraction}` | `\witness[einstein\_null\_contraction]{P}` |  |
| `main.tex:1052` | `\Lean{eta\_symmetrizes, eta\_eq\_exp\_fourA, D\_sq\_eq\_eta, D\_conjugated\_hops\_equal}` | `\witness[eta\_symmetrizes, eta\_eq\_exp\_fourA, D\_sq\_eq\_eta, D\_conjugated\_hops\_equal]{P}` |  |
| `main.tex:1073` | `\Lean{half\_gt\_quarter}` | `\witness[half\_gt\_quarter]{P}` |  |
| `main.tex:1082` | `\Lean{eta\_reflected\_symmetrizes}` | `\witness[eta\_reflected\_symmetrizes]{P}` |  |
| `main.tex:1093` | `\Lean{log\_golden\_lt\_half}` | `\witness[log\_golden\_lt\_half]{P}` |  |
| `main.tex:1097` | `\Lean{bloch\_complexified, bloch\_factor\_is\_hop, bloch\_factor\_is\_hop\_inv, ring\_constant\_mode, ring\_mode\_below\_BF}` | `\witness[bloch\_complexified, bloch\_factor\_is\_hop, bloch\_factor\_is\_hop\_inv, ring\_constant\_mode, ring\_mode\_below\_BF]{P}` |  |
| `main.tex:1153` | `\Lean{bessel\_J1\_zeros}` | `\witness[bessel\_J1\_zeros]{P}` |  |
| `main.tex:1194` | `\Lean{sq\_add\_inv\_sq}` | `\witness[sq\_add\_inv\_sq]{P}` |  |
| `main.tex:1202` | `\Lean{phase\_of\_dimension, phase\_quarter\_iff, phase\_from\_arity}` | `\witness[phase\_of\_dimension, phase\_quarter\_iff, phase\_from\_arity]{P}` |  |
| `main.tex:1211` | `\Lean{screen\_grades\_iff, hodge\_intertwiner\_real\_to\_one}` | `\witness[screen\_grades\_iff, hodge\_intertwiner\_real\_to\_one]{P}` |  |
| `main.tex:1258` | `\Lean{D\_conjugated\_hop\_is\_one}` | `\witness[D\_conjugated\_hop\_is\_one]{P}` |  |
| `main.tex:1289` | `\Lean{bessel\_J1\_zeros}` | `\witness[bessel\_J1\_zeros]{P}` |  |
| `main.tex:1317` | `\Lean{certainty\_principle, log\_from\_scale}` | `\witness[certainty\_principle, log\_from\_scale]{P}` |  |
| `main.tex:1346` | `\Lean{tension\_times\_entropy\_const}` | `\witness[tension\_times\_entropy\_const]{P}` |  |
| `main.tex:1352` | `\Lean{additive\_law\_forces\_golden}` | `\witness[additive\_law\_forces\_golden]{P}` |  |
| `main.tex:1414` | `\Lean{rs\_warp\_is\_golden, rs\_depth\_is\_levels, rs\_scale\_is\_H\_at\_bottom, rs\_kpir\_from\_uv}` | `\witness[rs\_warp\_is\_golden, rs\_depth\_is\_levels, rs\_scale\_is\_H\_at\_bottom, rs\_kpir\_from\_uv]{P}` |  |
| `main.tex:1433` | `\Lean{scale\_operator\_at\_bottom}` | `\witness[scale\_operator\_at\_bottom]{P}` |  |
| `main.tex:1452` | `\Lean{lattice\_radius\_conjugate}` | `\witness[lattice\_radius\_conjugate]{P}` |  |
| `main.tex:1481` | `\Lean{golden\_valuation\_on\_tower, two\_adic\_is\_level}` | `\witness[golden\_valuation\_on\_tower, two\_adic\_is\_level]{P}` |  |
| `main.tex:1502` | `\Lean{golden\_eq\_two\_cos\_pi\_div\_five, golden\_self\_reference}` | `\witness[golden\_eq\_two\_cos\_pi\_div\_five, golden\_self\_reference]{P}` |  |
| `main.tex:1518` | `\Lean{pisano\_orders, modular\_orders}` | `\witness[pisano\_orders, modular\_orders]{P}` |  |
| `main.tex:1528` | `\Lean{fibre\_half\_turn}` | `\witness[fibre\_half\_turn]{P}` |  |
| `main.tex:1533` | `\Lean{exponent\_angle\_radius, angle\_has\_modulus\_one}` | `\witness[exponent\_angle\_radius, angle\_has\_modulus\_one]{P}` |  |
| `main.tex:1537` | `\Lean{spectral\_angle\_ratio}` | `\witness[spectral\_angle\_ratio]{P}` |  |
| `main.tex:1545` | `\Lean{critical\_dimension}` | `\witness[critical\_dimension]{P}` |  |
| `main.tex:1549` | `\Lean{eta\_T, partition\_T\_invariant}` | `\witness[eta\_T, partition\_T\_invariant]{P}` |  |
| `main.tex:1553` | `\Lean{eta\_T, eta\_power\_T\_phase}` | `\witness[eta\_T, eta\_power\_T\_phase]{P}` |  |
| `main.tex:1560` | `\Lean{euler\_char\_amalgam, modular\_orders, twelve\_of\_the\_icosahedron}` | `\witness[euler\_char\_amalgam, modular\_orders, twelve\_of\_the\_icosahedron]{P}` |  |
| `main.tex:1564` | `\Lean{half\_turn\_of\_clock24, not\_half\_turn\_of\_clock20}` | `\witness[half\_turn\_of\_clock24, not\_half\_turn\_of\_clock20]{P}` |  |
| `main.tex:1597` | `\Lean{pairing\_FP\_modulus\_half}` | `\witness[pairing\_FP\_modulus\_half]{P}` |  |
| `main.tex:1600` | `\Lean{crossing\_group\_mod\_two}` | `\witness[crossing\_group\_mod\_two]{P}` |  |
| `main.tex:1607` | `\Lean{crossing\_point\_half}` | `\witness[crossing\_point\_half]{P}` |  |
| `main.tex:1610` | `\Lean{pairing\_FP\_modulus\_half}` | `\witness[pairing\_FP\_modulus\_half]{P}` |  |
| `main.tex:1614` | `\Lean{flip\_level}` | `\witness[flip\_level]{P}` |  |
| `main.tex:1718` | `\Lean{quarter\_and\_half\_turn}` | `\witness[quarter\_and\_half\_turn]{P}` |  |
| `main.tex:1738` | `\Lean{pseudosphere\_unit\_speed}` | `\witness[pseudosphere\_unit\_speed]{P}` |  |
| `main.tex:1739` | `\Lean{section\_shift\_isometry}` | `\witness[section\_shift\_isometry]{P}` |  |
| `main.tex:1743` | `\Lean{ring\_ratio}` | `\witness[ring\_ratio]{P}` |  |
| `main.tex:1763` | `\Lean{worldline\_modulus}` | `\witness[worldline\_modulus]{P}` |  |
| `main.tex:1765` | `\Lean{triad\_modulus}` | `\witness[triad\_modulus]{P}` |  |
| `main.tex:1767` | `\Lean{bulk\_boundary\_isometry}` | `\witness[bulk\_boundary\_isometry]{P}` |  |
| `main.tex:1769` | `\Lean{binEntropy\_half}` | `\witness[binEntropy\_half]{P}` |  |
| `main.tex:1770` | `\Lean{area\_quantum\_half}` | `\witness[area\_quantum\_half]{P}` |  |
| `main.tex:1772` | `\Lean{brown\_henneaux\_three\_iff}` | `\witness[brown\_henneaux\_three\_iff]{P}` |  |
| `main.tex:1779` | `\Lean{single\_theory\_factorizes}` | `\witness[single\_theory\_factorizes]{P}` |  |
| `main.tex:1782` | `\Lean{projection\_of\_isometry}` | `\witness[projection\_of\_isometry]{P}` |  |
| `main.tex:1784` | `\Lean{idempotent\_splits\_identity}` | `\witness[idempotent\_splits\_identity]{P}` |  |
| `main.tex:1787` | `\Lean{fisher\_unit\_iff}` | `\witness[fisher\_unit\_iff]{P}` |  |
| `main.tex:1790` | `\Lean{cusp\_metric}` | `\witness[cusp\_metric]{P}` |  |
| `main.tex:1790` | `\Lean{level\_step\_is\_exchange\_shift}` | `\witness[level\_step\_is\_exchange\_shift]{P}` |  |
| `main.tex:1790` | `\Lean{fibonacci\_substitution\_unique}` | `\witness[fibonacci\_substitution\_unique]{P}` |  |
| `main.tex:1790` | `\Lean{two\_tile\_entropy}` | `\witness[two\_tile\_entropy]{P}` |  |
| `main.tex:1792` | `\Lean{tile\_count\_deviation}` | `\witness[tile\_count\_deviation]{P}` |  |
| `main.tex:1792` | `\Lean{golden\_matrix\_sq}` | `\witness[golden\_matrix\_sq]{P}` |  |
| `main.tex:1792` | `\Lean{golden\_square\_trace}` | `\witness[golden\_square\_trace]{P}` |  |
| `main.tex:1803` | `\Lean{closure\_each\_level}` | `\witness[closure\_each\_level]{P}` |  |
| `main.tex:1807` | `\Lean{ring\_resolution\_is\_square}` | `\witness[ring\_resolution\_is\_square]{P}` |  |
| `main.tex:1807` | `\Lean{ring\_resolution\_irrational}` | `\witness[ring\_resolution\_irrational]{P}` |  |
| `main.tex:1809` | `\Lean{cardy\_saturates\_bound}` | `\witness[cardy\_saturates\_bound]{P}` |  |
| `main.tex:1826` | `\Lean{fibonacci\_substitution\_unique}` | `\witness[fibonacci\_substitution\_unique]{P}` |  |
| `main.tex:1826` | `\Lean{two\_tile\_entropy}` | `\witness[two\_tile\_entropy]{P}` |  |
| `main.tex:1841` | `\Lean{lattice\_tower\_tau}` | `\witness[lattice\_tower\_tau]{P}` |  |
| `main.tex:1852` | `\Lean{cube\_diagonal\_kernel}` | `\witness[cube\_diagonal\_kernel]{P}` |  |
| `main.tex:1855` | `\Lean{clifford\_square}` | `\witness[clifford\_square]{P}` |  |
| `main.tex:1856` | `\Lean{clifford\_stereographic\_torus}` | `\witness[clifford\_stereographic\_torus]{P}` |  |
| `main.tex:1857` | `\Lean{stereographic\_meridian\_deriv, stereographic\_conformal}` | `\witness[stereographic\_meridian\_deriv, stereographic\_conformal]{P}` |  |
| `main.tex:1865` | `\Lean{closure\_each\_level}` | `\witness[closure\_each\_level]{P}` |  |
| `main.tex:1865` | `\Lean{orthogonal\_at\_half\_turn}` | `\witness[orthogonal\_at\_half\_turn]{P}` |  |
| `main.tex:1868` | `\Lean{phase\_on\_cell, phase\_on\_cell\_halfturn\_iff}` | `\witness[phase\_on\_cell, phase\_on\_cell\_halfturn\_iff]{P}` |  |
| `main.tex:1870` | `\Lean{worldline\_modulus}` | `\witness[worldline\_modulus]{P}` |  |
| `main.tex:1871` | `\Lean{fibre\_half\_turn}` | `\witness[fibre\_half\_turn]{P}` |  |
| `main.tex:1876` | `\Lean{half\_turn\_preserves\_fibre\_plane, half\_turn\_reverses\_diameter}` | `\witness[half\_turn\_preserves\_fibre\_plane, half\_turn\_reverses\_diameter]{P}` |  |
| `main.tex:1890` | `\Lean{ring\_resolution\_is\_square}` | `\witness[ring\_resolution\_is\_square]{P}` |  |
| `main.tex:1894` | `\Lean{golden\_pow\_fib, ring\_resolution\_irrational}` | `\witness[golden\_pow\_fib, ring\_resolution\_irrational]{P}` |  |
| `main.tex:1901` | `\Lean{cardy\_entropy, cardy\_is\_tower\_entropy, cardy\_saturates\_bound}` | `\witness[cardy\_entropy, cardy\_is\_tower\_entropy, cardy\_saturates\_bound]{P}` |  |
| `main.tex:1904` | `\Lean{closed\_string\_invariance}` | `\witness[closed\_string\_invariance]{P}` |  |
| `main.tex:1905` | `\Lean{dual\_radius\_is\_loop}` | `\witness[dual\_radius\_is\_loop]{P}` |  |
| `main.tex:1907` | `\Lean{golden\_cube\_gt\_pi}` | `\witness[golden\_cube\_gt\_pi]{P}` |  |
| `main.tex:1908` | `\Lean{ring\_count\_exceeds\_bound, ring\_count\_exceeds\_bound\_from\_three}` | `\witness[ring\_count\_exceeds\_bound, ring\_count\_exceeds\_bound\_from\_three]{P}` |  |
| `main.tex:1910` | `\Lean{area\_law\_4d\_meets\_weld\_iff}` | `\witness[area\_law\_4d\_meets\_weld\_iff]{P}` |  |
| `main.tex:1927` | `\Lean{level\_growth\_not\_power}` | `\witness[level\_growth\_not\_power]{P}` |  |
| `main.tex:1927` | `\Lean{witten\_finite\_rank}` | `\witness[witten\_finite\_rank]{P}` |  |
| `main.tex:1938` | `\Lean{lattice\_tower\_tau}` | `\witness[lattice\_tower\_tau]{P}` |  |
| `main.tex:1938` | `\Lean{closure\_each\_level}` | `\witness[closure\_each\_level]{P}` |  |
| `main.tex:1940` | `\Lean{cusp\_metric, pseudosphere\_unit\_speed, section\_shift\_isometry, ring\_ratio}` | `\witness[cusp\_metric, pseudosphere\_unit\_speed, section\_shift\_isometry, ring\_ratio]{P}` |  |
| `main.tex:1951` | `\Lean{golden\_irrational, golden\_rotation\_aperiodic}` | `\witness[golden\_irrational, golden\_rotation\_aperiodic]{P}` |  |
| `main.tex:1951` | `\Lean{rational\_step\_kernel}` | `\witness[rational\_step\_kernel]{P}` |  |
| `main.tex:1967` | `\Lean{weyl\_equidistribution, orbit\_connected\_part, single\_theory\_factorizes}` | `\witness[weyl\_equidistribution, orbit\_connected\_part, single\_theory\_factorizes]{P}` |  |
| `main.tex:1977` | `\Lean{golden\_rotation\_aperiodic}` | `\witness[golden\_rotation\_aperiodic]{P}` |  |
| `main.tex:1984` | `\Lean{hexagonal\_contact}` | `\witness[hexagonal\_contact]{P}` |  |
| `main.tex:1990` | `\Lean{icosahedron\_vertex\_norm, icosahedron\_edges}` | `\witness[icosahedron\_vertex\_norm, icosahedron\_edges]{P}` |  |
| `main.tex:1992` | `\Lean{icosahedral\_kissing}` | `\witness[icosahedral\_kissing]{P}` |  |
| `main.tex:1992` | `\Lean{golden\_is\_icosahedral\_trace}` | `\witness[golden\_is\_icosahedral\_trace]{P}` |  |
| `main.tex:1995` | `\Lean{twelve\_of\_the\_icosahedron}` | `\witness[twelve\_of\_the\_icosahedron]{P}` |  |
| `main.tex:1996` | `\Lean{pisano\_orders}` | `\witness[pisano\_orders]{P}` |  |
| `main.tex:2015` | `\Lean{znorm\_mul}` | `\witness[znorm\_mul]{P}` |  |
| `main.tex:2016` | `\Lean{znorm\_zpow}` | `\witness[znorm\_zpow]{P}` |  |
| `main.tex:2017` | `\Lean{bottom\_is\_lattice\_point}` | `\witness[bottom\_is\_lattice\_point]{P}` |  |
| `main.tex:2020` | `\Lean{no\_unit\_below\_golden}` | `\witness[no\_unit\_below\_golden]{P}` |  |
| `main.tex:2024` | `\Lean{conjugate\_is\_mirror}` | `\witness[conjugate\_is\_mirror]{P}` |  |
| `main.tex:2027` | `\Lean{weld\_time\_is\_conjugate}` | `\witness[weld\_time\_is\_conjugate]{P}` |  |
| `main.tex:2031` | `\Lean{cpt\_involution, cpt\_preserves\_modulus, cpt\_swaps\_and\_fixes}` | `\witness[cpt\_involution, cpt\_preserves\_modulus, cpt\_swaps\_and\_fixes]{P}` |  |
| `main.tex:2047` | `\Lean{gauss\_normalised\_iff, gaussian\_integral\_one\_iff}` | `\witness[gauss\_normalised\_iff, gaussian\_integral\_one\_iff]{P}` |  |
| `main.tex:2049` | `\Lean{fourier\_width\_iff}` | `\witness[fourier\_width\_iff]{P}` |  |
| `main.tex:2058` | `\Lean{S\_acts\_as\_mirror}` | `\witness[S\_acts\_as\_mirror]{P}` |  |
| `main.tex:2061` | `\Lean{theta\_S\_law}` | `\witness[theta\_S\_law]{P}` |  |
| `main.tex:2081` | `\Lean{window\_half\_iff}` | `\witness[window\_half\_iff]{P}` |  |
| `main.tex:2082` | `\Lean{window\_crosses\_half}` | `\witness[window\_crosses\_half]{P}` |  |
| `main.tex:2085` | `\Lean{hubble\_below\_bulk\_crossing}` | `\witness[hubble\_below\_bulk\_crossing]{P}` |  |
| `main.tex:2088` | `\Lean{golden\_pow\_fib}` | `\witness[golden\_pow\_fib]{P}` |  |
| `main.tex:2090` | `\Lean{golden\_rotation\_aperiodic, level\_step\_is\_exchange\_shift}` | `\witness[golden\_rotation\_aperiodic, level\_step\_is\_exchange\_shift]{P}` |  |
| `main.tex:2104` | `\Lean{tan\_eta, level\_zero\_is\_clifford, clifford\_square}` | `\witness[tan\_eta, level\_zero\_is\_clifford, clifford\_square]{P}` |  |
| `main.tex:2104` | `\Lean{swap\_is\_mirror, S\_acts\_as\_mirror}` | `\witness[swap\_is\_mirror, S\_acts\_as\_mirror]{P}` |  |
| `main.tex:2104` | `\Lean{stereo\_ratio, clifford\_stereographic\_torus}` | `\witness[stereo\_ratio, clifford\_stereographic\_torus]{P}` |  |
| `main.tex:2104` | `\Lean{antipodal\_involution}` | `\witness[antipodal\_involution]{P}` |  |
| `main.tex:2104` | `\Lean{J\_sq, J\_four}` | `\witness[J\_sq, J\_four]{P}` |  |
| `main.tex:2104` | `\Lean{J\_lifts\_W10}` | `\witness[J\_lifts\_W10]{P}` |  |
| `main.tex:2104` | `\Lean{J\_swaps\_moduli}` | `\witness[J\_swaps\_moduli]{P}` |  |
| `main.tex:2104` | `\Lean{antipode\_is\_half\_turn, hopf\_blind\_to\_half\_turn}` | `\witness[antipode\_is\_half\_turn, hopf\_blind\_to\_half\_turn]{P}` |  |
| `main.tex:2107` | `\Lean{invariant\_interval\_symmetric}` | `\witness[invariant\_interval\_symmetric]{P}` |  |
| `main.tex:2110` | `\Lean{symmetric\_throat\_is\_clock}` | `\witness[symmetric\_throat\_is\_clock]{P}` |  |
| `main.tex:2113` | `\Lean{kk\_hubble\_norm}` | `\witness[kk\_hubble\_norm]{P}` |  |
| `main.tex:2114` | `\Lean{mass\_level\_even\_curvature}` | `\witness[mass\_level\_even\_curvature]{P}` |  |
| `main.tex:2115` | `\Lean{two\_not\_unit}` | `\witness[two\_not\_unit]{P}` |  |
| `main.tex:2122` | `\Lean{moduli\_slope}` | `\witness[moduli\_slope]{P}` |  |
| `main.tex:2128` | `\Lean{lambda\_times\_entropy, dS\_entropy\_law}` | `\witness[lambda\_times\_entropy, dS\_entropy\_law]{P}` |  |
| `main.tex:2132` | `\Lean{gibbons\_hawking\_entropy}` | `\witness[gibbons\_hawking\_entropy]{P}` |  |
| `main.tex:2135` | `\Lean{energy\_per\_bit\_constant}` | `\witness[energy\_per\_bit\_constant]{P}` |  |
| `main.tex:2143` | `\Lean{two\_routes\_to\_six}` | `\witness[two\_routes\_to\_six]{P}` |  |
| `main.tex:2147` | `\Lean{dS\_entropy\_law, throat\_six\_iff\_four, two\_routes\_to\_six}` | `\witness[dS\_entropy\_law, throat\_six\_iff\_four, two\_routes\_to\_six]{P}` |  |
| `main.tex:2154` | `\Lean{phase\_equals\_inverse\_dimension\_iff}` | `\witness[phase\_equals\_inverse\_dimension\_iff]{P}` |  |
| `main.tex:2156` | `\Lean{bessel\_zero\_mode}` | `\witness[bessel\_zero\_mode]{P}` |  |
| `main.tex:2157` | `\Lean{zero\_mode\_vs\_asymptotic}` | `\witness[zero\_mode\_vs\_asymptotic]{P}` |  |
| `main.tex:2160` | `\Lean{bottom\_twice\_lambda\_iff}` | `\witness[bottom\_twice\_lambda\_iff]{P}` |  |
| `main.tex:2164` | `\Lean{worldline\_modulus}` | `\witness[worldline\_modulus]{P}` |  |
| `main.tex:2171` | `\Lean{eisenstein\_cube}` | `\witness[eisenstein\_cube]{P}` |  |
| `main.tex:2178` | `\Lean{area\_coefficient\_every\_level}` | `\witness[area\_coefficient\_every\_level]{P}` |  |
| `main.tex:2194` | `\Lean{einstein\_null\_contraction}` | `\witness[einstein\_null\_contraction]{P}` |  |
| `main.tex:2209` | `\Lean{binEntropy\_half, fibre\_half\_turn, cpt\_involution}` | `\witness[binEntropy\_half, fibre\_half\_turn, cpt\_involution]{P}` |  |
| `main.tex:2225` | `\Lean{closure\_each\_level}` | `\witness[closure\_each\_level]{P}` |  |
| `main.tex:2225` | `\Lean{bulk\_boundary\_isometry}` | `\witness[bulk\_boundary\_isometry]{P}` |  |
| `main.tex:2264` | `\Lean{area\_quantum\_half}` | `\witness[area\_quantum\_half]{P}` |  |
| `main.tex:2264` | `\Lean{pentagon\_side\_golden}` | `\witness[pentagon\_side\_golden]{P}` |  |
| `main.tex:2309` | `\Lean{planar\_patch\_positive}` | `\witness[planar\_patch\_positive]{P}` |  |
| `main.tex:2309` | `\Lean{fisher\_unit\_iff}` | `\witness[fisher\_unit\_iff]{P}` |  |
| `main.tex:2309` | `\Lean{wick\_squares\_flip\_sign}` | `\witness[wick\_squares\_flip\_sign]{P}` |  |
| `main.tex:2330` | `\Lean{diamond\_level\_iff}` | `\witness[diamond\_level\_iff]{P}` |  |
| `main.tex:2337` | `\Lean{planck\_step\_level}` | `\witness[planck\_step\_level]{P}` |  |
| `main.tex:2344` | `\Lean{mirror\_factor\_unique, pairing\_orthogonal\_iff\_antisymmetric, antisymmetric\_pairing\_is\_J}` | `\witness[mirror\_factor\_unique, pairing\_orthogonal\_iff\_antisymmetric, antisymmetric\_pairing\_is\_J]{P}` |  |
| `main.tex:2353` | `\Lean{partial\_trace\_mixed}` | `\witness[partial\_trace\_mixed]{P}` |  |
| `main.tex:2353` | `\Lean{page\_deficit\_factor, smaller\_factor\_iff, doubled\_deficit\_le\_half}` | `\witness[page\_deficit\_factor, smaller\_factor\_iff, doubled\_deficit\_le\_half]{P}` |  |
| `main.tex:2357` | `\Lean{antipode\_commutes}` | `\witness[antipode\_commutes]{P}` |  |
| `main.tex:2366` | `\Lean{conj\_generator\_translates}` | `\witness[conj\_generator\_translates]{P}` |  |
| `main.tex:2389` | `\Lean{window\_crosses\_half}` | `\witness[window\_crosses\_half]{P}` |  |
| `main.tex:2389` | `\Lean{hubble\_below\_bulk\_crossing}` | `\witness[hubble\_below\_bulk\_crossing]{P}` |  |
| `main.tex:2393` | `\Lean{moduli\_slope\_below\_tcc}` | `\witness[moduli\_slope\_below\_tcc]{P}` |  |
| `main.tex:2398` | `\Lean{tcc\_iff\_k}` | `\witness[tcc\_iff\_k]{P}` |  |
| `main.tex:2413` | `\Lean{capacity\_exceeded}` | `\witness[capacity\_exceeded]{P}` |  |
| `main.tex:2413` | `\Lean{flip\_level}` | `\witness[flip\_level]{P}` |  |
| `main.tex:2457` | `\Lean{mass\_is\_bottom\_information}` | `\witness[mass\_is\_bottom\_information]{P}` |  |
| `main.tex:2510` | `\Lean{hubble\_lambda}` | `\witness[hubble\_lambda]{P}` |  |
| `main.tex:2511` | `\Lean{tower\_is\_root\_lambda}` | `\witness[tower\_is\_root\_lambda]{P}` |  |
| `main.tex:2517` | `\Lean{tower\_exponent\_half\_iff}` | `\witness[tower\_exponent\_half\_iff]{P}` |  |
| `main.tex:2520` | `\Lean{higuchi\_ratio\_level\_free}` | `\witness[higuchi\_ratio\_level\_free]{P}` |  |
| `main.tex:2521` | `\Lean{higuchi\_iff\_charge}` | `\witness[higuchi\_iff\_charge]{P}` |  |
| `main.tex:2533` | `\Lean{bessel\_J1\_zeros}` | `\witness[bessel\_J1\_zeros]{P}` |  |
| `main.tex:2550` | `\Lean{golden\_rotation\_aperiodic}` | `\witness[golden\_rotation\_aperiodic]{P}` |  |
| `main.tex:2554` | `\Lean{fisher\_unit\_iff}` | `\witness[fisher\_unit\_iff]{P}` |  |
| `main.tex:2556` | `\Lean{capacity\_point\_eq\_G}` | `\witness[capacity\_point\_eq\_G]{P}` |  |
| `main.tex:2556` | `\Lean{throat\_six\_iff\_four}` | `\witness[throat\_six\_iff\_four]{P}` |  |
| `main.tex:2556` | `\Lean{two\_routes\_to\_six}` | `\witness[two\_routes\_to\_six]{P}` |  |
| `main.tex:2600` | `\Lean{old\_symmetrizer\_fails}` | `\witness[old\_symmetrizer\_fails]{P}` |  |
| `main.tex:2636` | `\Lean{lambda\_times\_entropy}` | `\witness[lambda\_times\_entropy]{P}` |  |
| `main.tex:2779` | `\Lean{bessel\_J1\_zeros}` | `\witness[bessel\_J1\_zeros]{P}` |  |
| `main.tex:2779` | `\Lean{exp\_pi\_mul\_algebraic\_transcendental}` | `\witness[exp\_pi\_mul\_algebraic\_transcendental]{P}` |  |
| `main.tex:2779` | `\Lean{stereographic\_meridian\_deriv}` | `\witness[stereographic\_meridian\_deriv]{P}` |  |
| `main.tex:2779` | `\Lean{dedekindEta, eta\_T}` | `\witness[dedekindEta, eta\_T]{P}` |  |
| `main.tex:2779` | `\Lean{weyl\_equidistribution}` | `\witness[weyl\_equidistribution]{P}` |  |

**LeanCW — 9 sites**

| `main.tex:1193` | `\LeanCW{spectral\_uniqueness}` | `\witness[spectral\_uniqueness]{P}` | external source as adjacent \cite |
| `main.tex:1326` | `\LeanCW{tower\_first\_law, H\_half\_one\_bit, fisher\_unit\_iff}` | `\witness[tower\_first\_law, H\_half\_one\_bit, fisher\_unit\_iff]{P}` | external source as adjacent \cite |
| `main.tex:1334` | `\LeanCW{colour\_gap\_pos, tension\_welded\_to\_tower, self\_dual\_charges}` | `\witness[colour\_gap\_pos, tension\_welded\_to\_tower, self\_dual\_charges]{P}` | external source as adjacent \cite |
| `main.tex:1338` | `\LeanCW{hubble\_descends\_tower}` | `\witness[hubble\_descends\_tower]{P}` | external source as adjacent \cite |
| `main.tex:1752` | `\LeanCW{omega\_flow\_invariant, worldline\_modulus\_is\_GN, hinge\_central\_charge}` | `\witness[omega\_flow\_invariant, worldline\_modulus\_is\_GN, hinge\_central\_charge]{P}` | external source as adjacent \cite |
| `main.tex:2309` | `\LeanCW{dS\_covers\_half\_hyperboloid}` | `\witness[dS\_covers\_half\_hyperboloid]{P}` | external source as adjacent \cite |
| `main.tex:2309` | `\LeanCW{observer\_half\_from\_norms}` | `\witness[observer\_half\_from\_norms]{P}` | external source as adjacent \cite |
| `main.tex:2480` | `\LeanCW{bridge\_cocycle, bridge\_inverse, bridge\_compose}` | `\witness[bridge\_cocycle, bridge\_inverse, bridge\_compose]{P}` | external source as adjacent \cite |
| `main.tex:2585` | `\LeanCW{shell\_tension\_determined, israel\_jump\_determined, backreaction\_cumulative}` | `\witness[shell\_tension\_determined, israel\_jump\_determined, backreaction\_cumulative]{P}` | external source as adjacent \cite |

**section-pointers — 113 sites (129 `section~N` tokens)**

| `main.tex:549` | `section~9` | `(\testref{test_gap_structure_at_n1000})` |  |
| `main.tex:550` | `section~10` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:743` | `section~2` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:743` | `section~48` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:773` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:874` | `section~38` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:906` | `section~16` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1006` | `section~4` | `(\testref{test_the_modes_are_orthogonal_only_in_the_eta_product})` |  |
| `main.tex:1024` | `section~42` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1064` | `section~4` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1065` | `section~4` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1081` | `section~4` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1098` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1120` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1142` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1152` | `section~6` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1174` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1179` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1218` | `section~51` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1236` | `section~5` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1240` | `section~37` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1242` | `section~5` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1249` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1258` | `section~1` | `(\testref{test_the_closed_ring_has_a_complex_spectrum_and_the_open_one_does_not})` |  |
| `main.tex:1269` | `section~8` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1273` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1290` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1316` | `section~37` | `deleted — no-id-possible` |  |
| `main.tex:1380` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1423` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1446` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1473` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1484` | `section~20` | `(\testref{test_the_scale_in_powers_of_two_is_the_printed_8_30})` |  |
| `main.tex:1486` | `section~37` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1488` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1516` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1564` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1611` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1622` | `section~1` | `(\testref{test_a_random_scale_lands_within_point_zero_four_of_an_integer_level})` |  |
| `main.tex:1624` | `section~1` | `(\testref{test_the_log_pi_of_the_scale_is_the_printed_5_03})` |  |
| `main.tex:1628` | `section~7` | `deleted — no-id-possible` |  |
| `main.tex:1631` | `section~2` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1640` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1642` | `section~50` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1644` | `section~50` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1644` | `section~50` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1652` | `section~50` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1675` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1678` | `section~37` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1687` | `section~1` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1790` | `section~40` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1790` | `section~40` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1792` | `section~40` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1792` | `section~41` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1792` | `section~40` | `(\testref{test_unweighted_count_tends_to_a_fixed_fraction})` |  |
| `main.tex:1792` | `section~43` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1792` | `section~42` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1819` | `section~14` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1826` | `section~39` | `clause deleted` |  |
| `main.tex:1834` | `section~40` | `(\testref{test_pairs_that_give_s_on_average})` |  |
| `main.tex:1842` | `section~12` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1842` | `section~12` | `(\testref{test_lattice_points_follow_the_area_on_average})` |  |
| `main.tex:1852` | `section~43` | `(\testref{test_cube_diagonal_projection})` |  |
| `main.tex:1878` | `section~13` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1898` | `section~14` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1922` | `section~15` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1927` | `section~37` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1927` | `section~37` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1951` | `section~43` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1954` | `section~10` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:1959` | `section~10` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2001` | `section~11` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2017` | `section~23` | `(\testref{test_powers_of_phi_are_fibonacci_units})` |  |
| `main.tex:2027` | `section~42` | `(\testref{test_weld_time_at_the_bottom})` |  |
| `main.tex:2061` | `section~28` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2064` | `section~28` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2079` | `section~25` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2083` | `section~26` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2088` | `section~42` | `(\testref{test_bragg_peaks_of_the_fibonacci_chain})` |  |
| `main.tex:2088` | `section~43` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2098` | `section~27` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2104` | `section~46` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2122` | `section~31` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2158` | `section~19` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2190` | `section~37` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2247` | `section~45` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2264` | `section~40` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2264` | `section~47` | `(\testref{test_the_layer_six_rate_tends_to_one_over_root_five})` |  |
| `main.tex:2264` | `section~40` | `(\testref{test_equivalent_bond_dimensions})` |  |
| `main.tex:2264` | `section~47` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2274` | `section~18` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2274` | `section~17` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2277` | `section~45` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2293` | `section~32` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2294` | `section~29` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2294` | `section~42` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2309` | `section~45` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2311` | `section~35` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2330` | `section~52` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2337` | `section~52` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2344` | `section~52` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2353` | `section~52` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2357` | `section~52` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2366` | `section~52` | `(\testref{test_the_isometries_of_ds4_keep_one_spectrum})` |  |
| `main.tex:2373` | `section~52` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2395` | `section~31` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2402` | `section~34` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2408` | `section~34` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2413` | `section~45` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2413` | `section~52` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2417` | `section~24` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2426` | `section~37` | `(\testref{test_vector_ratio_depends_only_on_the_depth})` |  |
| `main.tex:2428` | `section~30` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2428` | `section~50` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2480` | `section~52` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2517` | `section~49` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2524` | `section~33` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2533` | `section~33` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2537` | `section~33` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2556` | `section~49` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2571` | `section~7` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2575` | `section~50` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2581` | `section~36` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2585` | `section~49` | `deleted; id folded into the adjacent mark` |  |
| `main.tex:2725` | `section~50` | `reworded` |  |

**caption labels — 4 sites**

| line | before | after | note |
|---|---|---|---|
| `main.tex:698` | `generated and checked by section~44 of \code{reproduce\_v201.py}` | deleted | retired (precedent `cebd4f5`); rest of the caption untouched |
| `main.tex:1810` | `generated and checked by section~13 of \code{reproduce\_v201.py}` | deleted | retired (precedent `cebd4f5`); rest of the caption untouched |
| `main.tex:1820` | `generated and checked by section~10 of \code{reproduce\_v201.py}` | deleted | retired (precedent `cebd4f5`); rest of the caption untouched |
| `main.tex:1834` | `generated and checked by section~41 of \code{reproduce\_v201.py}` | deleted | retired (precedent `cebd4f5`); rest of the caption untouched |

**front matter and apparatus — 6 sites**

| line | before | after | note |
|---|---|---|---|
| `main.tex:263` | `\emph{Tiers:} ...` (5 classes) | deleted | the gloss replaces it at the first mark |
| `main.tex:533` | — | `\emph{Evidence tags.}` gloss | P, N, P* as the tracked intermediate |
| `main.tex:2779` | `Every \code{[name]} cited ... [CW6: name] ...` | deleted | the CW6 note goes with the legend |
| `main.tex:2875` | `\begin{thebibliography}{9} ... \end{thebibliography}` | `\printbibliography` | 232 records regenerate into `src/bibliography.bib` |
| `main.tex:217` | compatibility block (`\tier`, `\Lean`, `\LeanCW`) | deleted; `\usepackage{longtable}` kept | shims leave with their last caller |
| `main.tex:2753` | `not yet compiled;` | `compiled with no errors;` | W4 compiled the module |

**item labels — 12 sites**

| line | before | after | note |
|---|---|---|---|
| `main.tex:979` | `\item[W1 (CLPW).]` | `\item[\wtag{W1}{CLPW}.]` | the family device |
| `main.tex:983` | `\item[W2 (W01).]` | `\item[\wtag{W2}{W01}.]` | the family device |
| `main.tex:984` | `\item[W3 (W01).]` | `\item[\wtag{W3}{W01}.]` | the family device |
| `main.tex:985` | `\item[W4 (W01).]` | `\item[\wtag{W4}{W01}.]` | the family device |
| `main.tex:986` | `\item[W5 (W01, CLPW).]` | `\item[\wtag{W5}{W01, CLPW}.]` | the family device |
| `main.tex:987` | `\item[W6 (W01).]` | `\item[\wtag{W6}{W01}.]` | the family device |
| `main.tex:988` | `\item[W7 (W01).]` | `\item[\wtag{W7}{W01}.]` | the family device |
| `main.tex:990` | `\item[W8 (W01).]` | `\item[\wtag{W8}{W01}.]` | the family device |
| `main.tex:992` | `\item[W9 (GH).]` | `\item[\wtag{W9}{GH}.]` | the family device |
| `main.tex:993` | `\item[W10 (W01).]` | `\item[\wtag{W10}{W01}.]` | the family device |
| `main.tex:995` | `\item[W11 (CLPW).]` | `\item[\wtag{W11}{CLPW}.]` | the family device |
| `main.tex:996` | `\item[W12 (CLPW).]` | `\item[\wtag{W12}{CLPW}.]` | the family device |

## 4. Sites that could not be resolved

| site | class | why | what was done |
|---|---|---|---|
| `main.tex:1316` | `\tier{N}` + pointer | the Lenz relation `m_p/m_e = 6\pi^5 = 1836.12` is computed nowhere in the suite; no test asserts it | mark and pointer removed; the claim is left unmarked, which is the honest state (no id invented) |
| `main.tex:1628` | pointer only | "so that reading is excluded within the framework" is an exclusion argued in prose; no test decides it | pointer removed |
| `main.tex:1281` | `\tier{N}` | "\tier{{N}} there" reports the measurement of the envelope *in F1*, not a check of this repository | mark removed; the sentence keeps its citation |
| `main.tex:2585` | `\tier{N}` in a status list | "in CW6 … the cumulative count \tier{{P}}\tier{{N}}" reports the source's status, not a check of ours | the clause was rewritten as prose with the citations; the P marks stay |
| `main.tex:2104`, `:2470`, `:2505` | `\tier{{P*}}` | the declaration the sentence asserts could not be identified from its text or context (a mirror-fixed torus, "the identity", "the identities") | kept as `\witness{{P*}}` and tracked to zero before release (contract §6.6) |
| `main.tex:1813`, `:1834` | `\tier{{N}}` inside `\caption` | contract §6.5 rule 8 forbids a mark in a caption, but this wave's instruction keeps the rest of each caption byte-identical | migrated in place; flagged here as a W8 candidate |

## 5. Applied state

**Diff.** `main.tex`: +325 / −636 against the base. It
loses the shim block, the front-matter legend, the CW6 note and the 291-line
`thebibliography`; it gains the gloss and the migrated marks. 544 edited
spans over 98 hunks. The eight `counts:` marker pairs and the two selfcite
markers are byte-identical; the numbers inside the `macros` region moved from
`500/497` to `580/577` because `pnpm run build` re-syncs that region from the
measurement and the base commit carried a stale pair — the pipeline wrote it,
not this pass.

**Marks measured after the wave** (`docs/witness-inventory.md`):
own-line `\witness[ids]{P}` 6, inline `P[ids]` 197, inline `P` bare 13,
inline `N[ids]` 99, bare `N` 3; `\testref` 123 occurrences; `\LeanCW` 0.

**Gates.**

| gate | result |
|---|---|
| `pnpm run type-check` | **pass** (`tsc --noEmit`, no output) |
| `pnpm run build` | **exit 0** — `build/document-v0.1.0.pdf`, 84 pp., biber reads `src/bibliography.bib` (232 records) |
| `grep -c '^!' build/main.log` | **0** |
| `grep -c 'Citation .* undefined' build/main.log` | **0** (undefined references also 0) |
| `uv run pytest tests/ -q -m 'not slow'` | **577 passed, 3 deselected, 0 failed** — the four red-window tests green |
| `pnpm run inventory:check` | **pass**, after regenerating `docs/witness-inventory.md` |
| parity (`scripts/tasks/parity.ts`) | **pass** — "SPEC-004 contract holds" |
| `pnpm run selfcitations:check` | **pass** |
| `pnpm run counts:check` | **pass** — 59 marked regions; `testref.occurrences=121`, `testref.distinct=107` |
| `tier{` / `Lean{` / `LeanCW{` / `section~N` / `reproduce` | **0 / 0 / 0 / 0 / 0** |

One `Overfull \hbox` remains, in a bibliography entry (`J. McNamara and C.
Vafa, "Baby universes, holography, and the swamp-land"`, 10.5 pt); it is a
`printbibliography` line, not a mark.

**Byproducts of the build, not of this pass:** `docs/counts.md`,
`tests/README.md`, `README.md`, `checksums.txt`, `CITATION.cff`, `.zenodo.json`
and the PDF are rewritten by `pnpm run build` and `pnpm run counts`; they
reflect the measured suite (580 collected / 577 not slow).

**Census pin.** `tests/test_section_census.py::TestTexTestRefs::test_testref_set_is_pinned`
was repinned to the 107 distinct tests this wave leaves in `main.tex` (121
occurrences); the four red-window tests are green in the same working tree.

**Left for W8.** the three `\witness{P*}` sites of §4; the two marks inside
captions, if the family decides rule 8 outranks the byte-identical caption.
