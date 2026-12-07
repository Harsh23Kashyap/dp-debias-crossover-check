# Ideas

## Candidates

1. Prior sensitivity of the crossover: sweep the prior mu over a fixed cohort and record where SD(M_U) first stays below SD(M_SS). Cost: minutes of CPU.
2. Appendix-literal fit: fit the extension with the appendix formulas read with b = 1 while the noise has b = 2, and check whether that reproduces the reported crossover at 13 and what bias it adds below L. Cost: minutes.
3. Polynomial order: repeat the baseline for k in {4, 6, 8, 12, 14}, which the Conclusions name as a possible improvement. Cost: minutes, but needs a fresh precision check at high k.

## Novelty check

Not searched (quick depth). Closest paper met in the reading: the chosen paper itself (arXiv 2502.13314v4), whose Conclusions mention higher polynomial orders but not the prior; candidate 3 overlaps with that remark, candidates 1 and 2 do not appear in what I read. Kamath et al. 2023 (the M_SS source) was not read.

## Chosen hypothesis

Candidates 1 and 2 together, as one sealed run. Mechanism: the fitted polynomial depends on mu only through cbar, and its tail below L drives SD(M_U) at small n, so moving cbar should move the crossover. Hypothesis: across the 9-prior cohort in PROTOCOL.md (cbar from about 0.02 to 1), the crossover n under the exact fit spans 3 or more values. Outcomes that can be told apart: range of 3 or more supports it; range of 1 or less is a tie (prior-insensitive); range of 2 is inconclusive. Secondary: whether any cohort prior reaches 13 plus or minus 1 under the exact fit versus the appendix-literal fit.
