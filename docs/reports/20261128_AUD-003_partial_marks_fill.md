# AUD-003 — filling the partial witness of the 14 AUD-002 §4.2 rows

Date: 2026-11-28
Subject: `docs/reports/20261128_AUD-002_v201_claim_coverage.md` §4.2 (14 PARTIAL rows)
Repo: `05-kk-golden-throat`, branch `main`, base commit `56bb88d` (nothing committed)

## 1. What was done

Each of the 14 rows was worked in the order the audit prescribes: the manuscript site
was located by its quoted text (line numbers of AUD-002 had drifted; every site below
is given at `56bb88d`), the cited test was read, and the missing figure was either

* (c) **added to the cited test** — it is computable from what that test already
  computes, with the tolerance set to the printed precision and stated in the
  docstring; or
* (d) **rebound on the manuscript side** — another existing test already asserts the
  figure, so the `N` mark now carries two `\testref`s; or
* (e) **left for the author** — the figure needs a computation the suite does not have,
  or the clause is not numeric. No number was invented, and no test of the paper's
  model was faked.

Result: **10 rows fixed by test extension, 1 by mark rebind, 3 left for the author.**

No number in `main.tex` prose was changed, no threshold was moved, no existing
tolerance was widened, and `tests/test_section_census.py` was not touched.

## 2. The 14 rows

| # | site (main.tex@56bb88d) | quoted text | cited test | disposition | what changed |
|---|---|---|---|---|---|
| 1 | 1280–1281 | "the limit is that of the asymptotic form $j_{1,k}-\pi(k+\frac14)\to0$ … for the $2000$ spacings checked" | `test_offset_of_j1_zeros_tends_to_one_quarter` | **extended** | the eight printed offsets are kept as they were; the 2000 spacings between the first 2001 zeros are now checked: length 2000, the offset increases at every one of them, and $0<1/4-\text{off}_{2001}<10^{-4}$ (it is $1.9\times10^{-5}$) |
| 2 | 1777 | "…at $\sigma=0,\dots,9$, $115$ in all, so up to the levels computed no fixed set of weights turns a count of its arcs into $\pi\golden^{\sigma}$" | `test_equivalent_bond_dimensions` | **extended** | the arc census of `{7,3}` (`arc_weights_of_seven_three`) is asserted: per level $(1,2,3,3,5,7,10,16,27,41)$ and total $=115$ |
| 3 | 1819 | "so each gives $S$ only on average, and only with a bond dimension chosen to that end" | `test_equivalent_bond_dimensions` | **extended** | the "only on average" constant is asserted beside the bond dimensions: `crofton_constant()` $=2.4097$ rounds to the printed $2.41$ |
| 4 | 865–868 | "which is a quantum of area, not a Shannon bit, that would be $\log2$ per area" | `test_shannon_bit_against_the_area_law` | **extended** | the contrast itself: $\ln2>\tfrac12$ and $\ln2-\tfrac12=0.1931$ per area, with 0.6931 and 0.5 printed to four and one decimals |
| 5 | 1018 | "What Imported statement~\ref{imp:tower} reads as golden is the scale at which each level sits" | `test_phi_to_the_s_is_a_unit` | **left for the author** | not numeric (see §3.1) |
| 6 | 1057–1058 | "is $+0.35$ at $a=0.05$, $-0.06$ at $a=0.2$ and $-2.8$ at $a=1$" | `test_standard_product_is_not_positive` | **extended** | the three values are asserted, not only their signs: $+0.35$, $-0.06$ (two decimals) and $-2.8$ (one decimal, the precision the sentence prints it to) |
| 7 | 1165–1167 | "$m_2/m_1$ differs from the deep value by $0.011$ ($0.6\%$), ten times smaller than its error $\pm0.11$ … (the other ratios carry $\pm0.16$ and $\pm0.21$)" | `test_error_on_the_ratios` | **mark rebind** | this test asserts the three errors; `test_deep_chain_yields_the_j1_zeros` asserts the $0.011$ and the $0.6\%$; the mark now carries both, `\witness[\testref{test\_error\_on\_the\_ratios}, \testref{test\_deep\_chain\_yields\_the\_j1\_zeros}]{N}` |
| 8 | 1462 | "$0.6$ standard deviations from $12$, … $1.1$ standard deviations with $\pm10$~GeV and $0.3$ with $\pm40$~GeV … $11.97\pm0.05$" | `test_alternatives_for_the_bottom_level` | **left for the author** | retired normalisation and a missing model (see §3.2) |
| 9 | 1597–1598 | "for the transformation laws, checked to $3\times10^{-15}$ at four points" | `test_the_lambda_transformation_laws_hold_to_1e_16` | **extended** | a fourth point ($t=4$, beside $\tau=i$ and $t=2,3$) is checked and the largest residual over the four is asserted below the printed $3\times10^{-15}$; the original three keep their $10^{-16}$ |
| 10 | 1624–1626 | "$j_{1,k}M\golden^{12}=(387,709,1028,1346,1664,1982)$~GeV, $k=1,\dots,6$" | `test_the_four_graviton_zeros_are_the_printed_four` | **extended** | the six masses are asserted at integer GeV: `jn_zeros(1,6)*M*phi^12` rounds to `[387, 709, 1028, 1346, 1664, 1982]`; the four-decimal zeros stay as they were |
| 11 | 1636–1638 | "$k\pi r=37.45\pm0.15\pm0.09$, $77.8$ levels, $\sigma_{\mathrm{UV}}=89.8$, $k=1.85\times10^{18}$~GeV … the widths" | `test_the_widths_predicted_at_the_coupling_of_the_fit` | **extended** | at the same coupling $0.76$: $k\pi r=37.45$ (two decimals) and $k=1.85\times10^{18}$~GeV, beside the widths $4.4/81.5/183.1$ |
| 12 | 1899–1904 | "$\log W$ … $S=\pi\sqrt N$ … $S-\log W-\frac32\log L_0$ settling to a constant ($2.73$, $2.50$, $2.44$)" | `test_count_against_the_entropy` | **extended** | the constant is asserted at $\sigma=3,6,9$ (2.73, 2.50, 2.44, two decimals); the $\sigma=6$ row $(161, 46.251, 56.374, 0.8204)$ was added to the parametrisation so the middle constant is reached |
| 13 | 2385–2387 | "the data exclude $\lambda=0$ at about $3.5$ and the value $\sqrt2$ … at $4.1$ standard deviations" | `test_distance_to_the_measured_lambda` | **extended** | $0.698/0.202=3.46$, asserted as `round(..., 1) == 3.5` at the one decimal the sentence prints ("about 3.5"); the lower error $0.202$ was already quoted in the test's docstring but unused |
| 14 | 2560 | "the first lies a factor $27$, $20$ to $37$, below the black hole whose horizon is the curvature radius of the bottom, and a factor $9$ below the one whose horizon is the five-dimensional Planck length" | `test_black_hole_threshold` | **left for the author** | needs the black-hole mass comparison (see §3.3) |

