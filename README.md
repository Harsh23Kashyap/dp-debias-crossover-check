# Debiasing private statistics: a check of the Section 5 crossover

[Open the interactive study](https://harsh23kashyap.github.io/dp-debias-crossover-check/)

This project reimplements Section 5 of Calmon, Du, Dwork, Finley and Franguridi, "Debiasing Functions of Private Statistics in Postprocessing" (arXiv 2502.13314v4), and tests one extension. The authors released no code; everything here is our own NumPy, SciPy and mpmath code, run locally.

## Question

The paper compares two estimators of a function of private statistics at eps1 = eps2 = 0.5, m = 0.5, L = 1, k = 10 and reports that SD(M_U) drops below SD(M_SS) from n = 13. The prior mu used to fit the degree 10 extension is not stated. We asked whether changing the prior moves that crossover by 3 or more across 9 priors.

## Finding

- Under the exact fit, the crossover was n = 6 for 9 of 9 priors, a range of 0, so the sealed protocol labels the result a tie (actual local execution, 18 of 18 cells, 249.1 s).
- The tie is forced by the objective: in our fit the prior enters only as a constant that is orthogonal to every free column, and the coefficients for cbar = 1.0 and cbar = 0.02 differ by exactly 0.0 (authored diagnostic, results/cbar-invariance.txt).
- Control: the paper reports n = 13; 0 of 9 priors under the exact fit give a crossover in 12 to 14. Read with b = 1, as the appendix writes the Newton step, the crossover is n = 48 for 9 of 9 priors.
- Prior-free values match: under the exact fit the peak ratio SD(M_SS)/SD(M_U) is 15.93 at n = 33 (paper: near 15) and the ratio at n = 300 is 1.8971 (paper: about 1.9).
- Main limit: our objective is our reading of Section 4.1 and the Optimization Details appendix. The difference from n = 13 is a difference in setup whose cause we have not established.

## What was reproduced, extended and built

- Reproduced (partial): the baseline matches the large-n ratio and the peak but not the small-n curve. At n = 0 our SD(M_U) is 12.21 against about 29 read from Figure 1.
- Extended and measured: 9 priors by 2 fit readings (exact, appendix_b1), 125 values of n each. See PROTOCOL.md, AMENDMENT-1.md and FINDINGS.md.
- Application: website/ is a static page with a case explorer over the 18 stored cells (prior and fit choice, one log-scale SD chart with the crossover rule, compare overlay, table and JSON export). website/tools/check_export.py checks an exported record against the shipped data.

## How to run

From this folder:

```
cd environment && uv sync --frozen && cd ..
environment/.venv/bin/python -B -m pytest -q -p no:cacheprovider tests        # 9 passed, 1 skipped (seal check runs through the toolkit)
python3 -B validate/validate_extension.py results/extension-amend-1 "$(mktemp -d)/v.json"   # 77 of 77 checks, 9 of 9 corruptions rejected
python3 -B validate/compare_rerun.py results/extension-amend-1 results/rerun-1 "$(mktemp -d)/r.json" "saved outputs"
environment/.venv/bin/python -B -c "import sys; sys.path.insert(0,'scripts'); import run_extension_amend1 as a; a.sealed.main('results/rerun-2')"   # about 250 s
cd website && npm ci && npm run build && npm run check && npm run preview
```

The extension runner refuses to start unless results/freeze.json matches the sealed files, and refuses to write into an existing output directory.

## Evidence labels

`actual local execution` (runs on our laptop), `authored diagnostic` (a check we wrote to explain a result), `separately implemented local validation` (validate/ imports no producer module), `clean rerun` (results/rerun-1, 18 of 18 cells, 0 differences), `locally QA checked` (website, 41 of 41 checks), `awaiting deployment` (the site is not hosted yet). CLAIMS.md and claims.json give the label and evidence path for every claim.

## Limits

- One parameter setting (k = 10, b = 2). Figure values were read by eye. Privacy guarantees were not checked.
- We did not recompute SD(M_SS) or SD(M_U) in closed form independently of src/debias.py.
- Kamath et al. 2023 Theorem D.6 was not read. No literature search for prior work.

## Licenses and credits

Our code is MIT (LICENSE). The paper is CC BY-SA 4.0; we quote only its reported values. Dependencies and design credits are in DATA_AND_LICENSES.md and THIRD_PARTY_NOTICES.md.

This project was built with AI assistance and checked by running the code. It is an independent study and is not affiliated with or endorsed by the paper's authors or their institutions.

## Running the scripts from this repository

The scripts import one helper module, prt.integrity (file hashes and run receipts), which is included in vendor/prt/. Run them from the repository root with PYTHONPATH=vendor, for example `PYTHONPATH=vendor python3 -B scripts/<script>.py`. Where a command above sets PYTHONPATH=../../toolkit, use PYTHONPATH=vendor instead.
