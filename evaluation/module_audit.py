"""Offline S0–S8 inventory and candidate assembly. No dispatch or file writes."""
import argparse
from hashlib import sha256
from pathlib import Path
import runpy
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / "evaluation/runs"
DIR = {n: RUNS / f"iteration-{n:02d}" for n in range(1, 9)}
V = runpy.run_path(str(DIR[7] / "variants.py"))
PATHS = V["PATHS"]
ARMS = ("S1", "S7", "without-E", "without-D", "without-M", "D", "S8", "S8+D")


def digest(data):
    return sha256(data).hexdigest()


def inventory():
    s0 = subprocess.check_output(
        ["git", "show", "a7bc6c3:submission/jubensha/SKILL.md"], cwd=ROOT)
    assert digest(s0) + "  submission/jubensha/SKILL.md" in (
        ROOT / "evaluation/freeze.sha256").read_text().splitlines()
    versions = {}
    for n, folder in DIR.items():
        skill = folder / f"S{n}/jubensha"
        pins = {}
        for row in (folder / f"S{n}.sha256").read_text().splitlines():
            checksum, name = row.split(maxsplit=1)
            path = (ROOT if name.startswith("evaluation/") else folder) / name
            if path.parent == folder:
                assert digest(path.read_bytes()) == checksum
                continue
            pins[str(path.relative_to(skill))] = checksum
        files = {str(p.relative_to(skill)): p.read_bytes()
                 for p in skill.rglob("*") if p.is_file()}
        assert set(files) == set(PATHS) and len(files) == 7
        assert {p: digest(b) for p, b in files.items()} == pins
        versions[n] = files
    return s0, versions


def assemble(versions, arm):
    if arm not in ("S8", "S8+D"):
        return V["bundle"](arm)
    parts = []
    for path in PATHS:
        old, new = versions[1][path], versions[8][path]
        proof = V["component"](path, "D")
        if arm == "S8+D" and old != proof:
            if old == new:
                new = proof
            else:
                # Preserve S8's appended audit. Replace only disjoint S7 steps.
                assert path in V["STEPS"]
                lines = new.splitlines(True)
                for i, (a, b) in enumerate(zip(old.splitlines(True),
                                                proof.splitlines(True), strict=True)):
                    if a != b:
                        assert lines[i] == a
                        lines[i] = b
                new = b"".join(lines)
        parts.append(f"--- {path} ---\n".encode() + new)
    return b"\n\n".join(parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--arm", choices=ARMS)
    args = parser.parse_args()
    s0, versions = inventory()
    bundles = {a: assemble(versions, a) for a in ARMS}
    for n in (1, 7, 8):
        assert bundles[f"S{n}"] == (DIR[n] / "bundle.md").read_bytes()
    assert len(set(bundles.values())) == len(ARMS)
    d, hybrid = bundles["D"], bundles["S8+D"]
    for phrase in (b"Use its activity", b"During the knowledge pass", b"During timeline replay"):
        assert hybrid.count(phrase) == 1 and phrase not in d
    for phrase in (b"Vote separately on findings", b"Remove the distinguishing observation"):
        assert hybrid.count(phrase) == d.count(phrase) == 1
    if args.arm:
        sys.stdout.buffer.write(bundles[args.arm])
        return
    print("S0 source words", len(s0.decode().split()))
    print("Words in archived assembly and changed paths vs reference")
    for n in versions:
        ref = 5 if n == 6 else 1
        archive = DIR[n] / ("assembled.md" if n == 2 else "bundle.md")
        changes = [p for p in PATHS if versions[n][p] != versions[ref][p]]
        print(f"S{n}", len(archive.read_text().split()), f"vs S{ref}", *changes)
    print("Proposed bundles | words | UTF-8 bytes | SHA-256")
    for arm, data in bundles.items():
        print(arm, len(data.decode().split()), len(data), digest(data))


if __name__ == "__main__":
    main()
