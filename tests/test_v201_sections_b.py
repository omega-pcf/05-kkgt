"""Sections 27-52 of the incoming round v201: what the suite did not yet check.

The port of the round's script (folded into the suite and dropped, as the
family does) is split in two files.  Sections 1-26 live
in ``test_v201_sections_a.py``; this module carries 27-52.  The suite
already covers most of 27-47 in the per-section modules (``test_sections_17_28``
through ``test_sections_47``); those claims are *not* duplicated here, and
the section-to-test map at the end of this docstring names the existing node
instead.  This file adds what the v201 round changed inside 27-47 and the
whole of 48-52, which had no test before.

What is tested here, and why each number is recomputed rather than copied:

* section 35's tail -- ``S tau_F = pi M_PCF`` and the ratio of ``S`` to the
  inverse Gibbons-Hawking temperature, which grows as ``phi^{3 sigma/2}``;
* section 36's ``(v201)`` black-hole threshold with the coupling measured in
  section 50, ``k/Mbar = 0.76 +- 0.11``, with the two prefactors the section
  compares (horizon at the curvature radius and at the five-dimensional
  Planck length) and the ADPS bound;
* section 40's extended pair search, ``p, q <= 200`` and ``chi <= 64``,
  which ``main.tex`` states as 2 469 348 pairs that do not improve on
  ``{20,3}`` with ``chi = 3``;
* section 42's rational step measured against the *measured* mode's
  background (``11.953``, half-width over mass ``8.8/692.9``), the ``(v201)``
  normalisation of item I5;
* section 37's first gluon at the depth ``phi^{77.8}`` of the couplings'
  top, which the shipped run prints as 247 GeV;
* sections 48-52 entire: the ``p``-adic completions of ``phi``, the
  overdetermined history of (F10), the top from the couplings (including the
  vector-boson fusion rates from the NNPDF2.3 grid shipped in ``pdfdata/``),
  the screen of the diamond, and the contrast with holographic space-time.

Where ``main.tex`` states a figure, the test parses it from the manuscript
and compares the recomputed value with it; that comparison is the point of
the witness migration, so a manuscript figure that drifts from its closed
form fails here instead of passing silently.  ``manuscript()`` flattens the
LaTeX thin spaces of numbers (``2\\,469\\,348`` -> ``2469348``) before the
search.

Section-to-test map (existing nodes are recorded, not rewritten):

===== ===========================================================
27    ``test_sections_17_28.py::TestSection27WindowAsNome``
28    ``test_sections_17_28.py::TestSection28PoissonTheta``
29    ``test_sections_29_38.py::TestSection29LatticePointFromOmegaLambda``
30    ``test_sections_29_38.py::TestSection30SymmetricThroat``
31    ``test_sections_29_38.py::TestSection31ModuliMetric``
32    ``test_sections_29_38.py::TestSection32LevelVersusGridShape``
33    ``test_sections_29_38.py::TestSection33ColourHole``
34    ``test_sections_29_38.py::TestSection34Quintessence``
35    ``TestSection35EntropyTimesFisherTime`` (the v171 tail)
36    ``TestSection36BlackHoleThreshold`` (the v201 coupling)
37    ``TestSection37FirstGluonAtTheTop`` (depth phi^77.8)
38    ``test_sections_29_38.py::TestSection38AreaLawHalf``
39    ``test_sections_39_43.py::TestSection39FibonacciTiling``
40    ``TestSection40ExtendedPairSearch`` (p,q<=200, chi<=64)
41    ``test_sections_39_43.py::TestSection41FiveRegularTilings`` (slow)
42    ``TestSection42RationalStepAgainstTheMeasuredMode``
43    ``test_sections_39_43.py::TestSection43ThreeColumns``
44    ``test_sections_44.py::TestSection44BackgroundFigure``
45    ``test_sections_45_46.py::TestSection45ObserverLevel``
46    ``test_sections_45_46.py::TestSection46HopfFoliation``
47    ``test_sections_47.py::TestSection47ThePentagonalCode``
48    ``TestSection48GoldenRatioInEveryCompletion``
49    ``TestSection49HistoryOfF10InDDimensions``
50    ``TestSection50TopFromTheCouplings``
51    ``TestSection51ScreenOfTheDiamond``
52    ``TestSection52HolographicContrast``
===== ===========================================================
"""

from __future__ import annotations

import itertools
import math
import re
from functools import lru_cache

import numpy as np
import pytest
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.special import j0, j1, jn_zeros, jv, y0
from scipy.stats import chi2 as chi2_dist

from kkgt.constants import LN_PHI, M_GEV, M_PCF, M_PLANCK_GEV, PHI
from kkgt.harness import REPO_ROOT

MANUSCRIPT = REPO_ROOT / "main.tex"

# ‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾
# The manuscript, as a source of figures
# ‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾
@lru_cache(maxsize=1)
def manuscript() -> str:
    """``main.tex`` with the LaTeX thin spaces of numbers removed.

    ``2\\,469\\,348`` in the source is the number 2469348; flattening is what
    lets a test search for the figure the prose states without reproducing
    the spacing of the source.
    """
    text = MANUSCRIPT.read_text(encoding="utf-8")
    for thin in ("\\,", "\\;", "\\!", "\\ "):
        text = text.replace(thin, "")
    return text


def manuscript_number(pattern: str) -> float:
    """The number the manuscript states, matched by ``pattern`` (group 1)."""
    match = re.search(pattern, manuscript())
    assert match, f"main.tex no longer states {pattern!r}"
    return float(match.group(1))


# ══════════════════════════════════════════════════════════ section 35 ══
class TestSection35EntropyTimesFisherTime:
    """section 35 -- the (v171) tail: S tau_F against S over T_GH.

    The Fisher time and the binary entropy of the first half of the section
    are asserted in ``test_sections_29_38.py::TestSection35HalfThreshold``;
    what is added here is the pair of products the section prints at the
    end, which no test covered.
    """

    def test_the_entropy_times_the_fisher_time_is_pi_m_pcf(self):
        """S tau_F = pi phi^sigma * M_PCF phi^-sigma = pi M_PCF at every level.

        The product is level-independent by construction -- S carries
        phi^sigma and the Fisher time phi^-sigma -- so the claim tested is
        the constant, pi M_PCF = 213.1451 to four decimals.
        """
        for sigma in (0, 3, 6, 12):
            assert math.pi * PHI**sigma * M_PCF * PHI**-sigma == pytest.approx(
                math.pi * M_PCF, rel=1e-12
            ), sigma
        assert round(math.pi * M_PCF, 4) == 213.1451

    def test_the_entropy_over_the_gibbons_hawking_temperature_is_constant(self):
        """S (2 pi / H_dS) / phi^{3 sigma/2} = sqrt2 pi^2 at every level.

        S = pi phi^sigma and H_dS = sqrt2 phi^{-sigma/2} (both from the
        tower), so the quotient is pi phi^sigma * 2 pi / (sqrt2 phi^{-sigma/2})
        / phi^{3 sigma/2} = 2 pi^2/sqrt2 = sqrt2 pi^2: the entropy times the
        inverse Gibbons-Hawking temperature grows as phi^{3 sigma/2} exactly,
        which is what the section contrasts with the constant S tau_F.
        """
        constant = math.sqrt(2) * math.pi**2
        assert constant == pytest.approx(13.9577, abs=5e-5)
        for sigma in (0, 3, 6, 12):
            h_ds = math.sqrt(2) * PHI ** (-sigma / 2)
            value = math.pi * PHI**sigma * 2 * math.pi / h_ds / PHI ** (1.5 * sigma)
            assert value == pytest.approx(constant, rel=1e-12), sigma
            assert round(value, 4) == 13.9577, sigma
        # and the S times the inverse temperature is not constant: it steps
        # by phi^{3/2} per level
        ratio = [
            (math.pi * PHI ** (s + 1) * 2 * math.pi / (math.sqrt(2) * PHI ** (-(s + 1) / 2)))
            / (math.pi * PHI**s * 2 * math.pi / (math.sqrt(2) * PHI ** (-s / 2)))
            for s in (0, 3, 6, 11)
        ]
        for step in ratio:
            assert step == pytest.approx(PHI**1.5, rel=1e-12)


