"""Sealed extension: crossover n of SD(M_U) vs SD(M_SS) across the pre-stated prior cohort (PROTOCOL.md)."""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PKG, "src"))
sys.path.insert(0, "../../toolkit")
import debias as d
from prt import integrity

EPS1 = EPS2 = M = 0.5
B, L, K = 2.0, 1, 10
N_GRID = list(range(0, 121)) + [150, 200, 250, 300]
COHORT = {f"point_{q}": {q: 1} for q in (1, 2, 3, 5, 10, 20, 50)}
COHORT["uniform_1_10"] = {q: 1 for q in range(1, 11)}
COHORT["uniform_1_1000"] = {q: 1 for q in range(1, 1001)}
FITS = {"exact": B, "appendix_b1": 1.0}


def evaluate(prior, b_fit):
    cbar = d.prior_weight_mean(prior, B, L)
    p = d.fit_extension(cbar, b_fit, L, K)
    rows = {n: (d.sd_mu(n, M, EPS1, EPS2, p, L), d.sd_mss(n, EPS2)) for n in N_GRID}
    ratios = {n: ss / u for n, (u, ss) in rows.items() if n >= 1}
    peak = max(ratios, key=ratios.get)
    bias = {n: float(d.g_moment(p, n, B, L, 1) * n - 1) for n in (1, 13, 100)}
    return {"cbar": float(cbar), "crossover": d.crossover(rows), "peak_n": peak, "peak_ratio": ratios[peak],
            "ratio_300": ratios[300], "rel_bias_g": bias,
            "curve": [{"n": n, "sd_mu": u, "sd_mss": ss} for n, (u, ss) in rows.items()]}


def main(out_dir="results/extension"):
    problems = integrity.check_seal(PKG)
    if problems:
        sys.exit(f"seal check failed: {problems}")
    out = os.path.join(PKG, out_dir)
    if os.path.exists(out):
        sys.exit(f"refusing to overwrite {out}")
    progress = os.path.join(out, "progress.jsonl")
    started = time.time()
    results = {}
    for name, prior in COHORT.items():
        for fit, b_fit in FITS.items():
            r = evaluate(prior, b_fit)
            results[f"{name}/{fit}"] = r
            integrity.append_progress(progress, {"cell": f"{name}/{fit}", "crossover": r["crossover"], "t": round(time.time() - started, 1)})
    exact = [results[f"{n}/exact"]["crossover"] for n in COHORT]
    summary = {"crossover_exact": dict(zip(COHORT, exact)),
               "crossover_range_exact": max(exact) - min(exact),
               "any_exact_within_13pm1": any(abs(c - 13) <= 1 for c in exact),
               "crossover_appendix_b1": {n: results[f"{n}/appendix_b1"]["crossover"] for n in COHORT},
               "seconds": round(time.time() - started, 1)}
    with integrity.open_new(os.path.join(out, "cells.json")) as f:
        json.dump(results, f)
    with integrity.open_new(os.path.join(out, "summary.json")) as f:
        json.dump(summary, f, indent=1)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:])
