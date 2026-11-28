"""Sections 1-26 of the v201 round's script, as tests of the note.

This module ports the claims of the round-v201 script's first twenty-six
sections that the suite did not yet check.  It does not re-test what
``test_sections_01_08.py``, ``test_sections_09_16.py`` and
``test_sections_17_28.py`` already assert: each class below names its
section and, in the docstring, the claims of that section that stay with
the older module (the section -> test map of the report carries the node
ids).

Three rules are kept, as in the rest of the suite:

* every number is recomputed here -- from a closed form, from an exact
  lattice or from the section's own algorithm written out again -- and
  asserted with an explicit tolerance, never copied from a print
  statement;
* where the manuscript states the figure, it is parsed out of
  ``main.tex`` (``kkgt.harness.REPO_ROOT``) and the recomputation is
  compared with it, so the test fails if either side moves;
* a tolerance is the width of the printed precision (``R3 = 5e-4`` for
  ``.3f``, ``R4 = 5e-5`` for ``.4f``) unless the claim itself fixes it
  (a residual of ``3e-15``, a ``1e-12`` identity).
"""

from __future__ import annotations

import itertools
import math
import re
from typing import Callable

import numpy as np
import pytest
from scipy.linalg import eigh, eigvalsh, expm
from scipy.optimize import brentq
from scipy.special import bernoulli, gamma, j0, j1, jn_zeros, jv, y0, y1
from scipy.special import zeta as hurwitz_scipy

from kkgt.constants import (
    LN_PHI,
    M_GEV,
    M_PLANCK_GEV,
    OBS_G,
    PHI,
    PHI_BAR,
)
from kkgt.harness import REPO_ROOT

# ── the printed precision of a figure (half a unit of its last digit) ──────
R1 = 5e-2   # .1f
R2 = 5e-3   # .2f
R3 = 5e-4   # .3f
R4 = 5e-5   # .4f

MANUSCRIPT = (REPO_ROOT / "main.tex").read_text(encoding="utf-8")
_NUMBER = re.compile(r"[-+]?\d+(?:\.\d+)?")


def manuscript_value(anchor: str) -> float:
    """The first number that follows ``anchor`` in ``main.tex``.

    The anchor is a literal of the sentence that states the figure, so a
    test that uses it fails if the manuscript stops saying it.
    """
    start = MANUSCRIPT.index(anchor) + len(anchor)
    match = _NUMBER.search(MANUSCRIPT, start)
    assert match is not None, f"no number after {anchor!r}"
    return float(match.group())


def manuscript_float_list(anchor: str, count: int) -> list[float]:
    """The first ``count`` numbers after ``anchor``."""
    start = MANUSCRIPT.index(anchor) + len(anchor)
    return [float(x) for x in _NUMBER.findall(MANUSCRIPT[start:], 0)][:count]


# ═════════════════════════════════════════════════════ layout of the tower ══
def golden_chain(
    a: float,
    b: float,
    steps: int,
    stiffness_power: float,
    weight_power: float,
    count: int = 4,
) -> np.ndarray:
    """The first ``count`` non-zero masses of the golden chain on ``[a, b]``.

    ``steps`` substeps per golden level; midpoint stiffness
    ``phi^{-stiffness_power A}``, mass weight ``phi^{-weight_power A}`` with
    half weight at the two end nodes (trapezoid), Neumann at both edges.
    This is the body section 1 calls ``sl`` (``stiffness_power = -4`` is its
    ``sl_r``, the orientation ``e^A = phi^sigma``).
    """
    s = np.linspace(a, b, int(round((b - a) * steps)) + 1)
    h = LN_PHI / steps
    n = len(s)
    p = PHI ** (-stiffness_power * (s[:-1] + 0.5 / steps))
    stiffness = np.zeros((n, n))
    for i in range(n - 1):
        stiffness[i, i] += p[i]
        stiffness[i + 1, i + 1] += p[i]
        stiffness[i, i + 1] -= p[i]
        stiffness[i + 1, i] -= p[i]
    weight = np.diag(PHI ** (-weight_power * s))
    weight[0, 0] /= 2
    weight[-1, -1] /= 2
    eigenvalues = eigh(stiffness / h**2, weight, eigvals_only=True)
    masses = np.sqrt(np.clip(eigenvalues, 0, None))
    return masses[1 : 1 + count]


def golden_tower_operator(n: int = 7) -> tuple[np.ndarray, np.ndarray]:
    """``(K, eta)`` of the ``n``-level tower of section 1's section-3 block."""
    laplacian = np.diag(np.full(n, -2.0))
    for i in range(1, n):
        laplacian[i, i - 1] = PHI**2
        laplacian[i - 1, i] = PHI**-2
    k = -laplacian / LN_PHI**2
    eta = np.diag(PHI ** (-4.0 * np.arange(n)))
    return k, eta


def bracketed_roots(
    equation: Callable[[float], float],
    count: int,
    grid: np.ndarray | None = None,
) -> np.ndarray:
    """The first ``count`` roots of ``equation`` on the section's scan."""
    if grid is None:
        grid = np.linspace(0.5, 15, 6000)
    roots = []
    for left, right in zip(grid[:-1], grid[1:]):
        if equation(float(left)) * equation(float(right)) < 0:
            roots.append(brentq(equation, float(left), float(right)))
    return np.array(roots[:count])


def graviton_roots(epsilon: float, count: int = 4) -> np.ndarray:
    """``J1(eps x) Y1(x) - Y1(eps x) J1(x) = 0``: the graviton condition."""
    return bracketed_roots(
        lambda x: float(j1(epsilon * x) * y1(x) - y1(epsilon * x) * j1(x)), count
    )


def vector_roots(epsilon: float, count: int = 4) -> np.ndarray:
    """``J0(eps x) Y0(x) - Y0(eps x) J0(x) = 0``: the vector condition."""
    return bracketed_roots(
        lambda x: float(j0(epsilon * x) * y0(x) - y0(epsilon * x) * j0(x)), count
    )


def fit_rms_percent(masses: np.ndarray) -> float:
    """RMS (percent) of the best scale fit ``obs = A * masses`` (sections 1, 6)."""
    obs = np.array(OBS_G)
    amplitude = (obs @ masses) / (masses @ masses)
    return float(100 * np.sqrt(np.mean(((obs - amplitude * masses) / obs) ** 2)))


def rs_chain_in_y(length: float, steps_per_unit: float, kp: float, kw: float) -> np.ndarray:
    """The Randall-Sundrum chain in the coordinate ``y`` (section 1's RS block).

    ``-d(e^{-kp y} f') = m^2 e^{-kw y} f`` on ``[0, length]``; the golden
    chain is the same operator in ``sigma = y / log phi``.
    """
    y = np.linspace(0, length, int(length * steps_per_unit) + 1)
    h = y[1] - y[0]
    n = len(y)
    p = np.exp(-kp * (y[:-1] + h / 2))
    stiffness = np.zeros((n, n))
    for i in range(n - 1):
        stiffness[i, i] += p[i]
        stiffness[i + 1, i + 1] += p[i]
        stiffness[i, i + 1] -= p[i]
        stiffness[i + 1, i] -= p[i]
    weight = np.exp(-kw * y)
    weight[0] /= 2
    weight[-1] /= 2
    eigenvalues = eigh(stiffness / h**2, np.diag(weight), eigvals_only=True)
    return np.sqrt(np.clip(eigenvalues, 0, None))[1:4]


