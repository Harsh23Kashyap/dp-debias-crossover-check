"""Independent validator for the sealed extension outputs.

Reads only raw outputs (cells.json, summary.json, progress.jsonl, the run receipt) and the rules in PROTOCOL.md.
Recomputes every crossover, the primary endpoint (crossover range under the exact fit), the 12 to 14 secondary
decision, peak ratio and location, ratio at n = 300 and the mechanism check, then runs planted corruptions.

Usage: python3 -B validate/validate_extension.py [run_dir] [out_json]
"""
import copy
import gzip
import hashlib
import json
import math
import os
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Fixed by PROTOCOL.md (Data, Evaluation cohort, Methods); restated here, not imported.
N_GRID = list(range(0, 121)) + [150, 200, 250, 300]
PRIORS = ["point_1", "point_2", "point_3", "point_5", "point_10", "point_20", "point_50",
          "uniform_1_10", "uniform_1_1000"]
FITS = ["exact", "appendix_b1"]
MECH_TOL = 1e-9
SMOOTH_TOL = 0.1  # observed maximum on the sealed run is 0.047
LARGE_N_RATIO = 6 / math.sqrt(10)  # hand limit of SD(M_SS)/SD(M_U), reading notes


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def crossover(curve):
    """First n >= 1 from which SD(M_U) <= SD(M_SS) holds at every later grid value (PROTOCOL.md primary endpoint)."""
    pts = [(r["n"], r["sd_mu"], r["sd_mss"]) for r in curve if r["n"] >= 1]
    first = None
    for n, u, ss in pts:
        if u <= ss:
            if first is None:
                first = n
        else:
            first = None
    return first


