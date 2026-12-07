# Paper selection

Speed pass (quick depth): 2 candidates shortlisted, the first one passed the feasibility gate, so the second was not assessed further. Checked 2026-12-02.

## Candidate 1: Debiasing Functions of Private Statistics in Postprocessing

- Venue and year: arXiv 2502.13314, v4 (29 Apr 2025; v3 is a withdrawn placeholder, and the v4 comment says it equals v2)
- Authors: Flavio Calmon (Harvard), Elbert Du (Harvard), Cynthia Dwork (Harvard), Brian Finley (U.S. Census Bureau), Grigory Franguridi (USC Dornsife Center for Economic and Social Research). Dwork is author 3 of 5, Harvard affiliation, read from the `\author` and `\affil` lines of the arXiv source main.tex.
- Open access: https://arxiv.org/abs/2502.13314 and https://arxiv.org/pdf/2502.13314 (39 pages)
- Paper license: CC BY-SA 4.0 (arXiv abstract page license link; the source footnote also states CC BY-SA 4.0 for the four non-government authors, and work by the Census Bureau author falls under 17 U.S.C. 105).
- Code: none released. No repository link in the abstract page or the source (searched main.tex for "github" and "code"). There is no LICENSE file to read. The experiment would be reimplemented from Algorithms 1 and 2, Section 4.1 and Appendix "Optimization Details".
- Data: none. Section 5 is a synthetic numerical study over sample size n with mean fixed at 0.5. No personal data.
- Feasibility gate:
  - Authorship: pass (verified above).
  - Access: pass (source bundle and PDF downloaded, HTTP 200).
  - Artifact: partial. No author code, but both mechanisms are short and fully specified, and the tools are pip packages (NumPy, SciPy). One input is missing: the prior measure mu used to fit the k = 10 polynomial extension in Section 5 is not stated in the text I read.
  - Data: pass (synthetic).
  - Compute fit: pass. The headline result is a standard deviation curve over n from 1 to 300 for two mechanisms. M_SS has a closed form; M_U needs one Newton step for 8 coefficients plus a variance integral per n. I estimate well under 5 minutes on a laptop CPU per run, so under 15 minutes for a run and its clean rerun. Not yet run.
  - Scale: pass. The paper's own scale (n up to 300, one privacy budget setting) runs at full size.
- Substance scores (my judgment): scientific value 22/30, centrality 18/25 (Dwork is a middle author on a Harvard-led paper in her own area, differential privacy), headroom 15/20 (the missing prior and the k = 10 choice leave room to test sensitivity), scale invariance 14/15, application and fit 9/10 (differential privacy, a core area of the professor). Total 78/100.
- Claim to reproduce: with epsilon1 = epsilon2 = 0.5 and mean 0.5, SD(M_U) exceeds SD(M_SS) for n < 13, the ratio SD(M_SS)/SD(M_U) peaks near 15, and it settles near 1.9 for n of at least 115 (Section 5, Figures 1 to 3).

## Candidate 2: Order-Independence Without Fine Tuning

- Venue and year: arXiv 2406.06581
- Authors (arXiv abstract page): Reid McIlroy-Young, Katrina Brown, Conlan Olson, Linjun Zhang, Cynthia Dwork (5 of 5). Affiliations not checked.
- Code: https://github.com/reidmcy/set-based-prompting (license not read).
- Not assessed further: candidate 1 passed first. Judging from the title and repository name only (abstract not read), its experiments prompt large language models, which would mean many local generations, outside the CPU budget for this stage.

## Chosen paper

Chosen paper: Debiasing Functions of Private Statistics in Postprocessing (arXiv 2502.13314v4). It passed every gate item except that there is no released code, and its primary experiment is a small synthetic computation in NumPy and SciPy that tests an accuracy claim about a differential privacy mechanism.

Risk carried forward: the prior mu for Section 5 is unstated, so the M_U curve at small n may not match exactly. The large-n ratio of about 1.9 follows from the Laplace and t3 variances alone and should match whatever the prior.
