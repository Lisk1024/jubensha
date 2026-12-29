"""Offline S8 package and report checks. No generation or file changes."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

from check import check_input

E = Path(__file__).resolve().parent
S = E.parent / "submission"
ARCHIVE = E / "runs/iteration-08"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify(preflight):
    skill = S / "jubensha"
    report = (S / "report.md").read_text(encoding="utf-8")
    request = (S / "final/input.md").read_bytes()
    check_input(request.decode())
    require(re.findall(r"^## Q(\d+)\.", report, re.M) == list("1234567"), "Q1–Q7 order")
    q7 = report.split("## Q7.")[1]
    example = q7.split("```json\n")[1].split("```")[0].encode()
    require(request == example, "Q7 and final request differ")
    theme = "Selected Theme Set: 11 — " + " / ".join(json.loads(request)["theme_items"])
    require(re.search(r"^## Q3\..*\n\n" + re.escape(theme) + "$", report, re.M), "Q3 theme")
    examples = re.findall(r"```json\n(.*?)\n```", report, re.S)
    require(len(examples) == 4, "Expected three development inputs and one usage example")
    for value, trial in zip(examples[:3], ("q37", "w19", "f63")):
        saved = E / "runs/iteration-02-paired" / trial / "input.md"
        require(json.loads(value) == json.loads(saved.read_bytes()), trial)
    entry = (skill / "SKILL.md").read_text(encoding="utf-8")
    names = ["SKILL.md"] + re.findall(r"^\d+\. `([^`]+\.md)`", entry, re.M)
    require(len(set(names)) == len(names) == 7, "S8 resource count")
    require([Path(n).name for n in names] == re.findall(r"^ +([\w-]+\.md)$", q7, re.M), "Q7 reading order")
    bundle = b"\n\n".join(f"--- {n} ---\n".encode() + (skill/n).read_bytes() for n in names)
    require(bundle == (ARCHIVE / "bundle.md").read_bytes(), "S8 assembly mismatch")
    for line in (ARCHIVE / "S8.sha256").read_text().splitlines():
        digest, name = line.split("  ")
        data = bundle if name == "bundle.md" else (S / name.removeprefix("S8/")).read_bytes()
        require(sha256(data).hexdigest() == digest, name)
    files = {S / "report.md", S / "final/input.md"} | {skill / n for n in names}
    if not preflight:
        game = S / "final/output.md"
        require(game.is_file() and game.read_bytes().strip(), "Missing generated game")
        files.add(game)
    paths = list(S.rglob("*"))
    require(not any(x.is_symlink() for x in paths), "Unexpected symlink")
    require({x for x in paths if x.is_file()} == files, "Unexpected submission contents")
    print("S8 package, report and inputs verified.", len(files), "files.", len(report.split()), "report words.")
    print("Preflight only. Game outstanding." if preflight else "Game present. Check provenance and play separately.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--preflight", action="store_true", help="Expect only the report, Skill and input")
    verify(parser.parse_args().preflight)
