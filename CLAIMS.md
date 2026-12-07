# Claims

Every sentence and number that may appear on the site or in the email. Evidence paths are relative to the package root.

- C1 (actual local execution): Under the exact fit, the crossover was n = 6 for 9 of 9 priors, a range of 0, so the sealed protocol labels the result a tie. Evidence: results/extension-amend-1/summary.json#/crossover_range_exact, results/extension-validation.json#/passed.
- C2 (authored diagnostic): The tie is forced by the objective: in our fit the prior enters only as a constant that is orthogonal to every free column, and the coefficients for cbar = 1.0 and cbar = 0.02 differ by exactly 0.0. Evidence: results/cbar-invariance.txt.
- C3 (actual local execution): The paper reports a crossover at n = 13; 0 of 9 priors under the exact fit give a crossover in 12 to 14. Evidence: results/extension-amend-1/summary.json#/any_exact_within_13pm1.
- C4 (actual local execution): Read with b = 1, as the appendix writes the Newton step, the extension gives a crossover at n = 48 for 9 of 9 priors. Evidence: results/extension-amend-1/summary.json#/crossover_appendix_b1.
- C5 (actual local execution): Under the exact fit, the peak ratio SD(M_SS)/SD(M_U) is 15.93 at n = 33 and the ratio at n = 300 is 1.8971, against a reported peak near 15 and about 1.9. Evidence: results/extension-amend-1/cells.json#/point_1~1exact/peak_ratio, results/extension-amend-1/cells.json#/point_1~1exact/ratio_300.
- C6 (actual local execution): Under the appendix_b1 fit, the peak ratio is 8.18 at n = 64. Evidence: results/extension-amend-1/cells.json#/point_1~1appendix_b1/peak_ratio.
- C7 (actual local execution): Under the exact fit, the relative bias of g at n = 1, 13 and 100 is below 1e-59 for 9 of 9 priors; the appendix_b1 fit has bias -0.287 at n = 1 and -0.00925 at n = 13. Evidence: results/extension-amend-1/cells.json#/point_1~1exact/rel_bias_g, results/extension-amend-1/cells.json#/point_1~1appendix_b1/rel_bias_g.
- C8 (actual local execution): At n = 0, our SD(M_U) is 12.21 against about 29 read from the paper's Figure 1, and both SDs stay above 1 only through n = 14 against the reported 19. Evidence: results/baseline/summary.json#/sd_n0/mu, results/baseline/summary.json#/both_over_1_through.
- C9 (separately implemented local validation): A separately written validator passed 77 of 77 checks and rejected 9 of 9 planted corruptions. Evidence: results/extension-validation.json#/passed.
- C10 (clean rerun): A clean rerun gave 18 of 18 cells with 0 differences. Evidence: results/rerun.json#/matched.
- C11 (actual local execution): The first sealed run exited 1 after 19.2 s because the runner wrote progress before creating its output directory; an amendment fixed this without editing any sealed file. Evidence: AMENDMENT-1.md, results/extension-attempt-1/heavy.log.
- C12 (actual local execution): The full extension took 249.1 s for 18 of 18 cells. Evidence: results/extension-amend-1/summary.json#/seconds.