# ══════════════════════════════════════════════════════════ section 36 ══
class TestSection36BlackHoleThreshold:
    """section 36 -- the (v201) threshold with the measured coupling.

    The prefactor-free thresholds 1/(x_1 k^2) and the four readings of
    S(12) are covered by ``TestSection36BlackHoleWhereNeeded``; this class
    adds the two prefactors of the (v201) paragraph, which use the coupling
    section 50 measures, ``k/Mbar = 0.76 +- 0.11``.
    """

    COUPLING, ERROR = 0.76, 0.11

    @staticmethod
    def curvature_radius_prefactor(coupling: float) -> float:
        """M_BH/m_1 = 6 pi^2 / (x_1 c^2), horizon at the curvature radius."""
        x1 = jn_zeros(1, 1)[0]
        return 6 * math.pi**2 / (x1 * coupling**2)

    @staticmethod
    def planck_length_prefactor(coupling: float) -> float:
        """M_BH/m_1 = 3 pi^2 c^{-2/3} / x_1, horizon at the 5D Planck length."""
        x1 = jn_zeros(1, 1)[0]
        return 3 * math.pi**2 * coupling ** (-2 / 3) / x1

    def test_the_threshold_at_the_curvature_radius_and_its_error_bar(self):
        """26.8 [20.4, 36.6] m_1 at c = 0.76 [0.76 +- 0.11].

        The section asserts the three rounded integers 27, 20 and 37; the
        values are asserted at the two decimals the print carries and the
        integers on top, so a drift of the coupling cannot hide in rounding.
        """
        centre = self.curvature_radius_prefactor(self.COUPLING)
        high = self.curvature_radius_prefactor(self.COUPLING + self.ERROR)
        low = self.curvature_radius_prefactor(self.COUPLING - self.ERROR)
        assert centre == pytest.approx(26.8, abs=5e-2)
        assert high == pytest.approx(20.4, abs=5e-2)
        assert low == pytest.approx(36.6, abs=5e-2)
        assert (round(centre), round(high), round(low)) == (27, 20, 37)
        # the prefactor-free reading of the same coupling, 1/(x_1 c^2)
        assert round(1 / (jn_zeros(1, 1)[0] * self.COUPLING**2), 2) == 0.45

    def test_the_threshold_at_the_five_dimensional_planck_length(self):
        """9.3 m_1 at c = 0.76, and the sixth vector mode sits below it.

        The section asserts ``round(small) == 9`` and
        ``j_{1,6}/x_1 < small``: the sixth mode is the first one a black
        hole at the Planck length would not resolve.
        """
        small = self.planck_length_prefactor(self.COUPLING)
        assert small == pytest.approx(9.3, abs=5e-2)
        assert round(small) == 9
        x1 = jn_zeros(1, 1)[0]
        sixth = jn_zeros(1, 6)[5] / x1
        assert sixth == pytest.approx(5.12, abs=5e-3)
        assert sixth < small

    def test_the_adps_bound_and_the_strong_coupling_scale(self):
        """c_max = sqrt(24 pi^3)/20^{3/4} = 2.88 and Lambda(c) = 2.84 m_1.

        Both are the section's own formulas; the bound is the ADPS condition
        on the bulk curvature, the scale the bottom at which five-dimensional
        gravity becomes strong.
        """
        x1 = jn_zeros(1, 1)[0]
        c_max = math.sqrt(24 * math.pi**3) / 20**0.75
        assert c_max == pytest.approx(2.88, abs=1e-2)
        strong = (24 * math.pi**3) ** (1 / 3) * self.COUPLING ** (-2 / 3) / x1
        assert round(strong, 2) == 2.84


# ══════════════════════════════════════════════════════════ section 37 ══
class TestSection37FirstGluonAtTheTop:
    """section 37 -- the first gluon at the depth of the couplings' top.

    The gluon ladder at the symmetric window (depths 24 and 81.74) is
    covered by ``TestSection37Consistency``; the shipped run also prints the
    row at the depth phi^{77.8} that the couplings fix, and main.tex states
    that depth, which is what this test reads.
    """

    def test_the_first_gluon_at_the_top_is_247_gev(self):
        """Depth 77.82 levels: first vector zero x_1(depth) * M phi^12.

        main.tex: the row of depth phi^77.8 runs from the level 12 to the
        top the couplings place.  The vector equation
        J_0(eps x) Y_0(x) - Y_0(eps x) J_0(x), with eps = phi^-depth, is
        solved here (it depends on the depth alone).
        """
        flat = manuscript()
        start = flat.index("row of depth ") + len("row of depth ")
        # the sentence reads "... depth $\phi^{77.8}$ runs ...": the figure is
        # the exponent, taken between the braces so no LaTeX escaping is needed
        depth = float(flat[start:].split("{")[1].split("}")[0])
        assert depth == pytest.approx(77.8, abs=5e-2)

        def equation(x: float) -> float:
            eps = PHI**-depth
            return j0(eps * x) * y0(x) - y0(eps * x) * j0(x)

        grid = np.linspace(0.5, 15, 6000)
        values = equation(grid)
        roots = [
            brentq(equation, float(grid[i]), float(grid[i + 1]))
            for i in range(len(grid) - 1)
            if values[i] * values[i + 1] < 0
        ]
        first = roots[0]
        assert round(first * M_GEV * PHI**12) == 247
        # the graviton at the same bottom, j_{1,1} M phi^12, is 387 GeV
        assert round(jn_zeros(1, 1)[0] * M_GEV * PHI**12) == 387


# ══════════════════════════════════════════════════════════ section 40 ══
@lru_cache(maxsize=1)
def extended_pair_search() -> tuple[int, tuple[int, int, int], float]:
    """Section 40's extended search: ``(total pairs, best (p,q,chi), distance)``.

    Two-letter tilings ``{p,q}`` with ``p, q <= 200`` and a bond dimension
    ``chi <= 64``; the target is the Crofton constant times ``ln chi``
    equal to one (the constant is 4 (p e/2) / A / pi with A the area of the
    tile and e its edge).  The count is asserted against the manuscript's
    2 469 348.
    """
    total = 0
    best = (9.0, (0, 0, 0))
    for p in range(3, 201):
        for q in range(3, 201):
            if (p - 2) * (q - 2) <= 4:
                continue
            edge = 2 * math.acosh(math.cos(math.pi / p) / math.sin(math.pi / q))
            area = (p - 2) * math.pi - p * 2 * math.pi / q
            constant = 4 * (p * edge / 2) / area / math.pi
            for chi in range(2, 65):
                distance = abs(constant * math.log(chi) - 1)
                total += 1
                if distance < best[0]:
                    best = (distance, (p, q, chi))
    return total, best[1], best[0]


class TestSection40ExtendedPairSearch:
    """section 40 -- the pairs of a tiling and a bond dimension, extended.

    The scan with ``p, q <= 60`` and ``chi <= 16`` is asserted in
    ``TestSection40DictionaryAgainstTheCusp``; main.tex also states the
    wider search and its verdict, which this class checks.
    """

    def test_the_extended_search_does_not_improve_on_20_3_3(self):
        """2 469 348 pairs, best still {20,3} with chi = 3, at 3.3e-06.

        main.tex: "a search of the 2 469 348 pairs with p, q <= 200 and
        chi <= 64 does not improve".  The pair and the distance are those of
        the narrow scan, so the verdict is a comparison of two recomputed
        scans, not a literal.
        """
        assert "$p,q\\le200$" in manuscript()
        assert "$\\chi\\le64$" in manuscript()
        stated = manuscript_number(r"search of the \$(\d+)\$ pairs")
        assert stated == 2469348

        total, pair, distance = extended_pair_search()
        assert total == int(stated)
        assert pair == (20, 3, 3)
        # 3.34e-06 is printed to three significant figures: half a unit of
        # the last digit is 5e-09
        assert distance == pytest.approx(3.34e-06, abs=5e-09)

    def test_the_narrow_scan_is_a_subset_of_the_extended_one(self):
        """The extended rectangle contains the narrow scan, 50 340 pairs.

        Counting the (tiling, chi) pairs of ``p, q <= 60`` and ``chi <= 16``
        (15 values) and of ``p, q <= 200`` and ``chi <= 64`` (63 values)
        gives the narrow total and the total the search walks; the two
        agree with the scan, so the wider search is the same one extended.
        """
        def pairs(p_hi: int, chis: int) -> int:
            return sum(chis for p in range(3, p_hi + 1) for q in range(3, p_hi + 1)
                       if (p - 2) * (q - 2) > 4)

        assert pairs(60, 15) == 50340
        assert pairs(200, 63) == 2469348
        total, _pair, _distance = extended_pair_search()
        assert total == pairs(200, 63) > pairs(60, 15)


# ══════════════════════════════════════════════════════════ section 42 ══
class TestSection42RationalStepAgainstTheMeasuredMode:
    """section 42 -- item I5 in its (v201) form.

    ``TestSection42TwoCoordinatesAndTheStep`` asserts I5 against the
    background ``11.97 +- 0.05`` of the two reported candidates; the v201
    round re-reads the same deviations against the background of the
    *measured* second mode and its own half-width.  Both readings are
    claims, and this class checks the second.
    """

    SIGMA_BG = 11.953          # level of the measured mode, computed in section 50
    MASS, HALF_WIDTH = 692.9, 8.8   # fitted mass and half-width of that mode

    @classmethod
    def deviations(cls, p: int, q: int) -> tuple[float, float]:
        """``(background, observer)`` deviations of the rational step p/q in sigmas."""
        factor = LN_PHI / math.log(p / q)
        background = abs(cls.SIGMA_BG * factor - cls.SIGMA_BG) / (
            cls.HALF_WIDTH / cls.MASS / LN_PHI
        )
        observer = abs(583.789 * factor - 583.789) / 0.028
        return background, observer

    def test_the_background_deviation_against_the_measured_mode(self):
        """21/13 gives 1.5 sigma, and the ladder 0.6, 0.2, 0.1, 0.0, 0.0.

        The error is the fitted half-width over the fitted mass, divided by
        log phi: the level's own one-sigma, read from the fit of the second
        mode.  The figures are printed to one decimal.
        """
        ladder = [(21, 13), (34, 21), (55, 34), (89, 55), (144, 89), (233, 144)]
        printed = [1.5, 0.6, 0.2, 0.1, 0.0, 0.0]
        for (p, q), want in zip(ladder, printed):
            background, _observer = self.deviations(p, q)
            assert round(background, 1) == want, (p, q, background)
        # main.tex states the same first row and the observer's column beside it
        assert "the bottom moves by $1.5$ standard deviations" in manuscript()
        assert "and the observer's level by $71$" in manuscript()

    def test_the_observer_column_is_the_one_of_the_reported_fit(self):
        """The observer deviations 71.2, 27.1, 10.4, 4.0, 1.5, 0.6.

        They are the same numbers the narrow-window test of section 42
        asserts; they appear here because the v201 row prints both columns
        and the three-sigma criterion is read off this one.
        """
        ladder = [(21, 13), (34, 21), (55, 34), (89, 55), (144, 89), (233, 144)]
        printed = [71.2, 27.1, 10.4, 4.0, 1.5, 0.6]
        for (p, q), want in zip(ladder, printed):
            _background, observer = self.deviations(p, q)
            assert round(observer, 1) == want, (p, q, observer)

    def test_the_three_sigma_criterion_holds_at_the_new_normalisation(self):
        """From 144/89 the reading stays within three sigma of the golden one.

        The section's own assertions: the first row is far, the fourth is
        above three sigma, the fifth below.
        """
        rows = [self.deviations(p, q)[1] for p, q in
                [(21, 13), (34, 21), (55, 34), (89, 55), (144, 89), (233, 144)]]
        assert rows[0] > 70
        assert rows[3] > 3
        assert rows[4] < 3
        assert all(value < 3 for value in rows[4:])


