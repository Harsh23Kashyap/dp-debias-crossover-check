"""Compare a clean rerun directory against the sealed run by the PROTOCOL.md rerun tolerance.

Rule: identical crossover and peak n values; SDs (and the ratios derived from them) equal to 1e-10 relative.
Usage: python3 -B validate/compare_rerun.py <original_dir> <rerun_dir> <out_json> <command>
"""
import json
import os
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REL = 1e-10


def rel(a, b):
    return abs(a - b) / max(abs(a), abs(b), 1e-300)


def main(orig, rerun, out_json, command):
    a = json.load(open(os.path.join(PKG, orig, "cells.json")))
    b = json.load(open(os.path.join(PKG, rerun, "cells.json")))
    sa = json.load(open(os.path.join(PKG, orig, "summary.json")))
    sb = json.load(open(os.path.join(PKG, rerun, "summary.json")))
    diffs = []
    if set(a) != set(b):
        diffs.append({"field": "cells", "original": sorted(a), "rerun": sorted(b)})
    worst = 0.0
    for k in sorted(set(a) & set(b)):
        for f in ("crossover", "peak_n"):
            if a[k][f] != b[k][f]:
                diffs.append({"field": f"{k}/{f}", "original": a[k][f], "rerun": b[k][f]})
        for f in ("peak_ratio", "ratio_300"):
            worst = max(worst, rel(a[k][f], b[k][f]))
            if rel(a[k][f], b[k][f]) > REL:
                diffs.append({"field": f"{k}/{f}", "original": a[k][f], "rerun": b[k][f]})
        if [r["n"] for r in a[k]["curve"]] != [r["n"] for r in b[k]["curve"]]:
            diffs.append({"field": f"{k}/curve/n", "original": "grid", "rerun": "different grid"})
            continue
        for ra, rb in zip(a[k]["curve"], b[k]["curve"]):
            for f in ("sd_mu", "sd_mss"):
                e = rel(ra[f], rb[f])
                worst = max(worst, e)
                if e > REL:
                    diffs.append({"field": f"{k}/curve/n={ra['n']}/{f}", "original": ra[f], "rerun": rb[f]})
    for f in ("crossover_exact", "crossover_range_exact", "any_exact_within_13pm1", "crossover_appendix_b1"):
        if sa.get(f) != sb.get(f):
            diffs.append({"field": f"summary/{f}", "original": sa.get(f), "rerun": sb.get(f)})
    bitwise = json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)
    rec = {"label": "clean rerun",
           "environment": "same locked environment/.venv (uv.lock, CPython 3.13.14), no new build; "
                          "python -B, PYTHONDONTWRITEBYTECODE=1, PYTHONPYCACHEPREFIX set to an empty directory "
                          "so existing __pycache__ is not read, PYTHONNOUSERSITE=1",
           "commands": [command],
           "original": orig, "rerun_dir": rerun,
           "compared": ["cells.json/<cell>/crossover", "cells.json/<cell>/peak_n", "cells.json/<cell>/peak_ratio",
                        "cells.json/<cell>/ratio_300", "cells.json/<cell>/curve/*/sd_mu",
                        "cells.json/<cell>/curve/*/sd_mss", "summary.json/crossover_exact",
                        "summary.json/crossover_range_exact", "summary.json/any_exact_within_13pm1",
                        "summary.json/crossover_appendix_b1"],
           "excluded_fields": ["summary.json/seconds", "progress.jsonl/t", "cells.json/<cell>/rel_bias_g (checked by the validator, not in the protocol tolerance)"],
           "tolerances": {"crossover": "exact", "peak_n": "exact", "sd_mu, sd_mss, peak_ratio, ratio_300": f"{REL} relative"},
           "cells_compared": len(set(a) & set(b)),
           "max_relative_difference": worst,
           "bitwise_identical_cells_json": bitwise,
           "matched": not diffs, "differences": diffs[:50]}
    path = os.path.join(PKG, out_json)
    if os.path.exists(path):
        sys.exit(f"refusing to overwrite {path}")
    with open(path, "w") as fh:
        json.dump(rec, fh, indent=1)
    print(json.dumps({k: rec[k] for k in ("matched", "cells_compared", "max_relative_difference", "bitwise_identical_cells_json")}))
    print(f"differences: {len(diffs)}")


if __name__ == "__main__":
    main(*sys.argv[1:5])