## 3. Rows left for the author

### 3.1 Row 5 — the clause is not numeric

> "What Imported statement~\ref{imp:tower} reads as golden is the scale at which each
> level sits \witness[\testref{test\_phi\_to\_the\_s\_is\_a\_unit}]{N}."

The cited test proves the half that is mathematics: $\golden^{s}=a+b\golden$ has norm
$(-1)^{s}$ and $M\lvert a+b\bar\golden\rvert=M\golden^{-s}$, i.e. each level's scale is a
unit. The sentence's own content is a *contrast* — what reads as golden is the scale, not
the eigenvalues — and the second half is not in the suite: `test_mass_ratios_of_imp_a1`
computes the ratios of the $n=6$ operator, never its eigenvalues, so nothing on hand can
assert "not its eigenvalues". **Test extension needs the model**; the clause also states no
figure, so no assertion can be read off it directly. The mark was left as it stands.

### 3.2 Row 8 — prose to retire, plus a model the suite does not have

> "$0.6$ standard deviations from $12$, a distance that scales inversely with the assumed
> errors, $1.1$ standard deviations with $\pm10$~GeV and $0.3$ with $\pm40$~GeV
> \witness[\testref{test\_alternatives\_for\_the\_bottom\_level}]{N} … and that mass alone
> gives $11.97\pm0.06$"

Two separate reasons, and neither permits an assertion:

* **$11.97\pm0.05$ (equation `eq:sigmaIR`, 1460) is the retired normalisation.** The paper
  elsewhere uses $11.953\pm0.026$ (241, 1628, 2629) and `test_the_measured_second_mode_fixes_the_bottom`
  asserts 11.953 — as AUD-002 and PEND-002 record. Per the brief no test was written for
  11.97; **this figure is for the author to retire from the prose** (the sentence at 1462
  also still says $11.97\pm0.06$ from the single $700$~GeV mass).
