"""Write public/data.json from validated results only. Fails if a validation did not pass or its input hash changed."""
import hashlib
import json
import os

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(os.path.dirname(__file__), "..", "public", "data.json")
CELLS = "results/extension-amend-1/cells.json"

PRIOR_LABELS = {
    "point_1": "Point mass at q = 1",
    "point_2": "Point mass at q = 2",
    "point_3": "Point mass at q = 3",
    "point_5": "Point mass at q = 5",
    "point_10": "Point mass at q = 10",
    "point_20": "Point mass at q = 20",
    "point_50": "Point mass at q = 50",
    "uniform_1_10": "Uniform on q = 1 to 10",
    "uniform_1_1000": "Uniform on q = 1 to 1000",
}
FIT_LABELS = {"exact": "Exact fit (b = 2)", "appendix_b1": "Appendix reading (b = 1)"}
# The paper's values as read from Section 5 and Figures 1 to 3; each string must sit in the named claim's display_values.
PAPER = {"crossover": ["13", "C3"], "peak_ratio": ["15", "C5"], "ratio_300": ["1.9", "C5"]}


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def validated_inputs():
    validations = [f for f in os.listdir(os.path.join(PKG, "results")) if f.endswith("-validation.json")]
    assert validations, "no validation results"
    covered = set()
    for name in validations:
        rec = json.load(open(os.path.join(PKG, "results", name)))
        assert rec["passed"] is True, f"{name} did not pass"
        for rel, digest in rec["inputs"].items():
            assert sha256(os.path.join(PKG, rel)) == digest, f"{rel} changed after {name}"
            covered.add(rel)
    assert CELLS in covered, f"{CELLS} is not covered by a passing validation"
    return covered


def build():
    validated_inputs()
    claims = json.load(open(os.path.join(PKG, "claims.json")))["claims"]
    cells = json.load(open(os.path.join(PKG, CELLS)))
    cases = []
    for key, cell in cells.items():
        prior, fit = key.split("/")
        cases.append({
            "id": key,
            "prior": prior,
            "prior_label": PRIOR_LABELS[prior],
            "fit": fit,
            "fit_label": FIT_LABELS[fit],
            "crossover": cell["crossover"],
            "peak_n": cell["peak_n"],
            "peak_ratio": cell["peak_ratio"],
            "ratio_300": cell["ratio_300"],
            "rel_bias_g_1": cell["rel_bias_g"]["1"],
            "rel_bias_g_13": cell["rel_bias_g"]["13"],
            "n": [p["n"] for p in cell["curve"]],
            "sd_mu": [p["sd_mu"] for p in cell["curve"]],
            "sd_mss": [p["sd_mss"] for p in cell["curve"]],
        })
    data = {
        "schema": 1,
        "package_version": "1.0.0",
        "source": {"cells": CELLS, "cells_sha256": sha256(os.path.join(PKG, CELLS))},
        "claims": [{k: c[k] for k in ("id", "text", "label", "display_values")} for c in claims],
        "paper": {k: {"value": v, "claim": c} for k, (v, c) in PAPER.items()},
        "cases": cases,
    }
    return data


def digest(data):
    body = {k: v for k, v in data.items() if k != "data_sha256"}
    return hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()


def main():
    data = build()
    data["data_sha256"] = digest(data)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(data, f, indent=1)
    print("wrote", os.path.relpath(OUT, PKG), len(data["cases"]), "cases")


if __name__ == "__main__":
    main()
