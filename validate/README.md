# validate

- validate_extension.py: recomputes every crossover, peak, ratio and the mechanism check from the stored outputs without importing any producer module, then runs 9 planted corruptions. `python3 -B validate/validate_extension.py <run_dir> <out_json>`.
- compare_rerun.py: compares a rerun directory with the sealed run under the PROTOCOL.md tolerance. `python3 -B validate/compare_rerun.py <original_dir> <rerun_dir> <out_json> <command>`.
