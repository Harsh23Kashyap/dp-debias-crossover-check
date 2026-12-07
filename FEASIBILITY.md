# Feasibility

- Tools: uv 0.11.31 (Homebrew), CPython 3.13.14 picked by uv, numpy 2.3.4, scipy 1.16.3 (installed, not imported by the code), mpmath 1.3.0, pytest 8.4.2. Lockfile: environment/uv.lock (environment/pyproject.toml pins all four).
- Install commands used: `cd environment && uv lock && uv sync`.
- Inputs: arXiv 2502.13314v4 PDF sha256 f84fdd10f4493b31db59897d75b1a0744f6789fc5d7d2acd342fb7dc0dca9db2, source bundle sha256 bfcd898470be31955734b79d046cfa95b745ab1f72741521180d49fc57bb1a12 (in the shared cache). No datasets; the study is synthetic.
- Preflight (actual local execution, 2026-12-02): 10 of 10 tests pass in 0.78 s (`environment/.venv/bin/python -m pytest -q tests`). The development-slice baseline ran in 9.7 s for 67 values of n. Numerical precision: SD(M_U) at n = 5, 6 and 13 agrees to 15 significant digits between 30 and 60 mpmath digits (results/discriminating-power.txt).
- Extension cost estimate (not run): 9 priors x 2 fits x 125 values of n, about 0.145 s per value from the baseline timing, so about 5.5 minutes of one core.
- No credentials, network or GPU needed at run time.
