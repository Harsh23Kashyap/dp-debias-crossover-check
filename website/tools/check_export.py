"""Check a case record exported from the site against the shipped data.json.

Usage: python3 website/tools/check_export.py <record.json> [data.json]
Accepts the record only if its provenance (package version, data sha256, claim ids) matches the data
and every figure it carries equals the stored value for the named case. Exit 0 accept, 1 reject.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DATA = [os.path.join(HERE, "..", "dist", "data.json"), os.path.join(HERE, "..", "public", "data.json")]
FIELDS = ("crossover", "peak_n", "peak_ratio", "ratio_300")


def digest(data):
    body = {k: v for k, v in data.items() if k != "data_sha256"}
    return hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()


def check(record, data):
    problems = []
    if data.get("data_sha256") != digest(data):
        problems.append("data.json does not match its own sha256")
    if record.get("schema") != 1:
        problems.append("schema is not 1")
    if record.get("package_version") != data["package_version"]:
        problems.append("package_version differs")
    if record.get("data_sha256") != data["data_sha256"]:
        problems.append("data_sha256 differs from the shipped data")
    claim_ids = {c["id"] for c in data["claims"]}
    ids = record.get("claim_ids") or []
    if not ids or not set(ids) <= claim_ids:
        problems.append(f"claim ids {ids} not all in data.json")
    cases = {c["id"]: c for c in data["cases"]}
    for role in ("case", "compared_with"):
        entry = record.get(role)
        if entry is None and role == "compared_with":
            continue
        if not isinstance(entry, dict) or entry.get("id") not in cases:
            problems.append(f"{role} missing or names an unknown case")
            continue
        stored = cases[entry["id"]]
        for f in FIELDS:
            if entry.get(f) != stored[f]:
                problems.append(f"{role} {entry['id']} field {f} is {entry.get(f)!r}, stored {stored[f]!r}")
    paper = record.get("paper")
    if paper != {k: v["value"] for k, v in data["paper"].items()}:
        problems.append("paper reference values differ from data.json")
    return problems


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    record = json.load(open(sys.argv[1]))
    data_path = sys.argv[2] if len(sys.argv) > 2 else next(p for p in DEFAULT_DATA if os.path.exists(p))
    problems = check(record, json.load(open(data_path)))
    for p in problems:
        print("REJECT", p)
    print("export check", "REJECT" if problems else "ACCEPT", record.get("case", {}).get("id"))
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