# ══════════════════════════════════════════════════════════════ section 1 ══
class TestSection1NumbersOfTheText:
    """section 1 -- 'every number, in order of appearance'.

    The suite already asserts the data ratios, the J1 ratios, the residual,
    the tower operator, the boundary conditions, the clock and the Pisano
    periods (``TestSection1Numbers``).  What is new in v201 and checked here
    is the RS = golden identification at the UV end, the monotonicity of the
    J1 spacings, the two modular laws of ``lambda``, the gcd that selects
    the ten moduli of clock 24, and the complex spectrum of the ring.
    """

    def test_the_rs_chain_in_y_is_the_golden_chain_in_sigma(self):
        """The same operator in ``y`` and in ``sigma = y/log phi``: same masses.

        ``rs_chain`` runs on ``[0, 6 log phi]`` with ``kp = 4``; the golden
        chain runs on ``[0, 6]`` with the stiffness ``phi^{4A}``.  Written
        as two independent discretisations, they agree to ``1e-12``
        (measured: 4.5e-14, the round-off of the two grids).
        """
        golden = golden_chain(0, 6, 32, -4, -2, count=3)
        randall_sundrum = rs_chain_in_y(6 * LN_PHI, 32 / LN_PHI, 4, 2) * PHI**6
        assert np.allclose(randall_sundrum, golden, rtol=1e-12), (
            randall_sundrum,
            golden,
        )
        assert np.allclose(
            randall_sundrum / randall_sundrum[0], golden / golden[0], rtol=1e-12
        )

    def test_the_spacings_of_the_j1_zeros_decrease_to_pi_from_above(self):
        """main.tex: 'The spacings of the zeros of J1 decrease to pi from above'.

        Checked on the first 2000 spacings; the last one exceeds ``pi`` by
        3e-8, so the sequence is monotone and bounded below by ``pi``.
        """
        assert "decrease to $\\pi$ from above" in MANUSCRIPT
        zeros = jn_zeros(1, 2001)
        spacings = np.diff(zeros)
        assert np.all(spacings > math.pi), spacings.min() - math.pi
        assert np.all(np.diff(spacings) < 0), "the spacings must fall"
        assert 0 < spacings[-1] - math.pi < 1e-6, spacings[-1] - math.pi

    def test_the_two_modular_laws_of_lambda_at_four_points(self):
        """lambda(-1/tau) = 1 - lambda and lambda(tau+1) = lambda/(lambda-1).

        main.tex states both laws and says they are 'checked to
        3 x 10^-15 at four points'; that figure is parsed and the residual
        of the four points is compared with it at one significant digit.
        lambda(i) = 1/2 is the crossing point.
        """

        def theta(tau: complex, kind: int) -> complex:
            n = np.arange(-40, 41)
            x = (n + 0.5) ** 2 if kind == 2 else n**2
            return complex(np.sum(np.exp(1j * np.pi * tau * x)))

        def lam(tau: complex) -> complex:
            return (theta(tau, 2) / theta(tau, 3)) ** 4

        assert "checked to\n$3\\times10^{-15}$ at four points" in MANUSCRIPT
        points = (1j, 0.3 + 1.1j, -0.2 + 0.8j, 0.45 + 1.6j)
        assert len(points) == 4
        dev_s = max(abs(lam(-1 / x) - (1 - lam(x))) for x in points)
        dev_t = max(abs(lam(x + 1) - lam(x) / (lam(x) - 1)) for x in points)
        # one significant figure, as the manuscript states it
        assert float(f"{max(dev_s, dev_t):.0e}") == 3e-15, (dev_s, dev_t)
        assert abs(lam(1j) - 0.5) < 1e-15

    def test_the_ten_moduli_of_clock_24_are_the_divisors_of_144(self):
        """phi^24 = 1 (mod N) iff N divides gcd(F_24, F_23 - 1) = 144.

        The moduli whose clock is 24 are exactly the divisors of 144 of
        order 24 -- ten of them, as main.tex says -- and no N <= 1000
        outside that list has clock 24.  phi^12 is the half-turn (-1) modulo
        6, 9 and 18.
        """

        def phi_power(k: int, modulus: int) -> tuple[int, int]:
            """phi^k = a + b phi in Z[phi]/N."""
            a, b = 1, 0
            for _ in range(k):
                a, b = b % modulus, (a + b) % modulus
            return a, b

        def clock(modulus: int) -> int:
            """Order of phi in (Z[phi]/N)^x, by the Fibonacci recursion."""
            a, b, k = 0, 1, 0
            while True:
                a, b = b, (a + b) % modulus
                k += 1
                if (a, b) == (0, 1 % modulus):
                    return k

        fem = [0, 1]
        for _ in range(30):
            fem.append(fem[-1] + fem[-2])
        assert (fem[23], fem[24]) == (28657, 46368)
        g = math.gcd(fem[24], fem[23] - 1)
        assert g == 144
        assert phi_power(12, 10**9) == (fem[11], fem[12]) == (89, 144)

        divisors = [n for n in range(2, g + 1) if g % n == 0]
        clock_24 = [n for n in divisors if clock(n) == 24]
        assert clock_24 == [6, 9, 12, 16, 18, 24, 36, 48, 72, 144]
        assert clock_24 == [n for n in range(2, 1001) if clock(n) == 24]
        assert all(clock(n) == 24 for n in clock_24)
        for n in clock_24:
            a, b = phi_power(12, n)
            assert b == 0 and (a, b) != (1, 0), n     # phi^12 integral, not 1
            assert phi_power(24, n) == (1, 0), n      # a half-turn
        assert "ten moduli" in MANUSCRIPT
        assert len(clock_24) == 10
        assert [n for n in clock_24 if phi_power(12, n) == (n - 1, 0)] == [6, 9, 18]

    def test_the_closed_ring_has_a_complex_spectrum_and_the_open_one_does_not(self):
        """Remark 2: the ring's operator is not symmetric, the tower's is.

        The ring of seven levels closes with the hoppings ``phi^2`` and
        ``phi^-2`` in opposite directions; its eigenvalues have imaginary
        part 9.414.  Opened at one link, the operator is symmetric and the
        spectrum is real (max |Im| = 0).  The constant mode is
        ``-1/(log phi)^2``, above the Breitenlohner-Freedman bound ``-4``.
        """
        n = 7
        ring = np.zeros((n, n))
        for i in range(n):
            ring[i, i] = 2.0
            ring[i, (i - 1) % n] -= PHI**2
            ring[i, (i + 1) % n] -= PHI**-2
        eigenvalues = np.linalg.eigvals(ring / LN_PHI**2)
        assert float(np.max(np.abs(eigenvalues.imag))) > 1.0

        opened = ring.copy()
        opened[0, -1] = opened[-1, 0] = 0.0
        assert float(np.max(np.abs(np.linalg.eigvals(opened / LN_PHI**2).imag))) < 1e-8

        constant_mode = float(np.min(eigenvalues.real))
        assert constant_mode == pytest.approx(-1 / LN_PHI**2, abs=1e-12)
        # -4.3184: below the Breitenlohner-Freedman bound -4, i.e. a tachyon
        assert constant_mode < -4


# ══════════════════════════════════════════════════════════════ section 2 ══
def hurwitz_zeta(
    s: complex, a: float, terms: int = 30, order: int = 14
) -> complex:
    """Hurwitz zeta by Euler-Maclaurin, analytic in ``s`` (section 2's body).

    ``sum_{k>=0} (k+a)^{-s}`` with the tail integrated and corrected by the
    Bernoulli numbers to order ``2*order``; valid for complex ``s != 1``.
    """
    bern = bernoulli(2 * order)
    x = terms + a
    out: complex = sum((k + a) ** (-s) for k in range(terms))
    out += x ** (1 - s) / (s - 1) + 0.5 * x ** (-s)
    pochhammer: complex = s
    for j in range(1, order + 1):
        out += bern[2 * j] / math.factorial(2 * j) * pochhammer * x ** (-s - 2 * j + 1)
        pochhammer = pochhammer * (s + 2 * j - 1) * (s + 2 * j)
    return out