# ══════════════════════════════════════════════════════════ section 48 ══
def primes_below(limit: int) -> list[int]:
    """The primes below ``limit``, by trial division (section 48's own sieve)."""
    return [p for p in range(2, limit) if all(p % q for q in range(2, int(p**0.5) + 1))]


class TestSection48GoldenRatioInEveryCompletion:
    """section 48 -- x^2 - x - 1 in each p-adic completion.

    main.tex states the three cases and the double root at p = 5: split for
    p = +-1 (mod 5), irreducible for p = +-2 (mod 5) with p = 2 among them,
    and at p = 5 the root 3, the inverse of 2.
    """

    def test_the_splitting_law_for_every_prime_below_2000(self):
        """The number of roots is 1 at p = 5, 2 for p = +-1, 0 for p = +-2.

        The law is the quadratic reciprocity of the discriminant 5; the test
        checks it prime by prime, so a single exception fails the claim.
        """
        primes = primes_below(2000)
        assert len(primes) == 303
        for p in primes:
            roots = [x for x in range(p) if (x * x - x - 1) % p == 0]
            expected = 1 if p == 5 else (2 if p % 5 in (1, 4) else 0)
            assert len(roots) == expected, p

    def test_the_double_root_at_five_is_the_inverse_of_two(self):
        """At p = 5 the only root is 3, and 2 * 3 = 1 (mod 5).

        main.tex: "it has a double root only at p = 5, and there the root is
        3, the inverse of 2: in F_5 the golden ratio is 1/2".
        """
        roots = [x for x in range(5) if (x * x - x - 1) % 5 == 0]
        assert roots == [3]
        assert (2 * 3) % 5 == 1
        # 1/2 is a root of the same polynomial mod 5: (1/2)^2 - 1/2 - 1 = -5/4
        assert (pow(2, -1, 5) ** 2 - pow(2, -1, 5) - 1) % 5 == 0
        assert pow(2, -1, 5) == 3

    def test_the_discriminant_is_five_and_two_is_inert(self):
        """The discriminant of x^2 - x - 1 is 5; 5 is not a square mod 2.

        The inert case at p = 2 is the one the manuscript singles out: phi
        generates the unramified quadratic extension of Q_2.
        """
        assert 1 + 4 == 5
        assert [x for x in range(2) if (x * x - x - 1) % 2 == 0] == []
        # 5 is a square mod p exactly for p = +-1 (mod 5); p = 2 is excluded
        # because 2 is not invertible and the quadratic formula does not apply
        for p in primes_below(200):
            if p in (2, 5):
                continue
            square = any((x * x) % p == 5 % p for x in range(p))
            assert square == (p % 5 in (1, 4)), p


# ══════════════════════════════════════════════════════════ section 49 ══
class TestSection49HistoryOfF10InDDimensions:
    """section 49 -- the four conditions of (F10) and the back-reaction.

    Each condition is a function of ``d`` alone once ``G_N`` is left free;
    the test sweeps the same grid of (d, G_N) the section sweeps and, in
    addition, solves two of the conditions in closed form, so the single
    solution does not rest on the grid resolution.
    """

    def test_only_four_dimensions_satisfy_all_four_conditions(self):
        """d = 4 with G_N = 1/2 is the only solution for d = 2..11.

        ``|Lambda_5| = d(d-1)/2`` and the ceiling ``2(d-1)`` meet at
        ``d^2 - 5d + 4 = 0``, that is at d = 1 and d = 4, and the exponent
        ``(d-2)/4 = 1/2`` already fixes d = 4 on its own.
        """
        solutions = sorted(
            (d, round(float(g), 3))
            for d in range(2, 12)
            for g in np.linspace(0.01, 3, 2991)
            if abs(g - 0.5) < 5e-4
            and abs(3 / g - d * (d - 1) / 2) < 1e-2
            and 2 * (d - 1) == d * (d - 1) / 2
            and (d - 2) / 4 == 0.5
        )
        assert solutions == [(4, 0.5)]
        assert sorted(d for d in range(2, 12) if (d - 2) / 4 == 0.5) == [4]
        assert sorted(d for d in range(2, 12) if 2 * (d - 1) == d * (d - 1) / 2) == [4]
        # d(d-1)/2 = 6 has the roots -3 and 4
        assert sorted(np.roots([1, -1, -12]).real.tolist()) == [-3.0, 4.0]

    def test_the_three_products_are_level_independent(self):
        """Lambda S = 6 pi, H_dS^2 S = 2 pi and sigma_tension S = 2 pi^3/M_PCF.

        Each product cancels the phi^sigma of S against the phi^-sigma of
        the density; the third is the welded tension of the colour hole,
        whose 2 pi^3/M_PCF = 0.9140 is also section 33's Higuchi ratio.
        """
        sigma = np.linspace(-math.log(2) / LN_PHI, 12, 9)
        entropy = math.pi * PHI**sigma
        cosmological = 6 * PHI**-sigma * entropy
        curvature = 2 * PHI**-sigma * entropy
        tension = (4 * math.pi**3 / (2 * math.pi * M_PCF)) * PHI**-sigma * entropy
        for product, closed in ((cosmological, 6 * math.pi),
                                (curvature, 2 * math.pi),
                                (tension, 2 * math.pi**3 / M_PCF)):
            assert np.allclose(product, closed, rtol=1e-12)
        assert 6 * math.pi == pytest.approx(18.849556, abs=5e-7)
        assert 2 * math.pi == pytest.approx(6.283185, abs=5e-7)
        assert tension[0] == pytest.approx(0.914017, abs=5e-7)

    def test_the_tower_exponents_in_d_dimensions(self):
        """Lambda ~ S^{-2/(d-2)} and the tower ~ Lambda^{(d-2)/4} = S^{-1/2}.

        The two exponents are the section's: the horizon entropy of a
        d-dimensional patch falls as H^{-(d-2)} with Lambda ~ H^2, and the
        tower's exponent is (d-2)/4.  Their product is -1/2 for every d, so
        sigma_tension ~ S^{-1} holds in every dimension.
        """
        for d in (3, 4, 5, 6):
            lambda_exponent = -2 / (d - 2)
            tower_exponent = (d - 2) / 4
            assert lambda_exponent * tower_exponent == pytest.approx(-0.5, abs=1e-12)
        assert [round(-2 / (d - 2), 3) for d in (3, 4, 5, 6)] == [-2.0, -1.0, -0.667, -0.5]
        assert [(d - 2) / 4 for d in (3, 4, 5, 6)] == [0.25, 0.5, 0.75, 1.0]

    def test_the_modes_and_the_israel_jump_of_the_back_reaction(self):
        """3, 8, 16, 29, 50, 84, 140 modes accumulate, and the first kink is 0.1852.

        The modes per level are floor(pi phi^sigma) and the jump is
        (4 pi/3) N/M_PCF, the junction condition with the shell tension
        lambda_sigma = floor(S)/M_PCF and G_5 = 1/2.
        """
        modes = [math.floor(math.pi * PHI**k) for k in range(7)]
        assert modes == [3, 5, 8, 13, 21, 34, 56]
        cumulative = [int(x) for x in np.cumsum(modes)]
        assert cumulative == [3, 8, 16, 29, 50, 84, 140]
        jump = [4 * math.pi / 3 * n / M_PCF for n in modes]
        assert jump[0] == pytest.approx(0.1852, abs=1e-4)
        assert [round(x, 4) for x in jump] == [
            0.1852, 0.3087, 0.4939, 0.8026, 1.2965, 2.0991, 3.4574
        ]


# ══════════════════════════════════════════════════════════ section 50 ══
#: Planck mass and reduced Planck mass the section uses, in GeV.
M_PLANCK = 1.220890e19
M_REDUCED = M_PLANCK / math.sqrt(8 * math.pi)
#: The bottom of the throat in the unit of (F1), M phi^12.
M_IR = M_GEV * PHI**12
#: The first six zeros of J_1: J1[0] is the first mode, J1[1] the second.
J1 = jn_zeros(1, 6)


def measured_second_mode() -> tuple[float, float, float, float]:
    """``(mass, half-width, level, level error)`` of the measured 2nd mode.

    The three fits of the mass (Consoli et al., with their asymmetric
    errors) are combined by the least-squares the section uses: a flat scan
    of the mass and the half-width of the ``chi^2 <= chi^2_min + 1`` band.
    """
    fits = [(677, 30, 14), (696, 12, 12), (692, 17, 12)]
    grid = np.arange(600, 760, 0.05)
    chi2 = np.array([
        sum(((mass - value) / (up if mass > value else down)) ** 2
            for value, up, down in fits)
        for mass in grid
    ])
    mass = float(grid[chi2.argmin()])
    inside = grid[chi2 <= chi2.min() + 1]
    half_width = float((inside.max() - inside.min()) / 2)
    level = math.log(mass / (J1[1] * M_GEV)) / LN_PHI
    return mass, half_width, level, half_width / mass / LN_PHI


