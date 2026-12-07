# Exposure ledger

Every look at numbers before the seal. Priors are written as their cbar value.

| When | What ran | Priors seen | n values seen | Purpose |
|---|---|---|---|---|
| 2026-12-02, before BASELINE_FIDELITY.md | smoke call in a python one-liner | uniform 1..300 (cbar 0.6051) | E[g] check at 1, 13, 100; SDs at 300 | code works |
| 2026-12-02, after BASELINE_FIDELITY.md | scripts/run_baseline.py via prt heavy | uniform 1..300 (cbar 0.6051) | 0 to 60, 80, 115, 150, 200, 250, 300 | baseline |
| 2026-12-02 | precision check (results/discriminating-power.txt) | uniform 1..300 | 5, 6, 13 | discriminating power |
| 2026-12-02 | pytest | cbar 0.6 and point mass at 3 (cbar 1/3) | 1, 2, 13, 60, 300 | unit tests; point mass at 3 is in the cohort, only its coefficients were compared, no SD curve or crossover was computed for it |
