import os
import subprocess
import sys

import pytest

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PKG, "src"))
import debias as d


@pytest.fixture(scope="module")
def p():
    return d.fit_extension(0.6, 2.0)


@pytest.mark.parametrize("n", [1, 2, 13, 60])
def test_unbiased_for_n_at_least_L(p, n):
    assert abs(float(d.g_moment(p, n, 2.0, 1, 1)) * n - 1) < 1e-12


def test_extension_value_at_L(p):
    # g(L) = h(L) - b^2 h''(L) = 1 - 4 * 2 for h matching 1/x at L = 1, b = 2
    assert abs(float(p[0]) + 7) < 1e-12


def test_prior_enters_only_through_cbar():
    a = d.fit_extension(d.prior_weight_mean({3: 1}, 2.0, 1), 2.0)
    b = d.fit_extension(1 / __import__("mpmath").mpf(3), 2.0)
    assert all(abs(float(x - y)) < 1e-30 for x, y in zip(a, b))


def test_mss_closed_form():
    assert abs(d.sd_mss(300, 0.5) - 6 / 300) < 1e-12
    assert abs(d.sd_mss(1, 0.5) - 6) < 1e-12


def test_large_n_ratio(p):
    assert abs(d.sd_mss(300, 0.5) / d.sd_mu(300, 0.5, 0.5, 0.5, p) - 6 / 10 ** 0.5) < 0.01


def test_crossover_requires_persistence():
    rows = {1: (5, 1), 2: (0.5, 1), 3: (2, 1), 4: (0.5, 1), 5: (0.4, 1)}
    assert d.crossover(rows) == 4


def test_extension_runner_refuses_without_seal(tmp_path):
    seal = os.path.join(PKG, "results", "freeze.json")
    if os.path.exists(seal):
        pytest.skip("sealed package: the runner's seal check is exercised by prt check-seal")
    r = subprocess.run([sys.executable, os.path.join(PKG, "scripts", "run_extension.py"), str(tmp_path / "x")], capture_output=True, text=True)
    assert r.returncode != 0