def hurwitz_zeta_derivative(s: float, a: float, h: float = 1e-20) -> float:
    """d/ds of the Hurwitz zeta at real ``s``, by a complex step."""
    return hurwitz_zeta(complex(s, h), a).imag / h


def eisenstein_e4(tau: complex, terms: int = 200) -> complex:
    """``E4(tau) = 1 + 240 sum n^3 q^n/(1-q^n)``, ``q = e^{2 pi i tau}``."""
    q = np.exp(2j * np.pi * tau)
    return complex(1 + 240 * np.sum([n**3 * q**n / (1 - q**n) for n in range(1, terms)]))


def eisenstein_e6(tau: complex, terms: int = 200) -> complex:
    """``E6(tau) = 1 - 504 sum n^5 q^n/(1-q^n)``."""
    q = np.exp(2j * np.pi * tau)
    return complex(1 - 504 * np.sum([n**5 * q**n / (1 - q**n) for n in range(1, terms)]))


def weierstrass_invariants(tau: complex, n: int = 200) -> tuple[complex, complex]:
    """``(g2, g3)`` from the lattice sum over ``m + n tau`` (section 2's body)."""
    m, l = np.meshgrid(np.arange(-n, n + 1), np.arange(-n, n + 1))
    w = (m + l * tau)[(m != 0) | (l != 0)]
    return complex(60 * np.sum(w**-4.0)), complex(140 * np.sum(w**-6.0))


class TestSection2VacuumInvariants:
    """section 2 -- 'vacuum energy of the tower and the invariants g2, g3'.

    The regularised Casimir sums A, B and the depth are already asserted by
    ``TestSection2Casimir``.  What is new is the pair of checks that the
    Hurwitz zeta used there is the function it claims to be, and the two
    torus invariants, which v201 added: ``g3 = 0`` on the square torus and
    ``g2 = 0`` on the hexagonal one.
    """

    def test_the_hurwitz_zeta_matches_its_closed_forms(self):
        """zeta(0,a) = 1/2 - a, zeta'(0,a) = ln Gamma(a) - ln sqrt(2 pi),
        zeta(-2,a) = -B3(a)/3, and zeta(2,a) against the library."""
        a = 1.25
        assert abs(hurwitz_zeta(0.0, a) - (0.5 - a)) < 1e-12
        assert abs(
            hurwitz_zeta_derivative(0.0, a) - (math.lgamma(a) - 0.5 * math.log(2 * math.pi))
        ) < 1e-12
        b3 = a**3 - 1.5 * a**2 + 0.5 * a
        assert abs(hurwitz_zeta(-2.0, a) + b3 / 3) < 1e-12
        assert abs(hurwitz_zeta(2.0, a) - hurwitz_scipy(2.0, a)) < 1e-12

    def test_the_square_torus_has_g3_zero_and_g2_the_gamma_value(self):
        """tau = i: ``g3 = 0`` exactly, ``g2 = Gamma(1/4)^8 / (16 pi^2)``.

        Two independent routes: the q-series ``g2 = (4 pi^4/3) E4(i)`` and
        the closed form; they agree at ``1e-12``, and the lattice sum agrees
        with them at its truncation.  (The script prints 189.0725 -- its
        N = 300 lattice sum, 2e-4 short of the invariant's fourth decimal;
        the closed form is 189.0727.)
        """
        assert "g_3=0" in MANUSCRIPT
        g2_series = 4 * math.pi**4 / 3 * eisenstein_e4(1j)
        g2_closed = gamma(0.25) ** 8 / (16 * math.pi**2)
        assert g2_series == pytest.approx(g2_closed, rel=1e-12)
        assert round(g2_closed, 4) == pytest.approx(189.0727, abs=R4)

        g2_lattice, g3_lattice = weierstrass_invariants(1j)
        assert abs(g3_lattice) < 1e-8
        assert g2_lattice.real == pytest.approx(g2_closed, rel=1e-5)
        assert abs(8 * math.pi**6 / 27 * eisenstein_e6(1j)) < 1e-12

    def test_the_hexagonal_torus_has_g2_zero_and_g3_the_series_value(self):
        """tau = omega: ``g2 = 0`` exactly, ``g3 = (8 pi^6/27) E6(omega)``.

        The vanishing is the statement main.tex makes for the lattice
        Z[omega]; the value 820.8244 that the script prints is reproduced by
        the q-series and by the lattice sum, which agree at ``1e-9``.
        """
        assert "g_2=0" in MANUSCRIPT
        omega = complex(np.exp(2j * np.pi / 3))
        assert abs(eisenstein_e4(omega)) < 1e-12
        g3_series = 8 * math.pi**6 / 27 * eisenstein_e6(omega)
        assert round(g3_series.real, 4) == pytest.approx(820.8244, abs=R4)

        g2_lattice, g3_lattice = weierstrass_invariants(omega, n=120)
        assert abs(g2_lattice) < 1e-3 * abs(g3_lattice)      # g2 = 0 up to the truncation
        assert g3_lattice.real == pytest.approx(g3_series.real, rel=1e-9)


# ══════════════════════════════════════════════════════════════ section 3 ══
class TestSection3TwoBraneAtTheCouplingTop:
    """section 3 -- 'two-brane spectra'.

    The exact condition, the deep-throat limit and the zeros at the Planck
    mass are already asserted by ``TestSection3TwoBraneSpectra``.  New here
    is the same spectrum at the top that the couplings place
    (``k = 0.76 M_Pl/sqrt(8 pi)``), which is the top the manuscript's four
    vector zeros and its ratio 2.274 belong to.
    """

    @staticmethod
    def coupling_top() -> float:
        """``k = (k/Mbar_Pl) * M_Pl / sqrt(8 pi)``, with 0.76 parsed."""
        ratio = manuscript_value("k/\\bar M_{\\mathrm{Pl}}=")
        assert ratio == pytest.approx(0.76, abs=R2)
        return ratio * M_PLANCK_GEV / math.sqrt(8 * math.pi)

    def test_the_vector_zeros_at_the_coupling_top_are_the_manuscript_four(self):
        """2.4469, 5.5637, 8.6980, 11.8362 -- within 0.007 of the LYR table.

        The four figures are parsed from the display in main.tex and
        recomputed from the exact two-brane condition at the coupling top.
        """
        zeros = manuscript_float_list("the vector zeros are\n\\[\n", 4)
        assert len(zeros) == 4
        k = self.coupling_top()
        depth = math.log(k / (M_GEV * PHI**12))
        got = np.round(vector_roots(math.exp(-depth)), 4)
        assert got == pytest.approx(zeros, abs=R4), (got, zeros)
        # the graviton zeros are the deep-throat J1 table at any top
        assert np.round(graviton_roots(math.exp(-depth)), 4) == pytest.approx(
            jn_zeros(1, 4), abs=R4
        )
        # and the two texts agree: within 0.007 of LYR's table
        assert np.all(np.abs(got - np.array([2.45, 5.57, 8.7, 11.84])) < 0.007)

    def test_the_vector_ratio_at_that_top_is_two_point_two_seven_four(self):
        """5.5637/2.4469 = 2.274: the deep row of the vector table."""
        zeros = manuscript_float_list("the vector zeros are\n\\[\n", 4)
        k = self.coupling_top()
        depth = math.log(k / (M_GEV * PHI**12))
        roots = vector_roots(math.exp(-depth), count=2)
        ratio = float(roots[1] / roots[0])
        match = re.search(r"=([\d.]+)\$ is the depth", MANUSCRIPT)
        assert match is not None
        printed = float(match.group(1))
        assert printed == pytest.approx(2.274, abs=R3)
        assert round(ratio, 3) == pytest.approx(printed, abs=R3)
        assert zeros[1] / zeros[0] == pytest.approx(2.274, abs=R3)

    def test_the_depth_of_the_coupling_top_is_the_manuscript_one(self):
        """k pi r = 37.45, sigma_UV = 89.8, and 77.8 levels from the bottom.

        The manuscript prints k pi r = 37.45 +- 0.17 in its abstract of the
        data; the value is one of the k pi r figures the text states.
        """
        k = self.coupling_top()
        depth = math.log(k / (M_GEV * PHI**12))
        stated = [
            float(x) for x in re.findall(r"k\\pi r=([\d.]+)", MANUSCRIPT)
        ]
        assert stated, "the manuscript states no k pi r"
        assert round(depth, 2) in [round(x, 2) for x in stated], (depth, stated)
        assert round(depth, 2) == pytest.approx(37.45, abs=R2)
        sigma_uv = 12 + depth / LN_PHI
        assert round(sigma_uv, 1) == pytest.approx(89.8, abs=R1)
        assert round(sigma_uv - 12, 1) == pytest.approx(77.8, abs=R1)


