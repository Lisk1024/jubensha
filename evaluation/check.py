"""Offline checks for the evaluation coordinator. No model calls or file writes."""

import json
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WEIGHTS = (5, 5, 7, 5, 5, 3)
GROUPS = {f"B{i}": n for i, n in enumerate(WEIGHTS, 1)}
IDS = [f"{group}.{j}" for group, n in GROUPS.items() for j in range(1, n + 1)]
THEMES = {"The Classroom at the End of the Corridor", "Candle", "Double"}
TYPES = set("theme constraint omission contradiction knowledge access inference "
            "ambiguity agency adjudication narrative".split())


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate JSON key")
    return obj


def check_input(data):
    req = json.loads(data, object_pairs_hook=unique)
    require(isinstance(req, dict), "expected an input object")
    required = {"theme_items", "players"}
    require(required <= req.keys() <= required | {"setting", "tone", "premise"},
            "unexpected or missing keys")
    themes = req["theme_items"]
    require(isinstance(themes, list) and len(themes) == 3
            and all(isinstance(t, str) for t in themes)
            and {t.strip() for t in themes} == THEMES, "invalid Set 11 items")
    require(type(req["players"]) is int and req["players"] in (4, 5, 6), "invalid count")
    for key in req.keys() - required:
        require(isinstance(req[key], str) and req[key].strip(), f"invalid {key}")
    return req


def preflight():
    cases = (ROOT.parent / "docs/WORKFLOW.md").read_text(encoding="utf-8")
    blocks = re.findall(r"^### ([TV]\d+) .*?^```json\n(.*?)\n```", cases, re.M | re.S)
    require([k for k, _ in blocks] == ["T1", "T2", "T3", "V1", "V2"], "case list")
    requests = [check_input(data) for _, data in blocks]
    require([r["players"] for r in requests] == [4, 5, 6, 5, 6], "case counts")
    rubric = (ROOT / "rubric.md").read_text(encoding="utf-8")
    require(re.findall(r"^\| (B\d+\.\d+) \|", rubric, re.M) == IDS, "rubric IDs")
    require(sum(WEIGHTS) == 30, "rubric total")
    return {"valid_input_structures": len(blocks), "rubric_maxima": GROUPS}


def read_rating(path):
    rows = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    require(isinstance(rows, list) and len(rows) == 30, f"{path}: expected 30 rows")
    scores = {}
    for key, row in zip(IDS, rows):
        label = f"{path}: {key}"
        require(isinstance(row, dict) and set(row) == {
            "id", "score", "max", "evidence", "reason", "failure_type", "severity"
        }, label + " fields")
        require(row["id"] == key, label + " missing or out of order")
        score = row["score"]
        require(type(score) is int and score in (0, 1)
                and type(row["max"]) is int and row["max"] == 1, label + " points")
        evidence = row["evidence"]
        require(isinstance(evidence, list) and evidence
                and all(isinstance(v, str) and v.strip() for v in evidence), label + " evidence")
        require(isinstance(row["reason"], str) and row["reason"].strip(), label + " reason")
        kind, level = row["failure_type"], row["severity"]
        if score:
            require(kind == level == "none", label + " pass labels")
        else:
            require(isinstance(kind, str) and kind in TYPES
                    and level in ("minor", "major", "critical"), label + " failure labels")
        scores[key] = score
    return scores


def summarize(paths):
    require(len(set(p.resolve() for p in paths)) == len(paths), "duplicate rating path")
    reviews = [read_rating(p) for p in paths]
    totals = [sum(r.values()) for r in reviews]
    dimensions = {g: [sum(r[k] for k in IDS if k.startswith(g + ".")) for r in reviews]
                  for g in GROUPS}
    return {"ratings": [str(p) for p in paths], "dimensions": dimensions,
            "mean_dimensions": {g: statistics.mean(v) for g, v in dimensions.items()},
            "totals": totals, "mean": statistics.mean(totals),
            "sample_sd": statistics.stdev(totals) if len(totals) > 1 else None,
            "disputed": [k for k in IDS if len({r[k] for r in reviews}) > 1]}


if __name__ == "__main__":
    try:
        result = preflight()
        if sys.argv[1:2] == ["--input"]:
            require(len(sys.argv) == 3, "expected --input FILE")
            check_input(Path(sys.argv[2]).read_text(encoding="utf-8"))
            result["additional_input_structure"] = "valid"
        elif sys.argv[1:]:
            result.update(summarize([Path(arg) for arg in sys.argv[1:]]))
        print(json.dumps(result, indent=2))
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
