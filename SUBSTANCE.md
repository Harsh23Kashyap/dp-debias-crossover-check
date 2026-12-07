# Substance

## What an expert learns

In a reimplementation of Section 5 of arXiv 2502.13314v4, the least-squares objective for the degree 10 extension makes the unstated prior drop out exactly, so the prior cannot explain why our crossover is n = 6 (9 of 9 priors) instead of the reported n = 13.

## Strongest objection

The objective in src/debias.py is our reading of Section 4.1 and the Optimization Details appendix, not the authors' code. If the paper's objective differs, the prior could still matter and the n = 13 gap could be a reimplementation error rather than a difference in setup. The prior-free quantities (peak 15.93 at n = 33, ratio 1.8971 at n = 300) match, which narrows the error to the small-n extension but does not rule it out.

## Auditor verdict

Accept (auditor, Stage 17, 2026-12-02). 12 of 12 claims trace to their evidence files; the headline is a tie (0 range over 9 of 9 priors) with its cause traced to the objective, stated as our reading of the paper and not as an author error. The strongest objection above stands and is disclosed on the site and in the email.