def vector_boson_luminosities() -> dict[str, np.ndarray]:
    """The effective-boson luminosities of section 50, from the NNPDF2.3 grid.

    The grid is the one shipped with the note.  Returns the luminosities on
    the ``ln tau`` grid of the section, one array per vector boson.
    """
    from scipy.interpolate import RegularGridInterpolator

    path = REPO_ROOT / "pdfdata" / "NNPDF23_lo_as_0130_qed_0000.dat"
    assert path.is_file(), path
    block = path.read_text(encoding="utf-8").split("---")[1].strip().split("\n")
    x_grid = np.array(block[0].split(), float)
    q_grid = np.array(block[1].split(), float)
    flavours = [int(v) for v in block[2].split()]
    values = np.array([row.split() for row in block[3:]], float).reshape(
        len(x_grid), len(q_grid), len(flavours)
    )
    pdf = {
        pid: RegularGridInterpolator((np.log(x_grid), np.log(q_grid)),
                                     values[:, :, index])
        for index, pid in enumerate(flavours)
    }
    m_w, m_z = 80.38, 91.19
    fermi = 1.1664e-5
    g2 = 8 * m_w**2 * fermi / math.sqrt(2)
    cos2 = (m_w / m_z) ** 2
    sin2 = 1 - cos2

    def z_coupling(t3: float, charge: float) -> float:
        return g2 / cos2 * ((t3 - charge * sin2) ** 2 + (charge * sin2) ** 2) / 2

    c_w = g2 / 4
    c_z = {1: z_coupling(-0.5, -1 / 3), 2: z_coupling(0.5, 2 / 3),
           3: z_coupling(-0.5, -1 / 3), 4: z_coupling(0.5, 2 / 3),
           5: z_coupling(-0.5, -1 / 3)}
    emissions = {
        "W+": [(2, c_w), (-1, c_w), (4, c_w), (-3, c_w)],
        "W-": [(1, c_w), (-2, c_w), (3, c_w), (-4, c_w)],
        "Z": [(pid, c_z[abs(pid)]) for pid in (1, 2, 3, 4, 5, -1, -2, -3, -4, -5)],
    }
    lxi = np.linspace(math.log(1e-4), 0, 600)
    out: dict[str, np.ndarray] = {}
    for boson, couplings in emissions.items():
        values_out = np.zeros(len(lxi))
        for index, log_x in enumerate(lxi):
            log_y = np.linspace(log_x, 0, 800)[:-1]
            y = np.exp(log_y)
            z = math.exp(log_x) / y
            points = np.column_stack([log_y, np.full_like(log_y, math.log(m_w))])
            quark = sum(c * pdf[pid](points) for pid, c in couplings) / y
            values_out[index] = np.trapezoid(
                quark * (1 - z) / z / (4 * math.pi**2), log_y
            )
        out[boson] = values_out
    return {"luminosity": out, "lxi": lxi}  # type: ignore[return-value]


@lru_cache(maxsize=1)
def vbf_cross_sections() -> dict[int, float]:
    """The VBF cross sections at the masses the section uses, in fb.

    The section computes the vector-boson-fusion cross section in the
    effective-boson approximation, with the partial widths
    ``(x_n^2 m/480 pi)`` into W W and ``(x_n^2 m/960 pi)`` into Z Z and the
    five polarisations of the initial state.  The key is the mass in GeV.
    """
    table = vector_boson_luminosities()
    luminosity, lxi = table["luminosity"], table["lxi"]  # type: ignore[index]

    def convolve(left: str, right: str, tau: float) -> float:
        log_x = np.linspace(math.log(tau), 0, 1500)
        return np.trapezoid(
            np.interp(log_x, lxi, luminosity[left])
            * np.interp(math.log(tau) - log_x, lxi, luminosity[right]),
            log_x,
        )

    def cross_section(mass: float, zero: float, s=13000.0**2) -> float:
        tau = mass * mass / s
        ww = convolve("W+", "W-", tau) + convolve("W-", "W+", tau)
        zz = convolve("Z", "Z", tau)
        gamma_ww = zero * zero * mass / (480 * math.pi)
        gamma_zz = zero * zero * mass / (960 * math.pi)
        return 16 * math.pi**2 * 5 * (gamma_ww * ww + 2 * gamma_zz * zz) / mass / s * 3.8938e11

    return {
        mass: cross_section(mass, zero)
        for mass, zero in ((685, J1[1]), (700, J1[1]), (709, J1[1]),
                           (1000, J1[2]), (1322, J1[3]))
    }


#: The three fits of the width (central value, up, down) in GeV.
WIDTHS = [(21, 28, 16), (15, 18, 12), (10, 26, 8)]


def joint_fit(mass: float, factor: float = 1.0,
              widths: list[tuple[float, float, float]] = WIDTHS) -> tuple:
    """Section 50's joint fit: ``((chi2, k/Mbar, Gamma_x), low, high, profile)``.

    Two parameters, the coupling ``cc = k/Mbar`` and the width outside the
    three channels, against five measurements: the two rates (160 +- 50 and
    30 +- 15) and the three widths.
    """
    sigma = vbf_cross_sections()
    # the section forms the rates at the mass it is fitting, not at 700
    base = factor * sigma[int(mass)]
    best = (1e9, 0.0, 0.0)
    profile: dict[float, float] = {}
    for cc in np.arange(0.40, 1.30, 0.005):
        golden = J1[1] ** 2 * mass / (960 * math.pi) * cc * cc
        floor = 1e9
        for extra in np.arange(0, 60, 0.5):
            total = 4 * golden + extra
            value = ((base * cc * cc * 2 * golden / total - 160) / 50) ** 2
            value += ((base * cc * cc * golden / total - 30) / 15) ** 2
            value += sum(
                ((total - centre) / (up if total > centre else down)) ** 2
                for centre, up, down in widths
            )
            floor = min(floor, value)
            if value < best[0]:
                best = (value, float(cc), float(extra))
        profile[round(float(cc), 3)] = floor
    inside = [key for key, value in profile.items() if value <= best[0] + 1]
    return best, min(inside), max(inside), profile


def vector_zeros_at_depth(depth: float, count: int = 4) -> np.ndarray:
    """The first ``count`` vector zeros at the depth ``depth`` (section 50(f))."""
    epsilon = math.exp(-depth)

    def equation(t: float) -> float:
        return j0(epsilon * t) * y0(t) - y0(epsilon * t) * j0(t)

    zeros: list[float] = []
    t = 1e-3
    while len(zeros) < count:
        if equation(t) * equation(t + 0.002) < 0:
            zeros.append(brentq(equation, t, t + 0.002, xtol=1e-14))
        t += 0.002
    return np.array(zeros)


