"""Offline package and assembly checks. No generation or semantic scoring."""
import hashlib
import re
from pathlib import Path

here = Path(__file__).resolve().parent
base = here.parent / "iteration-01"
old = base / "S1/jubensha"
new = here / "S3/jubensha"
bundle = (base / "bundle.md").read_bytes()
paths = re.findall(r"^--- (.+\.md) ---$", bundle.decode(), re.M)
assert len(set(paths)) == len(paths) == 7
for root in (old, new):
    assert {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()} == set(paths)
    entry = (root / "SKILL.md").read_text()
    assert re.findall(r"^\d+\. `([^`]+\.md)`", entry, re.M) == paths[1:]
    assert entry.split("## 2.")[0] == (old / "SKILL.md").read_text().split("## 2.")[0]
    assembled = b"\n\n".join(f"--- {p} ---\n".encode() + (root / p).read_bytes() for p in paths)
    assert assembled == (bundle if root == old else (here / "bundle.md").read_bytes())
    print(root.parent.name, len(assembled), "bytes", len(assembled.decode().split()), "words")
for line in (here / "S3.sha256").read_text().splitlines():
    digest, path = line.split("  ")
    assert hashlib.sha256((here / path).read_bytes()).hexdigest() == digest
print("Package, contract, order and assembly verified")
