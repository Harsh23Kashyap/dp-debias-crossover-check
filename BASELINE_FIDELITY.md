# Baseline fidelity

Written 2026-12-02 before the baseline run. One smoke call ran first (see results/exposure-ledger.md): it checked E[g(n + Lap(0, 2))] times n at n = 1, 13 and 100 and the two SDs at n = 300 under the baseline prior.

## Reported

arXiv 2502.13314v4, Section 5 text and Figures 1 to 3 (settings: eps1 = eps2 = 0.5, m = 0.5, L = 1, k = 10, beta = eps2/12, tau = sqrt(3)/eps2).

- SD(M_U) > SD(M_SS) for n < 13, reversed for larger n (text).
- Both SDs exceed 1 for n <= 19 (text).
- SD(M_SS)/SD(M_U) rises to a peak near 15, then about 1.9 for n >= 115 (text). Peak location near n = 37 (Figure 3, read by eye).
- At n = 0: SD(M_U) about 29, SD(M_SS) about 6 (Figure 1, read by eye).

No code, outputs or logs are released, so there is no released-output replay. The baseline is an actual local execution of a reimplementation.

## Ours

- Reimplementation in src/debias.py from Algorithms 1 and 2, Section 4.1 and the Optimization Details appendix. The extension polynomial is fitted by a closed-form least-squares solve at 60 digits (mpmath), not by the appendix Newton step, which writes the recursion with b = 1 terms; for a quadratic objective both reach the same optimum if the appendix formulas are right.
- The prior mu is not stated in the paper. Our choice for the baseline: uniform on the integers 1 to 300 (the plotted range). The fitted polynomial depends on mu only through cbar = sum mu(q) e^(-q/b)/q / sum mu(q) e^(-q/b), because the x and q integrals separate for x < L <= q. For this prior cbar = 0.6051.
- V[m_U] uses V[s~] = 2/eps2^2 (the paper writes eps1; equal here). For n < L we use the general E[m~^2] - E[m~]^2, since M_U is not unbiased there.
- Development slice: n = 0 to 60 and n in {80, 115, 150, 200, 250, 300}, baseline prior only.

## Tolerance

Stated before running.

- Crossover (first n from which SD(M_U) <= SD(M_SS) stays true): 13, within plus or minus 2.
- Ratio at n = 115, 200 and 300: 1.9, within plus or minus 0.05.
- Peak ratio: 15 within plus or minus 2, location n in 30 to 45.
- Both SDs > 1 for every n <= 19: exact match required at n = 19; one-step slack allowed at n = 20.
- n = 0: SD(M_SS) in 5.5 to 7; SD(M_U) in 20 to 38 (by-eye figure reading, so a wide band).

## Verdict

Actual local execution, 2026-12-02, development slice only (results/baseline/summary.json, curve.jsonl, run.log; 9.7 s).

| Check | Reported | Ours | Tolerance | Result |
|---|---|---|---|---|
| Ratio at n = 115, 200, 300 | about 1.9 | 1.896, 1.897, 1.897 | 1.85 to 1.95 | within |
| Peak ratio and location | near 15, n near 37 | 15.93 at n = 33 | 13 to 17, n 30 to 45 | within |
| Crossover n | 13 | 6 | 11 to 15 | outside |
| Both SDs > 1 through n | 19 | 14 | 19 (20 with slack) | outside |
| n = 0 SDs | M_U about 29, M_SS about 6 | M_U 12.21, M_SS 6.26 | M_U 20 to 38, M_SS 5.5 to 7 | M_SS within, M_U outside |

Verdict: partial. The prior-free parts (M_SS everywhere, the large-n ratio and the peak) match. The small-n M_U curve is lower than the paper's under our prior, which moves the crossover from 13 to 6. Discrepancy decision: not fixed by tuning. The unstated prior and the appendix fitting formulas are the two candidate causes, and the sealed extension tests both (PROTOCOL.md) instead of choosing a prior after seeing this result.