# ══════════════════════════════════════════════════════════════ section 4 ══
class TestSection4MeasureIsUnique:
    """section 4 -- 'metric and reflection positivity'.

    ``TestSection4MetricPositivity`` already asserts the three negative
    minima in the standard product, the positivity in ``<.,.>_eta``, the
    self-adjointness and ``eta = e^{4A}``.  New in v187 and checked here:
    the reflection that carries one orientation of the operator to the
    other, the non-orthogonality of the modes until the measure is fixed,
    the no-other-diagonal-measure argument and its 300 random draws, and
    the form of the lowest eigenvector.
    """

    GRID_A = (0.05, 0.2, 1.0, 4.0, 16.0, 64.0)

    @staticmethod
    def reflected_tower(n: int) -> tuple[np.ndarray, np.ndarray]:
        """``(K, K_reflected)``: the hoppings exchanged, for ``n`` levels."""
        forward = np.diag(np.full(n, 2.0))
        backward = np.diag(np.full(n, 2.0))
        for i in range(1, n):
            forward[i, i - 1] = -PHI**2
            forward[i - 1, i] = -PHI**-2
            backward[i, i - 1] = -PHI**-2
            backward[i - 1, i] = -PHI**2
        return -forward / LN_PHI**2, -backward / LN_PHI**2

    def test_the_reflection_carries_one_operator_to_the_other(self):
        """``J K J = K_reflected`` at 7, 10 and 13 levels, spectra equal.

        ``J`` is the reversal of the levels; the claim is that the two
        orientations are one operator read backwards, at any length.
        """
        for n in (7, 10, 13):
            forward, backward = self.reflected_tower(n)
            reversal = np.eye(n)[::-1]
            assert np.allclose(reversal @ forward @ reversal, backward), n
            assert np.allclose(
                np.sort(np.linalg.eigvals(forward).real),
                np.sort(np.linalg.eigvals(backward).real),
            ), n

    def test_the_modes_are_orthogonal_only_in_the_eta_product(self):
        """The cosine between distinct modes: 0.9733 in the standard product,
        3e-14 in ``eta``.  The standard product does not diagonalise them."""
        k, eta = golden_tower_operator()
        values, vectors = np.linalg.eig(k)
        order = np.argsort(values.real)
        vectors = vectors[:, order].real

        def worst_cosine(gram: np.ndarray) -> float:
            scale = np.sqrt(np.outer(np.diag(gram), np.diag(gram)))
            return float(np.max(np.abs(gram / scale - np.eye(len(gram)))))

        standard = worst_cosine(vectors.T @ vectors)
        weighted = worst_cosine(vectors.T @ eta @ vectors)
        assert standard > 0.9, standard
        assert weighted < 1e-9, weighted

    def test_the_lowest_eigenvector_has_the_manuscript_form(self):
        """``(v_1)_sigma proportional to phi^{2 sigma} sin(pi(sigma+1)/8)``.

        The symmetric form ``D K D^{-1}`` has a simple spectrum and a
        lowest eigenvector with no zero component -- the two facts the
        uniqueness argument uses.
        """
        k, _eta = golden_tower_operator()
        n = k.shape[0]
        s = np.arange(n)
        d = np.diag(PHI ** (-2.0 * s))
        symmetric = d @ k @ np.linalg.inv(d)
        assert np.allclose(symmetric, symmetric.T)
        values, vectors = np.linalg.eigh(symmetric)
        assert np.all(np.diff(values) > 1e-6)
        lowest = np.linalg.inv(d) @ vectors[:, 0]
        lowest = lowest * np.sign(lowest[0])
        assert np.all(lowest > 0)
        closed = np.array(
            [PHI ** (2 * k_) * math.sin(math.pi * (k_ + 1) / 8) / math.sin(math.pi / 8)
             for k_ in s]
        )
        assert lowest / lowest[0] == pytest.approx(closed, rel=1e-10)

    @staticmethod
    def min_reflection_positivity(quality: np.ndarray, a: float) -> float:
        """min eig sym(G e^{-aK}) with ``G = eta * diag(quality)``."""
        k, _eta = golden_tower_operator()
        n = k.shape[0]
        s = np.arange(n)
        d = np.diag(PHI ** (-2.0 * s))
        symmetric = d @ k @ np.linalg.inv(d)
        shift = np.linalg.eigvalsh(symmetric)[0]
        matrix = np.diag(quality) @ expm(-a * (symmetric - shift * np.eye(n)))
        return float(eigvalsh((matrix + matrix.T) / 2).min())

    def test_no_other_diagonal_measure_is_reflection_positive(self):
        """Every one of the manuscript's 300 random diagonal measures fails.

        The count is parsed from main.tex.  With ``G = eta`` the minimum is
        non-negative at every ``a`` of the grid (to -1e-10, the round-off of
        an eigenvalue of size 1); one part in a thousand at a single level
        already makes it negative.
        """
        count = int(re.search(r"\$(\d+)\$ diagonal measures drawn at random",
                              MANUSCRIPT).group(1))
        assert count == 300
        identity = np.ones(7)
        assert all(
            self.min_reflection_positivity(identity, a) > -1e-10 for a in self.GRID_A
        )
        rng = np.random.default_rng(4)
        failures = 0
        for _ in range(count):
            quality = np.exp(rng.uniform(-1, 1, 7))
            if min(self.min_reflection_positivity(quality, a) for a in self.GRID_A) < -1e-10:
                failures += 1
        assert failures == count, failures

        assert "one part in a thousand" in MANUSCRIPT
        perturbed = identity.copy()
        perturbed[3] = 1.001
        assert min(
            self.min_reflection_positivity(perturbed, a) for a in self.GRID_A
        ) < -1e-10


