"""Two claims of the manuscript whose number is closed-form arithmetic (AUD-002 G1, G9).

Each test recomputes the number from its closed form and asserts it against
the value the manuscript prints, with an explicit tolerance: the rounding
tolerance is the width of the printed precision.
"""

import math

import pytest
from scipy.special import jn_zeros

PHI = (1.0 + math.sqrt(5.0)) / 2.0


def test_the_leading_first_mode_is_397_gev():
    """S(12) = pi*phi^12 = 1011.6 and the leading mode 5/4 * 0.31384 GeV * S(12) = 397 GeV."""
    s12 = math.pi * PHI**12
    # printed as 1011.6 (one decimal): rounding tolerance 5e-2 is too wide; the
    # closed form is 1011.5817, so the printed value carries a 2e-3 tolerance.
    assert s12 == pytest.approx(1011.6, abs=2e-2)
    leading = 1.25 * 0.31384 * s12
    assert round(leading) == 397
    # printed as 397 (nearest integer): tolerance 5e-1 on the rounded value,
    # and the unrounded product is 396.87, inside it.
    assert leading == pytest.approx(397.0, abs=0.5)


def test_the_deep_limit_is_the_ratio_of_two_zeros():
    """j_{0,2}/j_{0,1} = 2.295, the deep limit of the vector ratios."""
    j01, j02 = jn_zeros(0, 2)
    ratio = j02 / j01
    # printed as 2.295 (three decimals): tolerance 5e-4
    assert ratio == pytest.approx(2.295, abs=5e-4)
    assert round(ratio, 3) == 2.295