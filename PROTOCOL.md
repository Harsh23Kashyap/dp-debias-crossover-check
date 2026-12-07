# Protocol: prior sensitivity of the M_U versus M_SS crossover

## Status at registration

UNRUN; locally frozen on 2026-12-02 by `prt seal` (results/freeze.json). Only the development slice in results/exposure-ledger.md was looked at before the seal.

## Question

In Section 5 of arXiv 2502.13314v4, how much does the sample size at which M_U becomes more accurate than M_SS depend on the unstated prior mu used to fit the polynomial extension, and does any prior, or the appendix formulas read with b = 1, reproduce the reported crossover at n = 13?

## Hypothesis

For x < L <= q the fit objective separates, so mu enters only through cbar = sum mu(q) e^(-q/b)/q / sum mu(q) e^(-q/b). The polynomial tail below L sets SD(M_U) at small n. Prediction: across the 9-prior cohort below, the crossover n under the exact fit spans 3 or more integer values.

## Data

Synthetic only. eps1 = eps2 = 0.5, true mean m = 0.5, L = 1, k = 10, b = 2, beta = eps2/12, tau = sqrt(3)/eps2. n grid: 0 to 120 and 150, 200, 250, 300.

## Evaluation cohort

Rule fixed now: 9 priors on the integers. Point masses at 1, 2, 3, 5, 10, 20, 50 (cbar 1 down to 0.02), uniform on 1 to 10, uniform on 1 to 1000. The development slice used before the seal was the uniform prior on 1 to 300 only; uniform on 1 to 1000 has nearly the same cbar (e^(-q/2) makes q above 300 negligible), so its result is close to an exposed one and is reported as such. No prior is added or dropped after the seal.

## Methods

scripts/run_extension.py, using src/debias.py: closed-form least-squares fit of the degree 10 extension at 60 mpmath digits, E[g] and E[g^2] in closed form below L and by mpmath quadrature above L, V[m_U] = (s^2 + 2/eps2^2) E[g^2] - s^2 E[g]^2, SD(M_SS) in closed form. Two fits per prior: "exact" (b = 2 in the extension) and "appendix_b1" (b = 1 in the extension polynomial, noise b = 2 elsewhere). Mechanism check: under the exact fit, E[g(n + Lap(0, 2))] times n equals 1 within 1e-9 at n = 1, 13 and 100 for every prior; the appendix_b1 fit is expected to fail this and its bias is reported, not hidden.

## Control

The paper's own reported curve (crossover 13, peak near 15, ratio 1.9) and our development-slice baseline under uniform 1 to 300 (crossover 6). M_SS does not depend on mu, so it is the same control curve in every cell.

## Primary endpoint

Crossover range: max minus min, over the 9 cohort priors, of the first n >= 1 from which SD(M_U) <= SD(M_SS) holds for every later grid value, under the exact fit. Target: 3 or more supports the hypothesis.

## Analysis plan

- Independent unit: one prior (9 units). The computation is deterministic, so there is no sampling noise, no seeds and no clustering; the only error is numerical.
- Minimum detectable effect: 1 step of n. The precision check on the development slice found SD(M_U) differences between 30 and 60 digits below 1e-14, against a smallest SD gap of 0.092 near the crossover (results/discriminating-power.txt), so a one-step shift is resolvable. 9 priors spanning cbar 0.02 to 1 is the smallest cohort that covers the cbar range with at least two points per decade.
- Discordant-pair floor: not applicable (no paired binary outcomes).
- Tie: range of 1 or less (equivalence margin plus or minus 1 step around the median crossover).
- Inconclusive: range exactly 2, or any exact-fit cell failing the mechanism check.
- Secondary decision: report whether any exact-fit prior gives a crossover in 12 to 14, and the same for appendix_b1.

## Secondary measures

Peak ratio and its location, ratio at n = 300, relative bias of g at n = 1, 13 and 100, per cell; wall time.

## Costs

About 5.5 minutes of one CPU core (18 cells x 125 values of n x about 0.145 s, from baseline timing). Run as `cd <workspace>/toolkit && python3 -m prt heavy -- ./environment/.venv/bin/python ./scripts/run_extension.py`.

## Rerun tolerance

A clean rerun into a new directory must give identical crossover and peak n values and SDs equal to 1e-10 relative.

## Failure handling

The runner exits without writing if the seal check fails or the output directory exists. A failed or interrupted run keeps its directory and progress.jsonl; corrections go in AMENDMENT-1.md and a new output directory.

## Validation scope

Validates the reimplementation against the paper's text and figures only; no author code exists. Does not validate Kamath et al. 2023 Theorem D.6 (not read) or privacy guarantees. Priors outside the cohort and k other than 10 are out of scope.

## Unrun

The extension itself (command under Costs). Polynomial order sweep (IDEAS candidate 3). Literature search for prior work.