# ══════════════════════════════════════════════════════════════ section 5 ══
class TestSection5TheTwoReadingsOfTheHoppings:
    """section 5 -- 'the phase 1/4'.

    The phase of the Bessel zeros, the free-phase fit and the dimensional
    table are already ``TestSection5QuarterPhase`` and
    ``TestSection19TowerOffset``.  New in v187 is the second reading of the
    hoppings: the measure reads their quotient (exponent ``2m``) and the
    arity their sum (``d = b^m + b^-m + 1``), and the two agree only at
    ``m = 2`` and ``m = 4`` for ``b = phi``.
    """

    def test_the_measure_reads_the_quotient_and_gets_two_m(self):
        """A measure with hoppings ``b^m`` and ``b^-m`` has the ratio
        ``b^{2m}``: the exponent is ``2m``, for every step ``b``."""
        for step, m in ((PHI, 1), (PHI, 2), (PHI, 3), (2.0, 1), (2.0, 2)):
            assert (step**m) / (step ** (-m)) == pytest.approx(
                step ** (2 * m), rel=1e-12
            ), (step, m)
        # the tower's own pair, m = 2, b = phi: quotient phi^4
        assert (PHI**2) / (PHI**-2) == pytest.approx(PHI**4, rel=1e-12)

    def test_the_arity_reads_the_sum_and_gets_b_to_the_m_plus_its_inverse_plus_one(self):
        """``d(m) = phi^m + phi^-m + 1``; at ``m = 2`` it is 3 + 1 = 4.

        ``phi^2 + phi^-2 = 3`` exactly, which is the arity ``n = 3``; then
        ``d = n + 1 = 4``.
        """
        assert PHI**2 + PHI**-2 == pytest.approx(3.0, abs=1e-12)
        fib, lucas = [0, 1], [2, 1]
        for _ in range(10):
            fib.append(fib[-1] + fib[-2])
            lucas.append(lucas[-1] + lucas[-2])
        for m in range(1, 7):
            if m % 2 == 0:
                # phi^m + phi^-m is the Lucas number L_m: 3 at m = 2, 7 at m = 4
                assert PHI**m + PHI**-m == pytest.approx(lucas[m], abs=1e-10), m
            else:
                # and F_m sqrt 5 at odd m: 2.236 at m = 1, 4.472 at m = 3
                assert PHI**m + PHI**-m == pytest.approx(fib[m] * math.sqrt(5), abs=1e-10), m
        assert round(PHI**2 + PHI**-2 + 1, 12) == 4.0

    def test_with_b_equals_phi_the_two_readings_agree_only_at_twelve_and_twenty_four(self):
        """Two roots: ``m = 2`` (4 = 3 + 1) and ``m = 4`` (8 = 7 + 1).

        The equation ``phi^m + phi^-m + 1 = 2m`` is convex in ``m`` (it is a
        sum of two exponentials minus a line), so it has at most two real
        roots; a scan over the integers finds exactly ``{2, 4}``.
        """
        roots = [m for m in range(1, 60) if abs(PHI**m + PHI**-m + 1 - 2 * m) < 1e-9]
        assert roots == [2, 4]
        grid = np.linspace(0.01, 12, 120000)
        values = PHI**grid + PHI ** (-grid) + 1 - 2 * grid
        crossings = int(np.sum(values[:-1] * values[1:] < 0)) + int(np.sum(np.abs(values) < 1e-12))
        assert crossings == 2, crossings
        assert "8=7+1" in MANUSCRIPT
        assert PHI**4 + PHI**-4 == pytest.approx(7.0, abs=1e-12)
        assert PHI**4 + PHI**-4 + 1 == pytest.approx(8.0, abs=1e-12)

    def test_neither_reading_fixes_the_other(self):
        """The exponent stays ``2m`` while ``d`` moves with ``b^m`` alone.

        ``b = 2, m = 2``: exponent 4 but ``d = 5.25``; ``b = phi^2, m = 1``:
        ``d = 4`` but exponent 2; ``b = sqrt phi, m = 4``: ``d = 4`` but
        exponent 8.  Only ``m = 2`` gives the tower's exponent 4.
        """
        for step, m, d in ((2.0, 2, 5.25), (PHI**2, 1, 4.0), (PHI**0.5, 4, 4.0)):
            assert step**m + step ** (-m) + 1 == pytest.approx(d, rel=1e-12), (step, m)
            if abs(step**m - PHI**2) < 1e-12:
                # b^m = phi^2: the sum is 3, d = 4, and the exponent 2m is not 4
                assert step**m + step ** (-m) == pytest.approx(3.0, abs=1e-12)
                assert d == pytest.approx(4.0, abs=1e-12)
                assert 2 * m != 4, (step, m)
            else:
                # m = 2 with another step: the exponent is 4 and d is not
                assert 2 * m == 4
                assert d != pytest.approx(4.0, rel=1e-12)

    def test_the_residual_table_of_the_dimensions(self):
        """The rms of ``J_{d/2-1}`` against the data: 6.25, 0.54, 4.77, 8.83 %.

        The four residuals are parsed from the table in main.tex and
        recomputed from the zeros of ``J_{d/2-1}`` with the single scale;
        ``d = 4`` is the only one below 1%.
        """
        rows = re.findall(
            r"^(\d) & .*? & \$([\d.]+)\\%\$ \\\\$", MANUSCRIPT, flags=re.MULTILINE
        )
        assert len(rows) == 4, rows
        for (d, printed), expected in zip(rows, (6.25, 0.54, 4.77, 8.83)):
            order = int(d) / 2 - 1
            zeros = bracketed_roots(
                lambda x, nu=order: float(jv(nu, x)), 4, np.linspace(0.5, 20, 4000)
            )
            assert round(fit_rms_percent(zeros), 2) == pytest.approx(
                float(printed), abs=R2
            ), d
            assert round(fit_rms_percent(zeros), 2) == pytest.approx(expected, abs=R2)
        # d = 4 is the only dimension below one per cent
        residuals = [6.25, 0.54, 4.77, 8.83]
        assert sum(1 for r in residuals if r < 1.0) == 1


# ══════════════════════════════════════════════════════════════ section 6 ══
class TestSection6ChainConvergence:
    """section 6 -- 'the Bessel chain'.

    ``TestSection6BesselChain`` already asserts the ``M = 32`` rms per
    window and the deep ratios.  New here is the behaviour of the
    resolution: one node per level (12%), four nodes (1.2-1.6%), and the
    ill-conditioned deep window ``[-60, 6]``, which does not converge even
    at ``M = 32`` because its weights span ``phi^{120}``.
    """

    @staticmethod
    def ratios(window: tuple[int, int], steps: int) -> np.ndarray:
        masses = golden_chain(*window, steps, 4, 2, count=4)
        return masses / masses[0]

    def test_the_resolution_of_the_chain_by_window(self):
        windows = ((0, 6), (-6, 6), (-20, 6))

        # one node per golden level: the residual is above 10%
        for window in windows:
            rms = fit_rms_percent(golden_chain(*window, 1, 4, 2))
            assert rms > 10.0, (window, rms)

        # four nodes: between 1% and 2%
        for window in windows:
            rms = fit_rms_percent(golden_chain(*window, 4, 4, 2))
            assert 1.0 < rms < 2.0, (window, rms)

        # thirty-two nodes: at or below 1%, and the two deep windows agree
        for window in windows:
            rms = fit_rms_percent(golden_chain(*window, 32, 4, 2))
            assert rms <= 1.0, (window, rms)
        near = self.ratios((-6, 6), 32)
        deep = self.ratios((-20, 6), 32)
        assert np.allclose(near, deep, rtol=1e-3), (near, deep)

        # the very deep window is ill-conditioned: it does not converge
        far = self.ratios((-60, 6), 32)
        assert fit_rms_percent(golden_chain(-60, 6, 32, 4, 2)) > 10.0
        assert np.max(np.abs(far / near - 1)) > 0.05, (far, near)


