# Amendment 1: output directory not created by the sealed runner

Written 2026-12-02, after the first sealed run failed and before the second run started.

## What failed

The first run of the PROTOCOL.md command (started 2026-12-02T03:25:26+0530, finished 03:25:51+0530) exited 1 after 19.2 s. scripts/run_extension.py calls integrity.append_progress on results/extension/progress.jsonl before anything has created results/extension/, so the first progress write raised FileNotFoundError. No result file was written. The receipt and log are kept in results/extension-attempt-1/ (extension-run.json.gz, heavy.log).

## Correction

scripts/run_extension_amend1.py imports the sealed scripts/run_extension.py without editing it, makes append_progress create the parent directory first, and calls the sealed main with the output directory results/extension-amend-1. The seal check, the 9-prior cohort, both fits, the numerics, the primary endpoint and the refuse-to-overwrite rule are unchanged. No sealed file is edited. The cohort, endpoint and decision rules in PROTOCOL.md apply as written.

## What was seen before this amendment

Nothing from the extension cohort: the failed run printed only the traceback. The first cell (point_1/exact) was computed in memory and discarded without being logged or printed.
