# Gap

## Demonstrated

Section 5 of arXiv 2502.13314v4 compares two unbiased private mean mechanisms on synthetic settings only (eps1 = eps2 = 0.5, true mean 0.5, n from 0 to 300). M_U (Laplace noise on sum and count, then an unbiased estimator of 1/n with a degree 10 polynomial extension below L = 1) has a larger SD than M_SS (smooth sensitivity with t3 noise) for n < 13 and a smaller SD after that. The ratio SD(M_SS)/SD(M_U) peaks near 15 and settles near 1.9 for n >= 115. The paper assumes n >= L for unbiasedness and computes V[g] numerically.

## Reproducible here

All of it, on a laptop CPU. There is no released code, so the reproduction is a reimplementation (src/debias.py). The development-slice baseline took 9.7 seconds for 67 values of n.

## Weakness

The polynomial extension is fitted to minimise expected squared error under a prior mu on n, and Section 5 does not state mu. For x < L <= q the objective's two integrals separate, so mu enters only through one number, cbar = sum mu(q) e^(-q/b)/q / sum mu(q) e^(-q/b). The small-n M_U curve, and with it the reported crossover at n = 13, therefore depends on an unreported choice. Our baseline with a uniform prior on 1 to 300 (cbar 0.605) gives a crossover at n = 6, not 13 (BASELINE_FIDELITY.md). A second possible source: the Optimization Details appendix writes the coefficient recursion and the derivative formulas with b = 1 factors (for example "2 + L^2"), while Section 5 uses b = 1/eps1 = 2.

## Prior work

Not searched (quick depth). Within the paper, the Conclusions say the numerical integration was not optimised and higher polynomial orders might lower the error; the paper does not vary mu. The comparison mechanism comes from Kamath et al. 2023, Theorem D.6, which I have not read.

## Outcomes

- Useful: the crossover n moves by 3 or more across a pre-stated prior cohort, so the reported 13 should carry its prior; or no prior with the exact fit reaches 13 plus or minus 1 while the appendix-literal b = 1 fit does, which locates the discrepancy in the fitting formulas.
- Tie: the crossover range across the cohort is 1 or less; the reported number does not depend on mu and the gap to 13 is elsewhere.
- Failure: the reimplementation fails its own mechanism check (E[g(n~)] times n differs from 1 by more than 1e-9 for some n >= 1 under the exact fit), which would make every curve untrustworthy.
