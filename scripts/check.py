"""Verify the published fixture manifest without accessing runtime data."""
import hashlib
import json
from pathlib import Path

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
