"""Development-slice baseline: Section 5 curves under the baseline prior (uniform on 1..300)."""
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
DEV_N = list(range(0, 61)) + [80, 115, 150, 200, 250, 300]


def main(out_dir):
    out = os.path.join(PKG, out_dir)
    started = time.time()
    cbar = d.prior_weight_mean({q: 1 for q in range(1, 301)}, B, L)
    p = d.fit_extension(cbar, B, L, K)
    rows = {}
    with integrity.open_new(os.path.join(out, "curve.jsonl")) as f:
        for n in DEV_N:
            u, ss = d.sd_mu(n, M, EPS1, EPS2, p, L), d.sd_mss(n, EPS2)
            rows[n] = (u, ss)
            f.write(json.dumps({"n": n, "sd_mu": u, "sd_mss": ss, "ratio": ss / u}) + "\n")
    ratios = {n: ss / u for n, (u, ss) in rows.items() if n >= 1}
    peak_n = max(ratios, key=ratios.get)
    summary = {
        "cbar": float(cbar), "coefficients": [float(c) for c in p],
        "crossover": d.crossover(rows), "peak_n": peak_n, "peak_ratio": ratios[peak_n],
        "ratio_115_200_300": [ratios[n] for n in (115, 200, 300)],
        "sd_n0": {"mu": rows[0][0], "mss": rows[0][1]},
        "both_over_1_through": max(n for n in rows if all(min(rows[j]) > 1 for j in rows if j <= n)),
        "seconds": round(time.time() - started, 2),
    }
    with integrity.open_new(os.path.join(out, "summary.json")) as f:
        json.dump(summary, f, indent=1)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "results/baseline")