def check(cells, summary, progress):
    out = []

    def add(name, ok, detail=""):
        out.append({"name": name, "ok": bool(ok), "detail": detail})

    want = {f"{p}/{f}" for p in PRIORS for f in FITS}
    add("cell membership is the 9 x 2 protocol cohort", set(cells) == want,
        f"{len(set(cells) & want)} of {len(want)} expected, {len(set(cells) - want)} extra")
    if set(cells) != want:
        return out, {}
    for key, c in cells.items():
        ns = [r["n"] for r in c["curve"]]
        if ns != N_GRID:
            add(f"{key}: n grid in protocol order", False, f"{len(ns)} points")
        bad = [r["n"] for r in c["curve"] if not (math.isfinite(r["sd_mu"]) and math.isfinite(r["sd_mss"])
                                                  and r["sd_mu"] > 0 and r["sd_mss"] > 0)]
        if bad:
            add(f"{key}: SDs finite and positive", False, f"bad at n = {bad[:5]}")
    # Sanity rules for a variance of a smooth estimator in n; they catch single-value edits that leave crossovers unchanged.
    dec = [k for k, c in cells.items() if not all(a["sd_mu"] > b["sd_mu"] for a, b in zip(c["curve"], c["curve"][1:]))]
    add("SD(M_U) strictly decreasing in n in every cell", not dec, f"{len(cells) - len(dec)} of {len(cells)} cells")
    rough = []
    for k, c in cells.items():
        lg = [math.log(r["sd_mu"]) for r in c["curve"][:121] if r["sd_mu"] > 0]
        if len(lg) == 121 and max(abs(lg[i + 1] - 2 * lg[i] + lg[i - 1]) for i in range(1, 120)) >= SMOOTH_TOL:
            rough.append(k)
    add(f"log SD(M_U) second difference below {SMOOTH_TOL} on n = 0 to 120", not rough, f"{len(cells) - len(rough)} of {len(cells)} cells")
    add("every cell has the 125-point protocol grid in order", all([r["n"] for r in c["curve"]] == N_GRID for c in cells.values()),
        f"{len(N_GRID)} points per cell")

    ref = cells["point_1/exact"]["curve"]
    same_mss = all(r["sd_mss"] == s["sd_mss"] for c in cells.values() for r, s in zip(c["curve"], ref))
    add("control SD(M_SS) identical in all 18 cells (does not depend on mu)", same_mss)
    mono = all(a["sd_mss"] > b["sd_mss"] for a, b in zip(ref, ref[1:]))
    add("SD(M_SS) strictly decreasing in n", mono)

    rec = {"crossover_exact": {}, "crossover_appendix_b1": {}}
    for key, c in cells.items():
        x = crossover(c["curve"])
        add(f"{key}: stored crossover equals recomputed", x == c["crossover"], f"stored {c['crossover']}, recomputed {x}")
        ratios = {r["n"]: r["sd_mss"] / r["sd_mu"] for r in c["curve"] if r["n"] >= 1}
        pk = max(ratios, key=ratios.get)
        add(f"{key}: peak n and ratio recomputed", pk == c["peak_n"] and abs(ratios[pk] - c["peak_ratio"]) <= 1e-12 * ratios[pk],
            f"stored {c['peak_n']}/{c['peak_ratio']:.6g}, recomputed {pk}/{ratios[pk]:.6g}")
        add(f"{key}: ratio at n = 300 recomputed", abs(ratios[300] - c["ratio_300"]) <= 1e-12 * ratios[300],
            f"{ratios[300]:.10g}")
        prior, fit = key.split("/")
        rec[f"crossover_{fit}"][prior] = x
        if fit == "exact":
            worst = max(abs(v) for v in c["rel_bias_g"].values())
            add(f"{key}: mechanism check |E[g] n - 1| < 1e-9 at n = 1, 13, 100",
                set(c["rel_bias_g"]) == {"1", "13", "100"} and worst < MECH_TOL, f"max {worst:.3g}")

    exact = [rec["crossover_exact"][p] for p in PRIORS]
    rec["primary_endpoint"] = max(exact) - min(exact)
    rec["any_exact_in_12_to_14"] = any(12 <= v <= 14 for v in exact)
    rec["any_appendix_b1_in_12_to_14"] = any(12 <= rec["crossover_appendix_b1"][p] <= 14 for p in PRIORS)
    r = rec["primary_endpoint"]
    rec["protocol_label"] = "tie" if r <= 1 else ("inconclusive" if r == 2 else "supports hypothesis")

    add("summary crossover_exact matches recomputed", summary.get("crossover_exact") == rec["crossover_exact"])
    add("summary crossover_appendix_b1 matches recomputed", summary.get("crossover_appendix_b1") == rec["crossover_appendix_b1"])
    add("summary crossover_range_exact matches recomputed primary endpoint", summary.get("crossover_range_exact") == r, f"{r}")
    add("summary any_exact_within_13pm1 matches recomputed", summary.get("any_exact_within_13pm1") == rec["any_exact_in_12_to_14"])
    prog = {p["cell"]: p["crossover"] for p in progress}
    add("progress.jsonl has 18 lines, one per cell, crossovers equal to cells.json",
        len(progress) == 18 and prog == {k: c["crossover"] for k, c in cells.items()}, f"{len(progress)} lines")
    big = [cells[f"{p}/{f}"]["ratio_300"] for p in PRIORS for f in FITS]
    add("ratio at n = 300 within 0.01 of 6/sqrt(10)", all(abs(v - LARGE_N_RATIO) < 0.01 for v in big),
        f"min {min(big):.4f}, max {max(big):.4f}, limit {LARGE_N_RATIO:.4f}")
    return out, rec