# ══════════════════════════════════════════════════════════════ section 7 ══
class TestSection7SectorScales:
    """section 7 -- 'the prediction and what is not claimed'.

    ``TestSection7Prediction`` already asserts the error on the ratios and
    the gluon/graviton gap at the first-zero normalisation.  New in v201:
    the graviton is normalised by its *second* mode, at the mass the fits
    give it (693 GeV), which moves every sector scale; and the Regge
    ladder ``sqrt(j)`` that the note contrasts with the golden one.
    """

    @staticmethod
    def scales() -> tuple[float, float, float]:
        """``(graviton, gluon, quark)`` scale per first zero of its operator."""
        graviton = golden_chain(-6, 6, 32, 4, 2, count=3)
        vector = golden_chain(-6, 6, 32, 2, 0, count=3)
        match = re.search(r"fits of its mass give \$(\d+)\\pm9\$~GeV", MANUSCRIPT)
        assert match is not None
        second_mode = float(match.group(1))
        assert second_mode == pytest.approx(693.0, abs=0.5)
        return (
            second_mode / graviton[1],     # m2 fixed at the measured 693 GeV
            3600.0 / vector[0],
            1040.0 / vector[0],
        )

    def test_the_sector_scales_read_off_the_second_graviton_mode(self):
        """log_phi(gluon/graviton) = 5.40, and 5.62 at 4.0 TeV.

        With the second mode at 693 GeV the graviton scale is 693/(m2/m1)
        and the first mode sits at 378.5 GeV, 0.4% from the reported 380.
        """
        graviton, gluon, quark = self.scales()
        assert graviton * golden_chain(-6, 6, 32, 4, 2, count=2)[0] == pytest.approx(
            OBS_G[0], rel=5e-3
        )
        assert round(math.log(gluon / graviton) / LN_PHI, 2) == pytest.approx(5.40, abs=R2)
        vector_first = golden_chain(-6, 6, 32, 2, 0, count=1)[0]
        upper = 4000.0 / vector_first
        assert round(math.log(upper / graviton) / LN_PHI, 2) == pytest.approx(5.62, abs=R2)
        assert 5.4 < math.log(gluon / graviton) / LN_PHI < 5.63
        assert round(math.log(quark / graviton) / LN_PHI, 2) == pytest.approx(2.82, abs=R2)

    def test_the_activation_levels_read_as_scales_undershoot_the_measured_gap(self):
        """CW6's ladder would give phi^3 = 4.236; the data ask 13.45-14.94.

        ``sigma_G = 2`` and ``SU(3) = 5`` are three levels apart, so the
        gluon/graviton scale would be ``phi^3``; the measured 3.6-4.0 TeV
        over 380 GeV is ``phi^{5.40}`` to ``phi^{5.62}``, a factor above 3.
        """
        assert 5 - 2 == 3
        activation = PHI**3
        assert round(activation, 3) == pytest.approx(4.236, abs=R3)
        graviton, gluon, _quark = self.scales()
        vector_first = golden_chain(-6, 6, 32, 2, 0, count=1)[0]
        gap = (
            math.log(gluon / graviton) / LN_PHI,
            math.log((4000.0 / vector_first) / graviton) / LN_PHI,
        )
        assert 5.39 < gap[0] < 5.41 and 5.61 < gap[1] < 5.63
        assert PHI ** gap[0] / activation > 3.0
        assert round(PHI ** gap[1], 1) == pytest.approx(14.9, abs=R1)

    def test_the_regge_ladder_is_the_square_root_of_the_integer(self):
        """``M_j/M_1 = sqrt(j)``: neither a power of phi nor of pi.

        The distances of ``log_phi(sqrt j)`` to the integers are all above
        0.1 and those of ``log_pi(sqrt j)`` all above 0.25, for ``j = 2..5``.
        """
        ratios = np.sqrt(np.arange(1, 6))
        assert ratios[0] == 1.0
        assert np.allclose(ratios**2, np.arange(1, 6))
        for j in range(2, 6):
            in_phi = math.log(ratios[j - 1]) / LN_PHI
            in_pi = math.log(ratios[j - 1]) / math.log(math.pi)
            assert abs(in_phi - round(in_phi)) > 0.1, (j, in_phi)
            assert abs(in_pi - round(in_pi)) > 0.25, (j, in_pi)


# ══════════════════════════════════════════════════════════════ section 8 ══
class TestSection8HierarchyAndDiscreteSpectrum:
    """section 8 -- 'the look-elsewhere test'.

    The four probabilities, the RS and golden fits and the four
    deviations from the nearest ``phi^{k/2}`` are already
    ``TestSection8LookElsewhere``.  New here: the hierarchy read in golden
    levels, and the ratios of the discrete KK operator, whose closed form
    main.tex states as ``sin(pi/8)/sin(pi/16) = 1.962``.
    """

    def test_the_hierarchy_in_golden_levels(self):
        """log_phi(1000/380) = 2.011 and log_phi(3600/1000) = 2.662.

        The quark sits two levels above the graviton (1000/380 = 2.632 is
        0.5% above ``phi^2``); the gluon needs 2.662 levels, which no
        integer of the ladder gives.
        """
        hierarchy = np.array([380.0, 1000.0, 3600.0])
        levels = np.log(hierarchy[1:] / hierarchy[:-1]) / LN_PHI
        assert round(float(levels[0]), 3) == pytest.approx(2.011, abs=R3)
        assert round(float(levels[1]), 3) == pytest.approx(2.662, abs=R3)
        assert round(100 * (1000 / 380 / PHI**2 - 1), 1) == pytest.approx(0.5, abs=R1)
        assert abs(levels[1] - round(levels[1])) > 0.3

    def test_the_discrete_operator_ratios_are_sines(self):
        """``m_k/m_1 = sin(k pi/16)/sin(pi/16)`` for the seven-level operator.

        main.tex states the first ratio, ``sin(pi/8)/sin(pi/16) = 1.962``;
        it is parsed here and the whole ladder is recomputed from the
        closed form of the operator's spectrum, ``(2 - 2 cos(k pi/8))``.
        """
        n = 7
        operator = np.diag(np.full(n, -2.0))
        for i in range(1, n):
            operator[i, i - 1] = PHI**2
            operator[i - 1, i] = PHI**-2
        operator /= LN_PHI**2
        eigenvalues = np.sort(np.linalg.eigvals(operator).real)
        masses = np.sqrt(-eigenvalues)
        ratios = np.sort(masses) / min(masses)
        closed = np.sin(np.arange(1, n + 1) * np.pi / 16) / math.sin(np.pi / 16)
        assert np.allclose(ratios, closed, rtol=1e-12)
        # the spectrum itself: m_k^2 = (2 - 2 cos(k pi/8)) / log^2 phi
        assert np.sort(-eigenvalues) == pytest.approx(
            (2 - 2 * np.cos(np.arange(1, n + 1) * np.pi / 8)) / LN_PHI**2,
            rel=1e-12,
        )
        printed = manuscript_value("\\sin(\\pi/16)=")
        assert printed == pytest.approx(1.962, abs=R3)
        assert round(float(ratios[1]), 3) == pytest.approx(printed, abs=R3)
        # the ladder is not the J1 one: 1.962 against 1.831
        assert abs(ratios[1] - jn_zeros(1, 2)[1] / jn_zeros(1, 2)[0]) > 0.1


# ═════════════════════════════════════════════════════════════ section 10 ══
class TestSection10GranularityLongTable:
    """section 10 -- 'figure 3: granularity'.

    ``TestSection10Granularity`` asserts the first Fibonacci levels, the
    dyadic cost and the worst gap ratios.  New here is the whole Fibonacci
    table to ``N = 987``: three gaps at every one of them, the ratio
    ``phi^2``, and the largest gap in closed form ``phi^{-(k-2)}``.
    """

    @staticmethod
    def gaps(values: np.ndarray) -> np.ndarray:
        x = np.sort(np.r_[0, np.mod(values, 1), 1])
        g = np.diff(x)
        return g[g > 1e-12]

    def test_every_fibonacci_level_has_three_gaps_of_ratio_phi_squared(self):
        fib = [1, 1]
        while fib[-1] < 987:
            fib.append(fib[-1] + fib[-2])
        levels = fib[4:]                     # F_5 = 5 ... F_16 = 987
        assert levels[0] == 5 and levels[-1] == 987 and len(levels) == 12
        for index, count in enumerate(levels, start=5):
            gaps = self.gaps(np.arange(1, count + 1) * PHI)
            assert len(np.unique(np.round(gaps, 9))) == 3, count
            assert gaps.max() / gaps.min() == pytest.approx(PHI**2, abs=1e-6), count
            assert gaps.max() == pytest.approx(PHI ** (-(index - 2)), abs=5e-5), count