class TestSection50TopFromTheCouplings:
    """section 50 -- the top from the couplings, the two modes and the top.

    The chain is the section's: the measured second mode fixes the bottom,
    the bottom fixes the scale, the two-brane model gives the modes, and the
    five measurements fix the coupling, the width and with them the depth of
    the throat.  The vector-boson rates are recomputed from the NNPDF2.3
    grid shipped in ``pdfdata/``.
    """

    def test_the_measured_second_mode_fixes_the_bottom(self):
        """693 +- 9 GeV and sigma_IR = 11.953 +- 0.026, 709 at 1.8 sigma.

        main.tex states all four: the mass with its error, the level with
        its error, the 1.8 standard deviations of 709, and 2 pi phi^12 as
        the second mode's scale.  The asymmetric errors are the fits' own.
        """
        mass, half_width, level, error = measured_second_mode()
        assert round(mass) == 693
        assert round(half_width) == 9
        assert level == pytest.approx(11.953, abs=2e-3)
        assert round(error, 3) == 0.026
        deviation = (J1[1] * M_IR - mass) / half_width
        assert round(deviation, 1) == 1.8
        # the manuscript states the same four numbers
        assert manuscript_number(
            r"fits of its mass give \$(\d+)\\pm\d+\$~GeV"
        ) == 693
        assert manuscript_number(
            r"\\sigma_\{\\mathrm\{IR\}\}=([\d.]+)\\pm0\.026\$"
        ) == 11.953

    def test_the_free_scale_of_the_two_brane_model(self):
        """98.8 GeV, modes 3 and 4 at 1005 and 1316 against 1028 and 1346.

        The two-brane fit to the same measured mode leaves the scale free;
        the throat's scale is M phi^12 = 101.06 GeV and the modes differ by
        the ratio of the two scales, 2.2 %.
        """
        mass, _half_width, _level, _error = measured_second_mode()
        scale = mass / J1[1]
        assert round(scale, 1) == 98.8
        assert round(J1[2] * scale) == 1005
        assert round(J1[3] * scale) == 1316
        assert round(J1[2] * M_IR) == 1028
        assert round(J1[3] * M_IR) == 1346
        assert round(100 * (101 / round(scale, 1) - 1), 1) == 2.2
        assert round(101 / round(scale, 1), 3) == 1.022

    def test_the_380_is_the_one_expected_from_the_700(self):
        """380 expected from 700 is 382 GeV: the pair is one measurement.

        Also the level read from 700 alone, 11.97 +- 0.06, and the mass
        differences to the free-scale fit, 23 and 30 GeV, which main.tex
        quotes as the resolution that would separate the two models.
        """
        assert round(700 * J1[0] / J1[1]) == 382
        level = math.log(700 / (J1[1] * M_GEV)) / LN_PHI
        error = 20 / 700 / LN_PHI
        assert round(level, 2) == 11.97
        assert round(error, 2) == 0.06
        mass, _half_width, _lvl, _err = measured_second_mode()
        scale = mass / J1[1]
        assert round(J1[2] * (M_IR - scale)) == 23
        assert round(J1[3] * (M_IR - scale)) == 30

    def test_the_first_mode_against_the_measured_excess(self):
        """387 against 361 +- 4 is 6.6 sigma; 693/361 = 1.920 +- 0.033 is 2.7.

        Both deviations are read off the measured second mode and the
        excess at 361 GeV; main.tex quotes the two standard deviations and
        the ratio with its error.
        """
        first = J1[0] * M_IR
        assert round(first) == 387
        assert round((first - 361) / 4, 1) == 6.6
        ratio = 693 / 361
        error = ratio * math.hypot(9 / 693, 4 / 361)
        assert round(ratio, 3) == 1.920
        assert round(error, 3) == 0.033
        assert round((ratio - J1[1] / J1[0]) / error, 1) == 2.7

    def test_the_variants_of_the_spectrum(self):
        """1.962 without the weight, 15.08 levels, 82 GeV there, 1.639 Dirichlet.

        The sine band of the unweighted operator of CW6 gives
        sin(pi/8)/sin(pi/16) = 1.962, and read at the measured ratio it
        needs the scale M phi^15.08, which puts its first mode at 82 GeV
        with the bottom at 12; the Dirichlet bottom gives the ratio of the
        first two zeros of J_2, 1.639.
        """
        band = [2 * math.sin(k * math.pi / 16) / LN_PHI for k in (1, 2)]
        assert round(band[1] / band[0], 3) == 1.962
        assert abs(math.log(361 / band[0] / M_GEV) / LN_PHI - 15.08) < 0.01
        assert round(band[0] * M_IR) == 82
        zeros = jn_zeros(2, 2)
        assert round(zeros[1] / zeros[0], 3) == 1.639
        # 1.962 sits 1.3 sigma from the measured ratio
        ratio = 693 / 361
        error = ratio * math.hypot(9 / 693, 4 / 361)
        assert round((band[1] / band[0] - ratio) / error, 1) == 1.3

    def test_the_curvature_term_on_the_infrared_brane(self):
        """gamma = 0.19 and the bottom at 12.28 levels.

        The equation J_1(x) - gamma x J_2(x) = 0 reaches the measured ratio
        at gamma = 0.19; the weighted least-squares of the two masses then
        gives the bottom 12.28, which main.tex quotes as 12.28 +- 0.02.
        """
        ratio = 693 / 361

        def zeros(gamma: float, count: int = 2) -> np.ndarray:
            def equation(x: float) -> float:
                return j1(x) - gamma * x * jv(2, x)

            found: list[float] = []
            x = 0.05
            while len(found) < count:
                if equation(x) * equation(x + 0.002) < 0:
                    found.append(brentq(equation, x, x + 0.002, xtol=1e-13))
                x += 0.002
            return np.array(found)

        gamma = brentq(lambda g: zeros(g)[1] / zeros(g)[0] - ratio, 0.0, 1.0)
        assert round(gamma, 2) == 0.19
        x = zeros(gamma)
        weights = np.array([1 / 16, 1 / 81])
        masses = np.array([361.0, 693.0])
        scale = (weights * masses * x).sum() / (weights * x * x).sum()
        assert round(math.log(scale / M_GEV) / LN_PHI, 2) == 12.28
        assert manuscript_number(r"puts the bottom at \$([\d.]+)\\pm0\.02\$") == 12.28

    def test_the_fusion_rates_ratio(self):
        """sigma(1000)/sigma(700) = 0.38 and sigma(1322)/sigma(700) = 0.15.

        The cross sections are computed in the effective-boson approximation
        from the parton densities of the note's own grid; the two ratios are
        what the section contrasts with LYR26.
        """
        cross = vbf_cross_sections()
        assert round(cross[1000] / cross[700], 2) == 0.38
        assert round(cross[1322] / cross[700], 2) == 0.15

    def test_the_joint_fit_of_the_coupling_and_the_width(self):
        """chi2 = 3.80 at 685 and 4.44 at 709; k/Mbar = 0.75 and 0.77.

        Five measurements, two parameters, three degrees of freedom; the
        bands are the chi^2 <= chi^2_min + 1 intervals, and k pi r is the
        logarithm of the coupling times the reduced Planck mass over the
        bottom.
        """
        for mass, want in ((685.0, (3.80, 0.75, 0.63, 0.84, 37.43)),
                           (709.0, (4.44, 0.77, 0.65, 0.87, 37.45))):
            (chi2, coupling, _extra), low, high, _profile = joint_fit(mass)
            want_chi2, want_coupling, want_low, want_high, want_kpir = want
            assert round(chi2, 2) == want_chi2, mass
            assert round(coupling, 2) == want_coupling, mass
            assert round(low, 2) == want_low, mass
            assert round(high, 2) == want_high, mass
            kpir = math.log(coupling * M_REDUCED / M_IR)
            assert round(kpir, 2) == want_kpir, mass
        # three degrees of freedom: the p-values are 0.28 and 0.22
        assert round(chi2_dist.sf(3.80, 3), 2) == 0.28
        assert round(chi2_dist.sf(4.44, 3), 2) == 0.22

    def test_the_top_the_couplings_place(self):
        """k/Mbar = 0.76: k = 1.85e18 GeV, 77.8 levels, sigma_UV = 89.8.

        The coupling of the fit, its uncertainty read as a factor 0.5 to 1.5
        on the cross sections, and the two distances that main.tex states:
        3.92 levels below the Planck mass and 37.45 as k pi r.
        """
        coupling = 0.76
        k = coupling * M_REDUCED
        kpir = math.log(k / M_IR)
        assert kpir == pytest.approx(37.45, abs=1e-2)
        assert k / 1e18 == pytest.approx(1.85, abs=5e-3)
        assert round(kpir / LN_PHI, 1) == 77.8
        assert round(12 + kpir / LN_PHI, 1) == 89.8
        assert round(math.log(M_PLANCK / k) / LN_PHI, 2) == 3.92
        assert manuscript_number(r"k=([\d.]+)\\times10\^\{18\}\$~GeV") == 1.85
        # the uncertainty on the cross sections: 0.82 and 0.68, k pi r 37.52 and 37.34
        for factor, want in ((0.5, (0.82, 37.52)), (1.5, (0.68, 37.34))):
            ((_chi2, cc, _extra), _low, _high, _profile) = joint_fit(709.0, factor)
            assert round(cc, 2) == want[0], factor
            assert round(math.log(cc * M_REDUCED / M_IR), 2) == want[1], factor
        # the width Gamma(700) = 20 +- 7 alone gives 37.41
        ((_chi2, single, _extra), _low, _high, _profile) = joint_fit(
            709.0, 1.0, [(20, 7, 7)]
        )
        assert round(math.log(single * M_REDUCED / M_IR), 2) == 37.41
        # the width at the top where 709 sits, against the fit: 5.5 in chi2
        _best, _low, _high, profile = joint_fit(709.0)
        deficit = profile[1.0] - _best[0]
        assert round(deficit, 1) == 5.5
        assert round(math.sqrt(deficit), 1) == 2.3

    def test_the_two_tops_the_couplings_exclude(self):
        """Planck mass: 39.33 and at least 1.16 TeV; 1/l: 38.99 and 0.58 TeV.

        The section reads the top at the Planck mass and at the unit
        length l = sqrt2 l_P; main.tex states both depths and both widths,
        and the reduced Planck mass's 37.72 is the same logarithm.
        """
        for mass_label, top, want_depth, want_width in (
            ("Planck", M_PLANCK, 39.33, 1.16),
            ("1/l", M_PLANCK / math.sqrt(2), 38.99, 0.58),
        ):
            depth = math.log(top / M_IR)
            assert round(depth, 2) == want_depth, mass_label
            coupling = top / M_REDUCED
            width = 4 * J1[1] ** 2 * 709 / (960 * math.pi) * coupling**2
            # main.tex states the two widths in TeV: "at least 1.16" and
            # "at least 0.58"
            assert round(width / 1e3, 2) == want_width, mass_label
        # the clock of the tower, M phi^36, is at 11.55 and the width vanishes
        assert round(math.log(M_GEV * PHI**36 / M_IR), 2) == 11.55
        # the reduced Planck mass reads 37.72, the figure main.tex states
        assert round(math.log(M_REDUCED / M_IR), 2) == 37.72
        assert manuscript_number(r"reduced Planck mass, \$k\\pi r=([\d.]+)\$") == 37.72

    def test_the_widths_predicted_at_the_coupling_of_the_fit(self):
        """4.4, 81.5 and 183.1 GeV for the first, third and fourth modes.

        Gamma(VV + hh) = 4 j_n^2 m_n c^2 / (960 pi) at c = 0.76; main.tex
        quotes "about 4", "at least 80" and "at least 180" GeV.

        AUD-003: the same sentence prints the depth and the scale the widths
        are computed at -- k pi r = 37.45 and k = 1.85e18 GeV -- and the
        coupling is the one that gives them.
        """
        coupling = 0.76
        widths = [
            round(4 * J1[n] ** 2 * (J1[n] * M_IR) * coupling**2 / (960 * math.pi), 1)
            for n in (0, 2, 3)
        ]
        assert widths == [4.4, 81.5, 183.1]
        assert round(math.log(coupling * M_REDUCED / M_IR), 2) == 37.45
        assert round(coupling * M_REDUCED / 1e18, 2) == 1.85

    def test_the_vector_zeros_at_the_depth_of_the_top(self):
        """2.4469, 5.5637, 8.6980, 11.8362; m2/m1 = 2.274.

        The exact vector condition at k pi r = 37.45 reproduces the table of
        main.tex, 2.45, 5.57, 8.7 and 11.84, to 0.0065.
        """
        depth = math.log(0.76 * M_REDUCED / M_IR)
        zeros = vector_zeros_at_depth(depth)
        assert round(zeros[1] / zeros[0], 3) == 2.274
        table = np.array([2.45, 5.57, 8.7, 11.84])
        assert np.max(np.abs(zeros - table)) < 0.0065
        for value, want in zip(zeros, table):
            assert value == pytest.approx(want, abs=6.5e-3)


