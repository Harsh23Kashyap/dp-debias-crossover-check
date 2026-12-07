"""Compare every field in dist/data.json back to claims.json and results/. Exit 1 on any difference."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import project_data  # noqa: E402

DIST = os.path.join(os.path.dirname(__file__), "..", "dist", "data.json")


def main():
    shipped = json.load(open(DIST))
    expected = project_data.build()
    problems = []
    if shipped.get("data_sha256") != project_data.digest(shipped):
        problems.append("data_sha256 does not match the shipped body")
    for key in expected:
        if shipped.get(key) != expected[key]:
            problems.append(f"field {key} differs from claims.json or results/")
    if set(shipped) - set(expected) - {"data_sha256"}:
        problems.append(f"unexpected fields {sorted(set(shipped) - set(expected) - {'data_sha256'})}")
    claims = {c["id"]: c for c in shipped["claims"]}
    for name, ref in shipped["paper"].items():
        if ref["value"] not in claims[ref["claim"]]["display_values"]:
            problems.append(f"paper {name} value {ref['value']} not in {ref['claim']} display_values")
    if len(shipped["cases"]) != 18:
        problems.append(f"{len(shipped['cases'])} cases, expected 18")
    for p in problems:
        print("FAIL", p)
    print("projection check", "FAIL" if problems else "PASS", f"({len(shipped['cases'])} cases, {len(shipped['claims'])} claims)")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