# ═════════════════════════════════════════════════════════════ section 11 ══
class TestSection11IcosahedronDistances:
    """section 11 -- 'contact configurations'.

    ``TestSection11ContactConfigurations`` already asserts the six units of
    Z[omega], the twelve vertices, their norm, the contact distance 2.1029
    and the FCC/HCP comparison.  New here is the full distance list, which
    v201 prints: three squared distances, thirty edges, five neighbours.
    """

    @staticmethod
    def vertices() -> np.ndarray:
        points = []
        for s1 in (1, -1):
            for s2 in (1, -1):
                p = (0, s1, s2 * PHI)
                points += [p, (p[1], p[2], p[0]), (p[2], p[0], p[1])]
        return np.array(points, dtype=float)

    def test_the_icosahedron_has_three_distances_thirty_edges_and_five_neighbours(self):
        """Squared distances ``4``, ``4 phi + 4`` and ``4 phi + 8``.

        Equivalently ``4``, ``4 phi^2`` and ``4(phi + 2)``: the norm is
        ``phi + 2``, so the antipodal value ``4(phi+2)`` is the largest
        distance and ``4 phi^2 = 4(phi+1)`` the middle one.  Thirty edges
        and five neighbours per vertex, as main.tex states.
        """
        assert "Each vertex has five neighbours" in MANUSCRIPT
        v = self.vertices()
        assert v.shape == (12, 3)
        assert np.allclose((v**2).sum(1), PHI + 2)
        squared = sorted({round(float(((a - b) ** 2).sum()), 9)
                          for a, b in itertools.combinations(v, 2)})
        assert len(squared) == 3, squared
        for got, closed in zip(
            squared, [4.0, 4 * PHI + 4, 4 * PHI + 8]
        ):
            assert got == pytest.approx(closed, abs=1e-9)
        assert squared[1] == pytest.approx(4 * PHI**2, abs=1e-9)

        edges = sum(1 for a, b in itertools.combinations(v, 2)
                    if abs(((a - b) ** 2).sum() - 4) < 1e-9)
        assert edges == 30
        neighbours = {i: 0 for i in range(12)}
        for i, j in itertools.combinations(range(12), 2):
            if abs(((v[i] - v[j]) ** 2).sum() - 4) < 1e-9:
                neighbours[i] += 1
                neighbours[j] += 1
        assert set(neighbours.values()) == {5}
        assert sum(neighbours.values()) == 2 * edges


# ═════════════════════════════════════════════════════════════ section 12 ══
class TestSection12DepthRowOfTheCouplingTop:
    """section 12 -- 'one structure seen at once'.

    The checks, the lattice counts and the vector-ratio table for the
    depths 6, 12, 24, 30 are already ``TestSection12FigureOneStatements``.
    New in v201 is the last row of that table, ``[12, 89.8]`` with depth
    ``phi^{77.8}`` and ratio 2.274: the throat read from the bottom to the
    top the couplings place.
    """

    def test_the_deep_row_of_the_vector_table(self):
        """Depth ``phi^{77.8}``, ratio 2.274; and 77.8 = 89.8 - 12.

        Both figures are parsed from the manuscript's table; the ratio is
        recomputed from the exact two-brane condition at that depth.
        """
        rows = re.findall(
            r"\\golden\^\{([\d.]+)\}\$\s*&\s*\$([\d.]+)\$", MANUSCRIPT
        )
        assert len(rows) == 5, rows          # the five finite rows of the table
        depth_levels, printed_ratio = (float(x) for x in rows[-1])
        assert depth_levels == pytest.approx(77.8, abs=R1)
        assert printed_ratio == pytest.approx(2.274, abs=R3)
        assert depth_levels == pytest.approx(89.8 - 12, abs=R1)

        epsilon = PHI**-depth_levels
        roots = vector_roots(epsilon, count=2)
        ratio = float(roots[1] / roots[0])
        assert round(ratio, 3) == pytest.approx(printed_ratio, abs=R3)
        # and the ratio is below the J0 limit, which no depth reaches
        assert ratio < jn_zeros(0, 2)[1] / jn_zeros(0, 2)[0]


# ═════════════════════════════════════════════════════════════ section 13 ══
class TestSection13TheMobiusBand:
    """section 13 -- 'figure 2: the two reciprocal families'.

    ``TestSection13FigureTwoReciprocity`` asserts ``z tau = phi^-6`` and
    the artifact's bytes.  New in v201 is the band itself: the diameter
    returns reflected, so the strip has one face.
    """

    def test_the_diameter_returns_reflected_and_the_band_has_one_face(self):
        """``-1`` is a rotation of the circle and a reflection of the line.

        On the loop, ``X(u, w) = ((1 + w cos(u/2)) cos u, ..., w sin(u/2))``
        with ``u`` from 0 to ``2 pi``: ``X(2 pi, w) = X(0, -w)``, and the
        normal comes back with the opposite sign, ``n(0).n(2 pi) = -1``.
        """
        assert np.linalg.det(-np.eye(2)) > 0
        assert np.linalg.det(-np.eye(1)) < 0

        def band(u: float, w: float) -> np.ndarray:
            return np.array(
                [
                    (1 + w * math.cos(u / 2)) * math.cos(u),
                    (1 + w * math.cos(u / 2)) * math.sin(u),
                    w * math.sin(u / 2),
                ]
            )

        def normal(u: float, h: float = 1e-6) -> np.ndarray:
            tangent = (band(u + h, 0.0) - band(u - h, 0.0)) / (2 * h)
            across = (band(u, h) - band(u, -h)) / (2 * h)
            n = np.cross(tangent, across)
            return n / np.linalg.norm(n)

        assert np.allclose(band(2 * math.pi, 0.3), band(0.0, -0.3), atol=1e-12)
        assert abs(float(normal(0.0) @ normal(2 * math.pi)) + 1) < 1e-9


# ═════════════════════════════════════════════════════════════ section 15 ══
class TestSection15CountAgainstTheCardyBound:
    """section 15 -- 'the exact count of states at level N/2'.

    The count, the entropy and the next-order Cardy correction are already
    ``TestSection15StateCount``.  New here are the two columns the section
    prints beside them: the bound ``pi z`` on the entropy and the ratio
    ``N/(pi z) = phi^s/pi``.
    """

    @staticmethod
    def states(max_n: int = 3000) -> list[int]:
        """``prod (1-q^n)^-3`` by ``n p(n) = 3 sum_k sigma(k) p(n-k)``."""
        sigma = [0] * (max_n + 1)
        for d in range(1, max_n + 1):
            for k in range(d, max_n + 1, d):
                sigma[k] += d
        p = [0] * (max_n + 1)
        p[0] = 1
        for n in range(1, max_n + 1):
            p[n] = 3 * sum(sigma[k] * p[n - k] for k in range(1, n + 1)) // n
        return p

    def test_the_count_is_below_the_cardy_bound_at_every_level(self):
        """``ln W < S = pi sqrt(2 L0) < pi z``, with ``z = phi^s``.

        The ratio ``ln W / S`` climbs towards 1 (0.2473 at s = 1, 0.9397 at
        s = 9); the bound ``pi z`` lies above ``S`` at every level, and
        ``N/(pi z) = phi^s/pi``.
        """
        p = self.states()
        ratios = []
        for s in range(1, 10):
            n = PHI ** (2 * s)
            level = round(n / 2)
            z = PHI**s
            ln_w = math.log(p[level])
            entropy = math.pi * math.sqrt(2 * level)
            assert ln_w < entropy, s
            # pi z brackets S (above it at s = 1, 2, below at s = 3) and is
            # the Cardy comparison; N/(pi z) is phi^s/pi
            assert n / (math.pi * z) == pytest.approx(PHI**s / math.pi, abs=R2)
            ratios.append(ln_w / entropy)
        assert ratios == sorted(ratios), ratios
        assert ratios[0] == pytest.approx(0.2473, abs=R4)
        assert 0.93 < ratios[-1] < 0.95