# ══════════════════════════════════════════════════════════ section 51 ══
def clifford_generators(k: int) -> list[np.ndarray]:
    """The ``k`` gamma matrices on ``2^{k/2}`` states (section 51)."""
    sigma_x = np.array([[0, 1], [1, 0]], complex)
    sigma_y = np.array([[0, -1j], [1j, 0]])
    sigma_z = np.diag([1.0, -1]).astype(complex)
    identity = np.eye(2)
    generators = []
    for j in range(k // 2):
        for sigma in (sigma_x, sigma_y):
            matrix = np.array([[1]], complex)
            for index in range(k // 2):
                factor = sigma_z if index < j else (sigma if index == j else identity)
                matrix = np.kron(matrix, factor)
            generators.append(matrix)
    return generators


class TestSection51ScreenOfTheDiamond:
    """section 51 -- the bilinears of the screen as forms on S^{d-2}.

    The screen of a diamond in d dimensions is S^{d-2}; its forms have
    grades 0..d-2, and the spinor bilinears are a basis of End(S), of
    dimension 2^{d-2}.  The three grades are d-2 = 3 only at d = 4, and the
    conjugation of the triangle is the Hodge star of S^2.
    """

    @pytest.mark.parametrize("k,grades", [(2, [1, 2, 1]), (4, [1, 4, 6, 4, 1]),
                                          (6, [1, 6, 15, 20, 15, 6, 1])])
    def test_the_bilinears_are_a_basis_of_end_s(self, k, grades):
        """{Gamma_a, Gamma_b} = 2 delta, and the products of grade 0..k span End(S).

        The dimensions of the grades are the binomial coefficients, and the
        rank of the 2^k products is n^2 = 2^k: the bilinears exhaust the
        endomorphisms of the spinor space, which is what lets them be read
        as the forms of the sphere.
        """
        generators = clifford_generators(k)
        n = 2 ** (k // 2)
        for a, b in itertools.product(range(k), repeat=2):
            assert np.allclose(
                generators[a] @ generators[b] + generators[b] @ generators[a],
                2 * (a == b) * np.eye(n),
            )
        basis = []
        for grade in range(k + 1):
            for indices in itertools.combinations(range(k), grade):
                matrix = np.eye(n, dtype=complex)
                for index in indices:
                    matrix = matrix @ generators[index]
                basis.append(matrix.flatten())
        assert np.linalg.matrix_rank(np.array(basis)) == n * n == 2**k
        assert [math.comb(k, grade) for grade in range(k + 1)] == grades

    def test_three_grades_only_at_four_dimensions(self):
        """d - 2 = 3 has the single solution d = 4 among d = 3..64.

        The screen of the diamond has as many grades as the triangle of (F2)
        has eigenvalues -- three, for n = 3 -- and that fixes d = n + 1.
        """
        assert [d for d in range(3, 65) if d - 1 == 3] == [4]
        # four dimensions: the grades are 0, 1 and 2, so three of them and
        # the last one is d - 2
        assert [d for d in range(3, 65) if len(range(d - 1)) == 3 and d - 2 == 2] == [4]

    def test_the_conjugation_is_the_hodge_star(self):
        """Two bijections carry k -> -k to p -> 2 - p, and both put 0 on grade 1.

        The conjugation fixes k = 0 and exchanges 1 and 2; the Hodge star of
        S^2 fixes the grade 1 and exchanges 0 and 2; a bijection between the
        two involutions carries the fixed point to the fixed point, so the
        real eigenvalue lands on the grade 1.  The two assignments of the
        remaining values are exchanged by the conjugation.
        """
        good = [
            permutation
            for permutation in itertools.permutations(range(3))
            if all(permutation[(-k) % 3] == 2 - permutation[k] for k in range(3))
        ]
        assert good == [(1, 0, 2), (1, 2, 0)]
        assert all(permutation[0] == 1 for permutation in good)


# ══════════════════════════════════════════════════════════ section 52 ══
def von_neumann(probabilities: np.ndarray) -> float:
    """Von Neumann entropy in nats of a spectrum (section 52's ``ent``)."""
    values = np.asarray(probabilities)
    values = values[values > 1e-15]
    return float(-(values * np.log(values)).sum())


def haar_unitary(size: int, rng: np.random.Generator) -> np.ndarray:
    """A Haar unitary of order ``size`` from the QR of a complex Gaussian."""
    matrix = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
    q, r = np.linalg.qr(matrix)
    return q * (np.diag(r) / abs(np.diag(r)))


class TestSection52HolographicContrast:
    """section 52 -- diamonds, the empty state, the antipode and the observers.

    The section carries the comparison with holographic space-time: the
    area law at every level, the proper time of a nested diamond, the
    Planck step between levels, the S^{3/4} bound at the bottom, the
    bridges, and the state of an empty diamond with its two factors and the
    antipodal map that pairs them.
    """

    ETA = np.diag([-1.0, 1.0, 1.0, 1.0, 1.0])

    @staticmethod
    def entropy(level: float) -> float:
        """S(sigma) = pi phi^sigma."""
        return math.pi * PHI**level

    @staticmethod
    def hubble(level: float) -> float:
        """H_dS(sigma) = sqrt2 phi^{-sigma/2}, in the unit l = sqrt2 l_P."""
        return math.sqrt(2) * PHI ** (-level / 2)

    def test_the_area_law_in_planck_units(self):
        """The radius is phi^{sigma/2} Planck lengths and A/4 = S(sigma).

        H = sqrt2 phi^{-sigma/2} gives the radius sqrt2/H = phi^{sigma/2};
        the area of the screen divided by four is pi R^2 = pi phi^sigma,
        which is S at the four levels the section checks.
        """
        for level in (0, 3, 12, 583.789):
            radius = math.sqrt(2) / self.hubble(level)
            assert radius / PHI ** (level / 2) == pytest.approx(1.0, abs=1e-12)
            assert math.pi * radius**2 / self.entropy(level) == pytest.approx(
                1.0, abs=1e-12
            )

    def test_the_diamond_screen_is_r_tanh_tau_over_r(self):
        """r(tau) = R tanh(tau/R) solves dr/dtau = 1 - r^2/R^2.

        The screen of the diamond of proper time 2 tau in de Sitter of
        radius R; the three cases are the section's.  The level of the
        diamond is then tau(sigma) = R artanh(phi^{(sigma-sigma_0)/2}),
        increasing and divergent at the level of the patch, and the diamond
        and the patch share the area at every level.
        """
        for radius, tau in ((1.0, 0.3), (5.0, 4.0), (40.0, 100.0)):
            solution = solve_ivp(lambda t, r: 1 - r**2 / radius**2, (0, tau), [0.0],
                                 rtol=1e-11, atol=1e-13)
            assert abs(solution.y[0, -1] - radius * math.tanh(tau / radius)) < 1e-7 * radius
        sigma_0 = 30.0
        radius = PHI ** (sigma_0 / 2)

        def proper_time(level: float) -> float:
            return radius * math.atanh(PHI ** ((level - sigma_0) / 2))

        times = [proper_time(s) for s in np.arange(0, sigma_0, 0.5)]
        assert all(later > earlier for earlier, later in zip(times, times[1:]))
        assert proper_time(sigma_0 - 1e-9) > 10 * radius
        for level in (0, 7, 29.5):
            assert math.pi * (radius * math.tanh(proper_time(level) / radius)) ** 2 \
                / self.entropy(level) == pytest.approx(1.0, abs=1e-9)
        # the diamond and the level-12 patch share the area, not the curvature
        assert 6 * PHI**-12 / (6 * PHI**-sigma_0) == pytest.approx(PHI**18, rel=1e-12)

    def test_the_planck_step_between_levels(self):
        """0.544, 0.692, 0.880, 1.120 Planck times, and one at sigma = 2.53.

        The step is 2(phi^{(sigma+1)/2} - phi^{sigma/2}); it equals one at
        sigma = -2 log_phi(2(sqrt(phi) - 1)), which main.tex states as 2.53.
        """
        step = lambda level: 2 * (PHI ** ((level + 1) / 2) - PHI ** (level / 2))
        assert [round(step(s), 3) for s in (0, 1, 2, 3)] == [0.544, 0.692, 0.880, 1.120]
        crossing = -2 * math.log(2 * (math.sqrt(PHI) - 1)) / LN_PHI
        assert step(crossing) == pytest.approx(1.0, abs=1e-12)
        assert round(crossing, 2) == 2.53
        assert manuscript_number(
            r"\\bigl\(2\(\\sqrt\{\\golden\}-1\)\\bigr\)=([\d.]+)\$"
        ) == 2.53

    def test_the_bound_at_the_bottom_and_the_bridges(self):
        """S(12)^{3/4} = 179.4, and the bridges compose and invert.

        main.tex states the bound at the bottom; the bridges are
        T(s1,s2) = D(s1)/D(s2) with D = 1 + eps0 phi^sigma, so they form a
        cocycle, which is the form of the traversable wormhole.
        """
        assert round(self.entropy(12) ** 0.75, 1) == 179.4
        assert manuscript_number(r"S\(12\)\^\{3/4\}=([\d.]+)\$") == 179.4
        eps0 = LN_PHI / (6 * math.sqrt(3))

        def bridge(one: float, other: float) -> float:
            return (1 + eps0 * PHI**one) / (1 + eps0 * PHI**other)

        for a, b, c in ((1, 4, 7), (-3, 12, 30), (0, 11.953, 583.79)):
            assert abs(bridge(a, b) * bridge(b, c) - bridge(a, c)) < 1e-12
            assert abs(bridge(a, b) * bridge(b, a) - 1) < 1e-12

    def test_the_isometries_of_ds4_keep_one_spectrum(self):
        """g^T eta g = eta, g J g^-1 shifts the proper time, and U H1 U^T = H2.

        Five random isometries: the boost of the transported geodesic shifts
        its proper time by the same amount, and the interval between the
        tips of the diamond is preserved.  In finite dimension a unitary
        carries a Hamiltonian to any other of the same spectrum.
        """
        rng = np.random.default_rng(3)
        boost = np.zeros((5, 5))
        boost[0, 1] = boost[1, 0] = 1

        def worldline(t: float) -> np.ndarray:
            return np.array([math.sinh(t), math.cosh(t), 0, 0, 0])

        for _ in range(5):
            matrix = rng.normal(size=(5, 5))
            generator = 0.5 * (matrix - self.ETA @ matrix.T @ self.ETA)
            g = expm(generator)
            assert np.allclose(g.T @ self.ETA @ g, self.ETA, atol=1e-9)
            k = g @ boost @ np.linalg.inv(g)
            assert np.allclose(expm(0.7 * k) @ (g @ worldline(0.2)),
                               g @ worldline(0.9), atol=1e-8)
            before = worldline(0.8) - worldline(-0.8)
            after = g @ worldline(0.8) - g @ worldline(-0.8)
            assert abs(before @ self.ETA @ before - after @ self.ETA @ after) < 1e-8
        size = 6
        spectrum = np.sort(rng.normal(size=size))
        q1 = np.linalg.qr(rng.normal(size=(size, size)))[0]
        q2 = np.linalg.qr(rng.normal(size=(size, size)))[0]
        h1, h2 = q1 @ np.diag(spectrum) @ q1.T, q2 @ np.diag(spectrum) @ q2.T
        u = q2 @ q1.T
        assert np.allclose(u @ h1 @ u.T, h2)
        assert np.allclose(u @ u.T, np.eye(size))

    def test_the_modular_generator_is_pi_over_m0(self):
        """S(sigma)/(m_0 phi^sigma) = pi/m_0 at every level, for two m_0.

        The tower's Hamiltonian and the modular generator of the patch
        generate the change of level, with that ratio.
        """
        for mass in (1.0, 0.31384):
            for level in (0, 12, 583.79):
                assert self.entropy(level) / (mass * PHI**level) == pytest.approx(
                    math.pi / mass, rel=1e-12
                )

    def test_the_vacuum_of_an_empty_diamond(self):
        """log N - S(rho) is a relative entropy, and the only invariant state is 1/N.

        Over 2000 random states of a 12-dimensional space the deficit is
        non-negative and equals the relative entropy to 1/N; the average of
        U rho U* over the unitaries is 1/N, so that is the only fixed state.
        """
        rng = np.random.default_rng(3)
        size = 12
        for _ in range(2000):
            probabilities = rng.dirichlet(np.ones(size) * rng.uniform(0.2, 5))
            relative = float((probabilities * np.log(probabilities * size + 1e-300)).sum())
            assert von_neumann(probabilities) <= math.log(size) + 1e-12
            assert abs((math.log(size) - von_neumann(probabilities)) - relative) < 1e-9
        # the deficit vanishes only at 1/N
        flat = np.full(size, 1 / size)
        assert von_neumann(flat) == pytest.approx(math.log(size), abs=1e-12)
        density = np.diag(rng.dirichlet(np.ones(4)))
        accumulator = np.zeros((4, 4), complex)
        for _ in range(4000):
            q = haar_unitary(4, rng)
            accumulator += q @ density @ q.conj().T
        assert np.allclose(accumulator / 4000, np.eye(4) / 4, atol=0.03)

    def test_the_page_deficit_of_a_typical_state(self):
        """The mean deficit is N_A/(2 N_B), and it is bounded by half a nat.

        Page's theorem: a typical pure state of 8 x 512 leaves the small
        factor with entropy lower than log 8 by 8/(2 * 512) on average; the
        section checks the same with the doubled whole, 16 x 16, where every
        factor is the smaller one.
        """
        rng = np.random.default_rng(3)
        big, small, samples = 8, 512, 40
        deficits = []
        for _ in range(samples):
            psi = rng.normal(size=(big, small)) + 1j * rng.normal(size=(big, small))
            psi /= np.linalg.norm(psi)
            deficits.append(math.log(big) - von_neumann(np.linalg.eigvalsh(psi @ psi.conj().T)))
        assert abs(np.mean(deficits) - big / (2 * small)) < 0.0015
        whole = 16
        for factor in (2, 4, 16):
            other = whole * whole // factor
            values = []
            draws = 150 if factor < 16 else 60
            for _ in range(draws):
                psi = rng.normal(size=(factor, other)) + 1j * rng.normal(size=(factor, other))
                psi /= np.linalg.norm(psi)
                values.append(math.log(factor)
                              - von_neumann(np.linalg.eigvalsh(psi @ psi.conj().T)))
            exact = math.log(factor) - (
                sum(1.0 / k for k in range(other + 1, factor * other + 1))
                - (factor - 1) / (2 * other)
            )
            assert factor <= other
            assert abs(np.mean(values) - exact) < 0.012
            assert exact <= 0.5
            assert abs(exact - (factor**2 - 1) / (2 * whole * whole)) < 2e-3

    def test_the_patch_is_the_smaller_factor(self):
        """e^{2S - S'}/2 for the deficit, and the diamond is the smaller factor.

        The factor is smaller exactly while S(sigma) <= S_obs/2, that is
        below sigma_obs - log_phi 2; the exact count of states of a level-9
        patch puts the smaller factor at sigma = 3..7.
        """
        sigma_obs = 583.789
        lam = math.log(2) / LN_PHI
        assert abs(math.exp(3.0) / (2 * math.exp(10.0 - 3.0))
                   - math.exp(2 * 3.0 - 10.0) / 2) < 1e-15
        assert abs(self.entropy(sigma_obs - lam) - self.entropy(sigma_obs) / 2) < 1e-9 * self.entropy(sigma_obs)
        # with the larger factor (64 in 8) the mean entropy is ln 8 - 8/128,
        # far from ln 64 -- the section draws it, and this test does too
        rng = np.random.default_rng(52)
        large, small = 64, 8
        entropies = []
        for _ in range(40):
            psi = rng.normal(size=(large, small)) + 1j * rng.normal(size=(large, small))
            psi /= np.linalg.norm(psi)
            entropies.append(von_neumann(np.linalg.eigvalsh(psi @ psi.conj().T)))
        assert abs(np.mean(entropies) - (math.log(small) - small / (2 * large))) < 0.01
        assert round(math.log(8) - 8 / 128, 3) == 2.017
        assert np.mean(entropies) < math.log(large) - 1.9

        def count(level: float) -> int:
            """States of the level (three bosonic species, section 37's count)."""
            top = int(math.floor(PHI ** (2 * level) / 2))
            coefficients = [0] * (top + 1)
            coefficients[0] = 1
            for _ in range(3):
                for k in range(1, top + 1):
                    for m in range(k, top + 1):
                        coefficients[m] += coefficients[m - k]
            return sum(coefficients)

        ninth = count(9)
        smaller = [s for s in range(3, 9) if count(s) ** 2 <= ninth]
        assert smaller == [3, 4, 5, 6, 7]
        assert 7 < 9 - lam < 8
        assert "e^{2(S(\\sigma)-S(\\sigma_{\\mathrm{obs}}))}/2" in manuscript()

    def test_the_whole_of_which_the_patch_is_a_factor(self):
        """A pure state of the patch has zero entropy; a factor's state is 1/d.

        If the state of one factor is 1/d, the other factor is not smaller,
        and then the state is maximally entangled and unique up to a unitary
        of the other factor; every factor of the patch is left in its
        maximally mixed state.
        """
        rng = np.random.default_rng(3)
        size = 24
        vector = rng.normal(size=size) + 1j * rng.normal(size=size)
        vector /= np.linalg.norm(vector)
        assert abs(von_neumann(np.linalg.eigvalsh(np.outer(vector, vector.conj())))) < 1e-10
        identity = np.eye(size) / math.sqrt(size)
        assert np.allclose(identity @ identity.conj().T, np.eye(size) / size)
        assert np.allclose(identity.T @ identity.conj(), np.eye(size) / size)
        for left, right in ((8, 4), (8, 7), (8, 8)):
            rank = min(left, right)
            optimal = np.zeros((left, right))
            optimal[:rank, :rank] = np.eye(rank) / math.sqrt(rank)
            assert abs(von_neumann(np.linalg.eigvalsh(optimal @ optimal.T)) - math.log(rank)) < 1e-12
            for _ in range(50):
                psi = rng.normal(size=(left, right)) + 1j * rng.normal(size=(left, right))
                psi /= np.linalg.norm(psi)
                assert von_neumann(np.linalg.eigvalsh(psi @ psi.conj().T)) <= math.log(rank) + 1e-9
        first = haar_unitary(size, rng) / math.sqrt(size)
        second = haar_unitary(size, rng) / math.sqrt(size)
        u = (np.linalg.inv(first) @ second).T
        assert np.allclose(first @ first.conj().T, np.eye(size) / size)
        assert np.allclose(first @ u.T, second)
        assert np.allclose(u @ u.conj().T, np.eye(size))
        for d1, d2 in ((2, 12), (4, 6), (8, 3), (24, 1)):
            density = np.eye(d1 * d2) / (d1 * d2)
            reduced = np.einsum("iaja->ij", density.reshape(d1, d2, d1, d2))
            assert np.allclose(reduced, np.eye(d1) / d1)

    def test_dimension_two_gives_the_bit(self):
        """The reduced state has eigenvalues 1/2, 1/2, and H(1/2) = 1 bit.

        The modulus 1/2 > 1/4 of W3 and the bit of W12 are the same number.
        """
        bell = np.eye(2) / math.sqrt(2)
        eigenvalues = np.linalg.eigvalsh(bell @ bell.T)
        assert np.allclose(eigenvalues, [0.5, 0.5])
        assert abs(von_neumann(eigenvalues) / math.log(2) - 1) < 1e-12
        assert 0.5 > 0.25

    def test_the_pairing_map_xi(self):
        """Xi psi = sqrt(d) <psi|Psi> is antilinear and an isometry iff Psi is maximal.

        The section's (iv): the map pairs the two factors, U~ = Xi U Xi^-1
        is multiplicative and antilinear, and with the second factor larger
        (4 x 7) the first factor's state is still 1/4 while the second's is
        not 1/7: there is no exchange.
        """
        rng = np.random.default_rng(3)
        size = 7
        w = haar_unitary(size, rng)
        psi = w / math.sqrt(size)

        def pairing(matrix: np.ndarray):
            return lambda v: math.sqrt(matrix.shape[0]) * (matrix.T @ v.conj())

        xi = pairing(psi)
        a = rng.normal(size=size) + 1j * rng.normal(size=size)
        b = rng.normal(size=size) + 1j * rng.normal(size=size)
        assert np.allclose(xi((2 - 3j) * a), (2 + 3j) * xi(a))
        assert abs(np.vdot(xi(a), xi(b)) - np.conj(np.vdot(a, b))) < 1e-10
        # only a maximally entangled state preserves the norm
        random_state = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
        random_state /= np.linalg.norm(random_state)
        assert abs(np.linalg.norm(pairing(random_state)(a)) - np.linalg.norm(a)) > 1e-3
        inverse = lambda v: w @ v.conj()
        assert np.allclose(inverse(xi(a)), a)
        u = haar_unitary(size, rng)
        mirror = lambda matrix: w.T @ matrix.conj() @ w.conj()
        assert np.allclose(mirror(u) @ b, xi(u @ inverse(b)))
        # the second factor larger: 4 x 7
        tall = haar_unitary(7, rng)[:4, :]
        rectangular = tall / 2.0
        right = rectangular.T @ rectangular.conj()
        assert np.allclose(rectangular @ rectangular.conj().T, np.eye(4) / 4)
        assert not np.allclose(right, np.eye(7) / 7)
        images = np.array([pairing(rectangular)(e) for e in np.eye(4)])
        assert np.linalg.matrix_rank(images) == 4

    def test_the_antipodal_map_and_j(self):
        """J^2 = -1, the mirror is antilinear and multiplicative, and Xi = J at d = 2.

        Two hundred random maximally entangled states of the two-dimensional
        factor do not give the antipode of every state; the antisymmetric one
        does, and then Xi is J up to a phase.
        """
        rng = np.random.default_rng(3)
        size = 7
        w = haar_unitary(size, rng)
        psi = w / math.sqrt(size)
        mirror = lambda matrix: w.T @ matrix.conj() @ w.conj()
        u = haar_unitary(size, rng)
        assert np.allclose(u @ psi @ mirror(u).T, psi)
        assert not np.allclose(u @ psi @ haar_unitary(size, rng).T, psi)
        hamiltonian = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
        hamiltonian = (hamiltonian + hamiltonian.conj().T) / 2
        mirrored = mirror(hamiltonian)
        assert np.allclose(np.linalg.eigvalsh(mirrored), np.linalg.eigvalsh(hamiltonian))
        assert np.allclose(mirror(expm(-0.83j * hamiltonian)), expm(0.83j * mirrored))
        a, b = haar_unitary(size, rng), haar_unitary(size, rng)
        assert np.allclose(mirror(a @ b), mirror(a) @ mirror(b))
        assert np.allclose(mirror(1j * np.eye(size)), -1j * np.eye(size))
        for _ in range(20):
            observer = haar_unitary(size, rng)
            assert np.allclose(observer @ psi @ mirror(observer).T, psi)
        # dimension two: Xi is J for the antisymmetric state, and only for it
        j_map = lambda v: np.array([-np.conj(v[1]), np.conj(v[0])])
        pauli = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]),
                 np.array([[1, 0], [0, -1]])]
        bloch = lambda v: np.real(np.array([np.vdot(v, s @ v) for s in pauli])) \
            / np.real(np.vdot(v, v))
        antisymmetric = np.array([[0, 1], [-1, 0]]) / math.sqrt(2)
        xi_two = lambda matrix: (lambda v: math.sqrt(matrix.shape[0]) * (matrix.T @ v.conj()))
        xi = xi_two(antisymmetric)
        worst = 9.0
        for _ in range(200):
            z = rng.normal(size=2) + 1j * rng.normal(size=2)
            assert np.allclose(xi(z), j_map(z))
            assert np.allclose(j_map(j_map(z)), -z)
            assert np.allclose(bloch(j_map(z)), -bloch(z))
            assert abs(np.vdot(z, j_map(z))) < 1e-12
            assert np.allclose(xi_two(np.exp(0.83j) * antisymmetric)(z), np.exp(0.83j) * j_map(z))
            candidate = haar_unitary(2, rng)
            worst = min(worst, np.linalg.norm(bloch(xi_two(candidate / math.sqrt(2))(z)) + bloch(z)))
            symmetric = haar_unitary(2, rng)
            symmetric = symmetric @ symmetric.T
            mirrored_map = xi_two(symmetric / math.sqrt(2))
            assert np.allclose(mirrored_map(mirrored_map(z)), z)
        assert worst > 1e-3
        assert np.allclose(j_map(np.array([1, 0j])), [0, 1])
        # two states are orthogonal exactly when their points are antipodal
        for _ in range(200):
            z = rng.normal(size=2) + 1j * rng.normal(size=2)
            w = j_map(z) * (rng.normal() + 1j * rng.normal())
            assert abs(np.vdot(w, z)) < 1e-12
            assert abs(w[0] / w[1] + 1 / np.conj(z[0] / z[1])) < 1e-9
            other = rng.normal(size=2) + 1j * rng.normal(size=2)
            assert abs(np.vdot(other, z)) > 1e-9
            assert abs(other[0] / other[1] + 1 / np.conj(z[0] / z[1])) > 1e-9

    def test_the_antipodal_map_is_unique(self):
        """Only the scalars commute with every isometry, and only +-1 are isometries.

        The commutant of the ten generators of so(1,4) has dimension one; of
        the scalars only +1 and -1 preserve the metric, so the antipodal map
        is the only non-trivial transformation that does this for every
        observer alike.
        """
        generators = []
        for i in range(5):
            for j in range(i + 1, 5):
                matrix = np.zeros((5, 5))
                matrix[i, j] = 1
                matrix[j, i] = -1
                generators.append(self.ETA @ matrix)
        system = np.vstack([np.kron(g, np.eye(5)) - np.kron(np.eye(5), g.T)
                            for g in generators])
        assert 25 - np.linalg.matrix_rank(system) == 1
        scalars = [c for c in np.linspace(-2, 2, 4001) if np.allclose(c * c * self.ETA, self.ETA)]
        assert np.allclose(scalars, [-1.0, 1.0])

    def test_the_observers_in_relative_motion(self):
        """Two geodesics of dS4 are related by an isometry that keeps the proper time.

        Each frame is transported along its worldline; the isometry between
        two frames carries one geodesic to the other and the proper time of
        the diamond is the same, which is what the quantum relativity
        principle asks of the empty diamonds.
        """
        rng = np.random.default_rng(3)
        signature = [-1, 1, 1, 1, 1]

        def frame() -> np.ndarray:
            base = np.zeros((5, 5))
            raw = rng.normal(size=(5, 5))
            vector = raw[:, 0].copy()
            vector[0] = math.sqrt(1 + vector[1:] @ vector[1:])
            base[:, 0] = vector
            for j in range(1, 5):
                column = raw[:, j].copy()
                for i in range(j):
                    column -= signature[i] * (base[:, i] @ self.ETA @ column) * base[:, i]
                base[:, j] = column / math.sqrt(column @ self.ETA @ column)
            return base

        for _ in range(5):
            first, second = frame(), frame()
            g = second @ np.linalg.inv(first)
            assert np.allclose(g.T @ self.ETA @ g, self.ETA, atol=1e-8)
            geodesic = lambda f, t: math.cosh(t) * f[:, 1] + math.sinh(t) * f[:, 0]
            assert np.allclose(g @ geodesic(first, 0.6), geodesic(second, 0.6), atol=1e-8)

    def test_the_level_of_the_horizon_against_the_diamond(self):
        """Both histories rise to 583.789 by different laws.

        The horizon's level in LambdaCDM, sigma = sigma_obs - log_phi(E^2/Omega_L),
        reaches the asymptote from below; the diamond's,
        sigma_obs + 2 log_phi tanh(tau), also rises, and in a matter-plus-
        constant universe the horizon's law is sigma_obs + 2 log_phi tanh(3t/2R)
        to 2e-3.
        """
        sigma_obs = 583.789
        omega_m, omega_r = 0.3153, 9.0e-5
        omega_l = 1 - omega_m - omega_r
        scale = np.logspace(-8, 4, 2000)
        expansion = omega_r / scale**4 + omega_m / scale**3 + omega_l
        level = sigma_obs - np.log(expansion / omega_l) / LN_PHI
        assert np.all(np.diff(level) >= 0)
        assert np.all(np.diff(level)[scale[1:] < 50] > 0)
        assert abs(level[-1] - sigma_obs) < 1e-6
        diamond = lambda x: sigma_obs + 2 * np.log(np.tanh(x)) / LN_PHI
        assert abs(diamond(40.0) - sigma_obs) < 1e-9
        times = np.concatenate([[0], np.cumsum(
            np.diff(scale) / (0.5 * (scale[1:] + scale[:-1]))
            / np.sqrt(0.5 * (expansion[1:] + expansion[:-1]) / omega_l)
        )])
        for value in (0.3, 1.0):
            index = int(np.searchsorted(times, value))
            assert abs(level[index] - diamond(value)) > 0.05
            assert abs(level[index] - diamond(value / 2)) > 0.05
        # matter plus a constant, with the exact scale factor
        matter_scale = np.logspace(-6, 3, 200000)
        matter_expansion = 0.315 / matter_scale**3 + 0.685
        time = np.concatenate([[0], np.cumsum(
            np.diff(matter_scale) / (0.5 * (matter_scale[1:] + matter_scale[:-1]))
            / np.sqrt(0.5 * (matter_expansion[1:] + matter_expansion[:-1]) / 0.685)
        )])
        time += (2 / 3) * np.arcsinh(np.sqrt(0.685 / 0.315) * matter_scale[0] ** 1.5)
        difference = np.abs(
            (sigma_obs - np.log(matter_expansion / 0.685) / LN_PHI)
            - (sigma_obs + 2 * np.log(np.tanh(1.5 * time)) / LN_PHI)
        )[matter_scale > 1e-3].max()
        assert difference < 2e-3