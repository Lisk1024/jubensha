"""Offline checks only. Run from any directory inside a full LF checkout."""
import difflib
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
EVAL = HERE.parents[1]
sys.path.insert(0, str(EVAL))
sys.path.insert(0, str(EVAL / "portability"))
import dispatch_auto as auto
import replay
import check


def require(ok, note):
    if not ok:
        raise ValueError(note)


def verify():
    base = HERE.parent / "iteration-01"
    old = base / "S1/jubensha"
    new = HERE / "S5/jubensha"
    before = (base / "bundle.md").read_bytes()
    names = re.findall(r"^--- (.+\.md) ---$", before.decode(), re.M)
    require(len(set(names)) == len(names) == 7, "S1 package")
    for folder, version in [(base, "S1"), (HERE, "S5")]:
        expected = {version + "/jubensha/" + name for name in names} | {"bundle.md"}
        for row in (folder / (version + ".sha256")).read_text(encoding="utf8").splitlines():
            digest, path = row.split("  ")
            expected.remove(path)
            require(replay.sha((folder / path).read_bytes()) == digest, path)
        require(not expected, "Incomplete manifest")
        package = folder / version / "jubensha"
        require({f.relative_to(package).as_posix() for f in package.rglob("*") if f.is_file()} == set(names), "Files")
        entry = (package / "SKILL.md").read_bytes()
        require(re.findall(r"^\d+\. `([^`]+\.md)`", entry.decode(), re.M) == names[1:], "Order")
        require(entry.partition(b"## 2.")[0] == (old / "SKILL.md").read_bytes().partition(b"## 2.")[0], "Contract")
        require(re.findall(r"^### ([A-E])\.", entry.decode(), re.M) == list("ABCDE"), "Output sections")
        data = b"\n\n".join(f"--- {p} ---\n".encode() + (package / p).read_bytes() for p in names)
        require(data == (folder / "bundle.md").read_bytes(), "Assembly")
        print(version, len(data), "bytes", len(data.decode().split()), "whitespace words")
    delta = b"".join(line for p in sorted(names) for line in difflib.diff_bytes(
        difflib.unified_diff, (old/p).read_bytes().splitlines(True), (new/p).read_bytes().splitlines(True),
        ("S1/jubensha/"+p).encode(), ("S5/jubensha/"+p).encode(), n=0))
    require(delta == (HERE / "changes.diff").read_bytes(), "S1 diff")
    profile = auto.profile()
    require(profile["revision"] == "R1-Astra-auto" and profile["spawn"] == dict(
        model="gpt-6.3-astra", reasoning_effort="low", fork_turns="none"), "Delivery profile")
    for case, (original, evaluator) in replay.packets().items():
        inp = (HERE.parent/"validation-02"/case/"input.md").read_bytes()
        check.check_input(inp)
        prefix, suffix = original.split(before)
        require(suffix == b"\n\n"+inp and evaluator.endswith(suffix+b"\n\n"), case)
        packet = prefix + data + suffix
        pages = list(auto.pages(packet))
        require(b"".join(pages) == packet and all(p.decode() and len(p) <= profile["page_bytes"] for p in pages), case)
        require(packet.replace(data, before) == original, "Only Skill may vary")
        print(case, len(pages), "pages. S5 prompt SHA-256", replay.sha(packet))
    print("Offline package and prompt checks passed")


if __name__ == "__main__":
    verify()