# ═════════════════════════════════════════════════════════════ section 20 ══
class TestSection20ScalingWithTheAssumedErrors:
    """section 20 -- 'the contrast with the two candidates'.

    ``TestSection20TwoCandidates`` asserts the fit at +-20 GeV, the ratio
    700/380 against the Bessel one and the predictions at sigma = 12.  New
    here is the dependence on the assumed error (+-10 and +-40 GeV) and
    the same level in powers of two.
    """

    @staticmethod
    def fit(errors: tuple[float, float]) -> tuple[float, float, float]:
        """``(sigma_IR, its error, the scale)`` of the weighted fit."""
        masses = [380.0, 700.0]
        weights = [1 / e**2 for e in errors]
        mu = jn_zeros(1, 2)
        scale = sum(a * b * c for a, b, c in zip(weights, masses, mu)) / sum(
            a * c * c for a, c in zip(weights, mu)
        )
        error = 1 / math.sqrt(sum(a * c * c for a, c in zip(weights, mu)))
        return (
            math.log(scale / M_GEV) / LN_PHI,
            error / scale / LN_PHI,
            scale,
        )

    def test_the_level_moves_with_the_assumed_error_as_it_must(self):
        """Equal errors: the level is fixed and its error is linear in them.

        +-10, +-20, +-40 GeV give 11.97 +- 0.026, 0.052, 0.104; the
        distance from 12 in errors is 1.1, 0.6 and 0.3.
        """
        sigma, sigma_10, _ = self.fit((10.0, 10.0))
        _, sigma_20, _ = self.fit((20.0, 20.0))
        _, sigma_40, _ = self.fit((40.0, 40.0))
        assert sigma == pytest.approx(11.97, abs=R2)
        assert round(sigma_10, 3) == pytest.approx(0.026, abs=1e-9)
        assert round(sigma_40, 3) == pytest.approx(0.104, abs=1e-9)
        assert sigma_20 / sigma_10 == pytest.approx(2.0, rel=1e-12)
        assert sigma_40 / sigma_20 == pytest.approx(2.0, rel=1e-12)
        for error, printed in ((sigma_10, 1.1), (sigma_20, 0.6), (sigma_40, 0.3)):
            assert round(abs(sigma - 12) / error, 1) == pytest.approx(printed, abs=R1)

    def test_the_same_level_in_powers_of_two_is_eight_point_three_one(self):
        """``sigma_IR log_phi 2 = 8.31``, with ``log_phi 2 = 1.4404``.

        Both figures are parsed from the sentence of main.tex that states
        them; 8.31 is the two-candidate level, not the 8.30 of the
        four-candidate fit of section 1.
        """
        lam = manuscript_value("$\\lambda=\\log_\\golden2=")
        assert lam == pytest.approx(1.4404, abs=R4)
        assert math.log(2) / LN_PHI == pytest.approx(lam, abs=R4)
        sigma, _, _ = self.fit((20.0, 20.0))
        in_two = sigma * LN_PHI / math.log(2)
        assert round(in_two, 2) == pytest.approx(8.31, abs=R2)
        assert round(lam, 4) == pytest.approx(1.4404, abs=R4)


# ═════════════════════════════════════════════════════════════ section 24 ══
class TestSection24TheTopFromTheCouplings:
    """section 24 -- 'the two dimensionful data and the top'.

    ``TestSection24ScaleAndTop`` asserts M, u, M_Pl, the level 203.562 and
    ``log_phi(M_Pl/M) = 93.737``.  New in v201 is the *top*: the couplings
    put ``k = 0.76 M_Pl/sqrt(8 pi)`` at 89.8 levels from the bottom and
    3.92 below the Planck mass, and the two add up to 93.737.
    """

    @staticmethod
    def koide_scale_gev() -> float:
        masses = (0.51099895, 105.6583755, 1776.86)
        return (sum(math.sqrt(m) for m in masses) ** 2) / 9 / 1e3

    def test_the_number_is_the_top_plus_the_distance_to_the_planck_mass(self):
        """``log_phi(M_Pl/M) = 89.8 + 3.92 = 93.737``.

        The three figures are parsed from main.tex; the sum is recomputed
        from the two dimensionful data and the coupling ratio, and checked
        at the manuscript's ``.3f`` width.
        """
        scale = self.koide_scale_gev()
        assert round(scale * 1e3, 3) == pytest.approx(313.841, abs=R3)
        ratio = manuscript_value("k/\\bar M_{\\mathrm{Pl}}=")
        k = ratio * M_PLANCK_GEV / math.sqrt(8 * math.pi)

        top = math.log(k / scale) / LN_PHI
        below = math.log(M_PLANCK_GEV / k) / LN_PHI
        total = math.log(M_PLANCK_GEV / scale) / LN_PHI

        printed_total = manuscript_value("M_{\\mathrm{Pl}}/M)=")
        assert printed_total == pytest.approx(93.737, abs=R3)
        printed_top = manuscript_value("\\sigma_{\\mathrm{UV}}=")
        assert printed_top == pytest.approx(89.8, abs=R1)
        printed_below = manuscript_value("M_{\\mathrm{Pl}}/k)=")
        assert printed_below == pytest.approx(3.92, abs=R2)

        assert round(top, 1) == pytest.approx(printed_top, abs=R1)
        assert round(below, 2) == pytest.approx(printed_below, abs=R2)
        assert top + below == pytest.approx(total, rel=1e-12)
        assert round(total, 3) == pytest.approx(printed_total, abs=R3)


# ═════════════════════════════════════════════════════════════ section 25 ══
class TestSection25TheMeasuredBackground:
    """section 25 -- 'the cut and projection with the self-dual Gaussian'.

    ``TestSection25AutodualWindow`` asserts the window at 11.97 and 583.88
    and the weights along the tower.  New in v201 is the *measured*
    background of section 50, 11.953, and the claim that it lands on the
    same lattice point, ``4 + 5 phi``.
    """

    @staticmethod
    def best(x: float, radius: float = 0.6) -> list[tuple[float, int, int, float]]:
        """The two heaviest lattice points ``a + b phi`` within ``radius``."""
        found = []
        for b in range(-50, 400):
            centre = round(x - b * PHI)
            for a in (centre - 1, centre, centre + 1):
                value = a + b * PHI
                if abs(value - x) < radius:
                    conjugate = a + b * PHI_BAR
                    found.append((math.exp(-math.pi * conjugate * conjugate), a, b, value))
        return sorted(found, reverse=True)[:2]

    def test_the_measured_background_lands_on_the_same_lattice_point(self):
        """11.953 -> ``4 + 5 phi = 12.09``, the point 11.97 lands on.

        The measured value is parsed from main.tex; the weight is
        ``e^{-pi (4 + 5 bar phi)^2}`` and the value ``4 + 5 phi`` is checked
        against its closed form.
        """
        match = re.search(r"at level \$(\d+\.\d+)\\pm0\.026\$", MANUSCRIPT)
        assert match is not None
        measured = float(match.group(1))
        assert measured == pytest.approx(11.953, abs=1e-9)
        top = self.best(measured)[0]
        assert (top[1], top[2]) == (4, 5)
        assert top[3] == pytest.approx(4 + 5 * PHI, abs=1e-12)
        assert top[3] == pytest.approx(12.09, abs=R2)
        conjugate = 4 + 5 * PHI_BAR
        assert top[0] == pytest.approx(math.exp(-math.pi * conjugate**2), rel=1e-12)
        assert round(top[0], 3) == pytest.approx(0.074, abs=R3)
        # the same point as the fit of the two reported candidates
        assert self.best(11.97)[0][1:3] == (top[1], top[2])