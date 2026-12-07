# Findings

Paper: arXiv 2502.13314v4, "Debiasing Functions of Private Statistics in Postprocessing", Section 5 (eps1 = eps2 = 0.5, m = 0.5, L = 1, k = 10). No author code is released; everything below comes from our NumPy, SciPy and mpmath reimplementation, run locally.

## Primary result

Under the exact fit, the crossover sample size (the first n from which SD(M_U) <= SD(M_SS) holds at every later grid point) was n = 6 for 9 of 9 priors. The crossover range is 0, so by the sealed protocol the label is tie, not the predicted spread of 3 or more (actual local execution, 18 of 18 cells, 249.1 s).

The objective forces this tie, so it tells us nothing about how the priors differ. In our fit the prior enters only as a constant shift, and that constant is orthogonal to every free column of the least-squares problem under the weight e^(u/b) (results/cbar-invariance.txt). The fitted coefficients for cbar = 1.0 and cbar = 0.02 differ by exactly 0.0. The protocol assumed the prior would matter through cbar. Under this objective it cannot.

## Control beside it

The paper reports a crossover at n = 13. Under the exact fit, 0 of 9 priors give a crossover in 12 to 14. Read with b = 1, as the appendix's Newton step writes it, the extension gives n = 48 for 9 of 9 priors, also outside 12 to 14. The prior-free parts match the paper: under the exact fit the peak ratio SD(M_SS)/SD(M_U) is 15.93 at n = 33 (paper: near 15), and the ratio at n = 300 is 1.8971 (paper: about 1.9). Under the appendix_b1 fit the peak is 8.18 at n = 64 and the ratio at n = 300 is also 1.8971.

The mechanism check passed. Under the exact fit, the relative bias of g at n = 1, 13 and 100 is below 1e-59 for 9 of 9 priors. The appendix_b1 fit is biased: -0.287 at n = 1 and -0.00925 at n = 13.

## What failed

- The first sealed run exited 1 after 19.2 s because the runner wrote progress before creating its output directory. AMENDMENT-1.md fixes this without editing any sealed file. The failed run is kept in results/extension-attempt-1/.
- The hypothesis design failed: the prior cannot move the crossover under the implemented objective, so the extension could not test what it was meant to test.
- The baseline did not reproduce the small-n curve. At n = 0, SD(M_U) is 12.21 against about 29 read from Figure 1, and both SDs stay above 1 only through n = 14 against the reported 19.

## Checks

- A separately written validator recomputed every crossover, peak and ratio from the stored curves: 77 of 77 checks passed, and 9 of 9 planted corruptions were rejected.
- A clean rerun into a new directory gave 18 of 18 cells with 0 differences, and cells.json was bitwise identical. Because the computation is deterministic, a defect in the objective would reproduce the same way, so the rerun cannot catch one.

## Limits

- The difference from the paper's n = 13 is a difference in setup, and we have not pinned down its cause. Candidates: the fitting objective (ours reads Section 4.1 as a weighted least-squares on g; the paper may intend another), the unstated prior under some other objective, or the V[m_U] formula at small n. The paper does not state the prior mu.
- Figure values were read by eye.
- One parameter setting (k = 10, b = 2) only. Privacy guarantees were not checked.
- Kamath et al. 2023 Theorem D.6 was not read.
- We did not recompute SD(M_SS) or SD(M_U) in closed form independently of src/debias.py.

## Unrun

- A line-by-line comparison of fit_extension in src/debias.py against the paper's Optimization Details appendix, to find which objective, if any, makes the prior matter and yields n = 13.
- The polynomial order sweep (IDEAS candidate 3).
- A literature search for prior work.
