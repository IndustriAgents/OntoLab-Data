"""Verify the published fixture manifest and optionally compare an explicit replay."""
import argparse
import hashlib
import json
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--routes", type=Path, help="Check an AI question-bank results.jsonl")
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
for entry in (root / "metadata/SHA256SUMS").read_text().splitlines():
    expected, name = entry.split(maxsplit=1)
    path = (root / name).resolve()
    if not path.is_relative_to(root) or path.is_relative_to(root / "local"):
        raise ValueError("Invalid fixture path")
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(name)
    if path.suffix == ".json":
        json.loads(data)
    if path.suffix == ".jsonl":
        for line in data.splitlines():
            json.loads(line)
print("Fixture integrity checks passed.")

if args.routes:
    cases = json.loads((root / "benchmarks/decision-making/routes.json").read_text())
    expected = [{"name": case["name"], "action": case["expected"]} for case in cases]
    actual = [json.loads(line) for line in args.routes.read_text().splitlines()]
    if actual != expected:
        parser.error("Routing results differ from the published cases or their order")
    print(f"Verified {len(expected)} routing decisions.")