def corruptions(cells, summary, progress):
    """Each planted corruption must make at least one check fail."""
    tests = []

    def run(name, mut):
        c, s, p = copy.deepcopy(cells), copy.deepcopy(summary), copy.deepcopy(progress)
        mut(c, s, p)
        res, _ = check(c, s, p)
        tests.append({"name": name, "rejected": not all(x["ok"] for x in res)})

    def reorder(c, s, p):
        cur = c["point_3/exact"]["curve"]
        cur[10], cur[11] = cur[11], cur[10]

    def score(c, s, p):
        c["point_5/exact"]["curve"][3]["sd_mu"] = 1.0  # n = 3 now below SD(M_SS)

    def score_small(c, s, p):
        c["uniform_1_10/exact"]["curve"][40]["sd_mu"] *= 1.5

    def drop(c, s, p):
        del c["point_50/appendix_b1"]

    def add_cell(c, s, p):
        c["point_7/exact"] = copy.deepcopy(c["point_5/exact"])

    def flip(c, s, p):
        c["point_10/exact"], c["point_10/appendix_b1"] = c["point_10/appendix_b1"], c["point_10/exact"]

    def summary_edit(c, s, p):
        s["crossover_range_exact"] = 3

    def mss_change(c, s, p):
        c["point_2/exact"]["curve"][60]["sd_mss"] *= 1.0001

    def stored_crossover(c, s, p):
        c["point_20/exact"]["crossover"] = 13

    run("reorder two n rows in one curve", reorder)
    run("score change: SD(M_U) at n = 3 set to 1.0", score)
    run("score change: SD(M_U) at n = 40 times 1.5", score_small)
    run("membership change: drop one cell", drop)
    run("membership change: add an unregistered prior", add_cell)
    run("label flip: swap exact and appendix_b1 for point_10", flip)
    run("summary primary endpoint changed to 3", summary_edit)
    run("control SD(M_SS) changed in one cell", mss_change)
    run("stored crossover changed to 13", stored_crossover)
    return tests


def main(run_dir="results/extension-amend-1", out_json="results/extension-validation.json"):
    rd = os.path.join(PKG, run_dir)
    files = {n: os.path.join(rd, n) for n in ("cells.json", "summary.json", "progress.jsonl")}
    cells = json.load(open(files["cells.json"]))
    summary = json.load(open(files["summary.json"]))
    progress = [json.loads(x) for x in open(files["progress.jsonl"]) if x.strip()]
    checks, rec = check(cells, summary, progress)

    receipt = os.path.join(PKG, run_dir + "-receipts", "extension-run.json.gz")
    inputs = {os.path.relpath(p, PKG): sha256(p) for p in files.values()}
    if os.path.exists(receipt):
        r = json.load(gzip.open(receipt))
        inputs[os.path.relpath(receipt, PKG)] = sha256(receipt)
        checks.append({"name": "receipt stdout equals summary.json", "ok": json.loads(r["stdout"]) == summary,
                       "detail": f"returncode {r['returncode']}"})
        freeze = json.load(open(os.path.join(PKG, "results/freeze.json")))["files"]
        rh = {os.path.relpath(k, PKG): v for k, v in r["input_sha256"].items()}
        sealed = [k for k in ("scripts/run_extension.py", "src/debias.py", "PROTOCOL.md") if rh.get(k) == freeze.get(k)]
        checks.append({"name": "receipt input hashes equal the seal for runner, src and protocol",
                       "ok": len(sealed) == 3, "detail": f"{len(sealed)} of 3"})
    tests = corruptions(cells, summary, progress)
    result = {"validator": "validate/validate_extension.py", "inputs": inputs,
              "passed": all(c["ok"] for c in checks) and all(t["rejected"] for t in tests),
              "checks": checks, "corruption_tests": tests, "recomputed": rec}
    if out_json:
        path = os.path.join(PKG, out_json)
        if os.path.exists(path):
            sys.exit(f"refusing to overwrite {path}")
        with open(path, "w") as f:
            json.dump(result, f, indent=1)
    failed = [c["name"] for c in checks if not c["ok"]]
    print(json.dumps({"passed": result["passed"], "checks": len(checks), "failed": failed,
                      "corruptions_rejected": sum(t["rejected"] for t in tests), "corruptions": len(tests),
                      "primary_endpoint": rec.get("primary_endpoint")}, indent=1))
    return result


if __name__ == "__main__":
    main(*sys.argv[1:])