* **The $0.6/1.1/0.3$ standard deviations need the error propagation** of
  $\sigma_{\mathrm{IR}}=\log_\golden(99.6\,\mathrm{GeV}/M)$ under assumed mass errors of
  $\pm10$ and $\pm40$~GeV, which no function in `tests/src` or in the cited test computes
  (the cited test only evaluates $\log_\golden(99.6/m)$ at three fixed masses). The $0.6$
  itself is $(12-11.97)/0.05$, i.e. it inherits the retired error. **Test extension needs
  the model.**

### 3.3 Row 14 — the factor 27 and the factor 9

> "the first lies a factor $27$, $20$ to $37$, below the black hole whose horizon is the
> curvature radius of the bottom, and a factor $9$ below the one whose horizon is the
> five-dimensional Planck length"

`test_black_hole_threshold` computes $1/(j_{1,1}k^{2})$ for three **assumed** $k$ values
($0.1\to26$, $0.05\to104$, $0.01\to2610$) — the threshold in KK masses of a black hole of
horizon $1/k$. The sentence's $27$ ($20$–$37$) and $9$ are the comparison of the first KK
mass with two *specific* black holes at the fitted coupling ($k/\bar M_{\mathrm{Pl}}=0.76$,
$k=1.85\times10^{18}$~GeV) and with the five-dimensional Planck length, with the band
coming from the fit's uncertainty; the suite has neither the black-hole mass formula nor
the five-dimensional Planck mass, and $k=0.76$ is nowhere near the $k$ values the existing
parametrisation squares. Inventing either factor would invent the model. **Test extension
needs the model**; the mark was left as it stands.

## 4. One constraint that shaped the fixes — the frozen census pin

AUD-002's preferred fix for rows 2, 3, 6, 11 and 12 is a mark rebind (the figures are
asserted by `test_distinct_arc_weights_of_73`, `test_crofton_constant`,
`test_sym_t_eigenvalues_are_the_printed_three`, `test_the_top_the_couplings_place` and
`test_cardy_correction_settles` respectively). A second `\testref` on a mark adds its name
to `CITED_IN_TEX`, and `tests/test_section_census.py::TestTexTestRefs::test_testref_set_is_pinned`
pins that set exactly; the brief forbids touching the pin. Those five figures were
therefore asserted **inside the cited test** instead, where the values are either already
in hand (row 6: `sym_t_min_eigenvalues`; row 11: the same coupling, `M_REDUCED` and
`M_IR`; row 12: the same partition function and $L_0$) or one helper away (rows 2, 3:
`arc_weights_of_seven_three`, `crofton_constant`). The assertions are consequently
duplicated in the suite — the cited test now holds the sentence's figure a second time.
If the author prefers the single-owner form of AUD-002, the alternative is the two-testref
rebind plus five names added to the pin; it is a one-line-per-name change in
`tests/test_section_census.py`, deliberately not made here.

Row 7 was the one rebind that required no pin change: both
`test_error_on_the_ratios` and `test_deep_chain_yields_the_j1_zeros` were already cited
elsewhere, so the set `CITED_IN_TEX` is unchanged.

## 5. Verification

```
$ uv run pytest tests/ -q
583 passed in 39.96s
```

Baseline before this report: `582 passed in 39.30s`; the single added test is the
$\sigma=6$ parametrisation of `test_count_against_the_entropy` (§2 row 12). No test was
reverted: every extension runs green on its first execution, and each was checked against
an independent computation of the figure before it was written.

## 6. Files touched

| file | change |
|---|---|
| `tests/test_sections_01_08.py` | rows 1, 6, 10 — three tests extended |
| `tests/test_sections_17_28.py` | row 9 — one test extended |
| `tests/test_sections_29_38.py` | rows 4, 13 — two tests extended |
| `tests/test_sections_39_43.py` | rows 2, 3 — one test extended |
| `tests/test_sections_09_16.py` | row 12 — one test extended, one parametrisation row added |
| `tests/test_v201_sections_b.py` | row 11 — one test extended |
| `main.tex` | row 7 — one `N` mark rebound to two `\testref`s (no prose touched) |
| `docs/reports/20261128_AUD-003_partial_marks_fill.md` | this report |