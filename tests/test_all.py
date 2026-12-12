import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import numpy as np
import pandas as pd

from scipy.optimize import curve_fit
from common import clean, COLS

from analysis import expo, line, r2


def test_clean_drops_bad_rows_and_adds_wc():
    rows = [[300, 0, 0, 150, 0, 900, 800, 28, 40.0]] * 2 + \
           [[0, 0, 0, 150, 0, 900, 800, 28, 40.0],
            [300, 0, 0, 150, 0, 900, 800, 7, np.nan]]
    df = clean(pd.DataFrame(rows, columns=COLS))
    assert len(df) == 1 and np.isclose(df.wc[0], 0.5)


def test_r2_perfect_fit_is_one():
    y = np.array([1.0, 2.0, 3.0])
    assert np.isclose(r2(y, y), 1.0)


def test_line_and_expo_values():

    assert np.isclose(line(2.0, 1.0, 3.0), 7.0)
    assert np.isclose(expo(0.0, 50.0, 2.0), 50.0)


def test_expo_fit_recovers_parameters():
    rng = np.random.default_rng(0)
    x = rng.uniform(0.3, 0.8, 300)
    y = expo(x, 120, 1.5) + rng.normal(0, 0.1, 300)
    p, _ = curve_fit(expo, x, y, p0=[100, 1])
    assert np.allclose(p, [120, 1.5], rtol=0.05)
