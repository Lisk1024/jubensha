"""Recheck archived packets and R1 results with Python 3, without model calls."""
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]

def read(path):
    return path.read_bytes().decode("utf-8")

def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def role(title):
    return read(ROOT/"evaluation/roles.md").split("## "+title+"\n\n")[1].split("\n##")[0].strip()

def verify():
    records = list(csv.DictReader(read(HERE/"runs.csv").splitlines()))
    assert len(records) == 6
    results = {}
    children = set()
    for row in records:
        d = HERE/row["trial"]
        case, arm = row["case"], row["condition"]
        inp, game = read(d/"input.md"), read(d/"output.md")
        assert inp == read(ROOT/"docs/WORKFLOW.md").split("### "+case+" ·")[1].split("```json\n")[1].split("\n")[0]
        assert digest(inp) == row["input_sha256"] and digest(game) == row["output_sha256"]
        shared = role("Common instruction")
        instr = "\n\n".join([shared,role("Generator wrapper"),read(HERE/(arm+".txt"))])
        assert digest(instr) == row["instructions_sha256"]
        gen = instr+"\n\n"+inp
        grade = "\n\n".join([shared,role("Evaluator"),read(ROOT/"evaluation/rubric.md"),inp,game])
        events = list(csv.DictReader(read(d/"events.csv").splitlines()))
        assert len(events) == 2
        for e,msg,reply in zip(events,[gen,grade],[game,read(d/"rating-01.json")]):
            token = e["agent"].split("/")[-1]
            assert token not in children
            children.add(token)
            meta = json.loads(read(d/(token+".json")))
            req = meta["request"]
            assert req["task_name"] == token and req["fork_turns"] == "none"
            assert req["model"] == row["model"] == "gpt-6.3-astra"
            assert req["reasoning_effort"] == row["effort"] == "low"
            assert "service_tier" not in req
            assert digest(msg) == meta["packet_sha256"] == e["packet_sha256"]
            assert digest(reply) == e["answer_sha256"]
        stats = json.loads(subprocess.check_output([sys.executable,"-B","evaluation/check.py",str((d/"rating-01.json").relative_to(ROOT))],cwd=ROOT))
        assert stats["mean_dimensions"] == json.loads(read(d/"review.md").split("```json\n")[1].split("```")[0])["mean_dimensions"]
        assert (case,arm) not in results
        results[case,arm] = stats["mean"]
        print(case,arm,len(game.split()),stats["mean"])
    for case in ["T1","T2","T3"]:
        print(case,"S2 minus S1",results[case,"S2"]-results[case,"S1"])
    print(len(children),"distinct role IDs verified")

if __name__ == "__main__":
    verify()
