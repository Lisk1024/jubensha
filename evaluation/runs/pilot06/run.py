"""Pilot06. Offline preflight by default. --send 27 or --send 35 runs one stream."""
import argparse
import re
import json
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
EVAL = HERE.parents[1]
sys.path.insert(0, str(EVAL / "portability"))
import replay as r

MODELS = {"27": ("qwen3.6-27b",8192), "35": ("qwen4-35b-a3b",24576)}
ORDER = (("V3","1"),("V3","6"),("V4","6"),("V4","1"))
HOST = "cn-beijing.maas.aliyuncs.com"
DUMP = r.dump

def packets():
    baseline = r.packets()
    original = (HERE.parent/"iteration-01/bundle.md").read_bytes()
    revised = (HERE.parent/"iteration-06/bundle.md").read_bytes()
    if r.sha(revised) != "b90a059aa55d592ce92f32d2f71e8c7e099c61d69868afe8cfd3fd2a8620ed7c":
        raise ValueError("S6 changed")
    alt = {}
    for case,(prompt,grade) in baseline.items():
        pre,post = prompt.split(original)
        alt[case] = (pre+revised+post,grade)
    return {"1":baseline,"6":alt}

def prepare(size,case,arm,pack):
    model,cap = MODELS[size]
    prompt = pack[arm][case][0]
    body = dict(model=model,max_tokens=cap,messages=[dict(role="user",content=prompt.decode())])
    if size == "35":
        body["enable_thinking"] = False
    return DUMP(body)

def manifest(pack):
    return DUMP([dict(trial=size+arm+case[-1],model=MODELS[size][0],case=case,arm="S"+arm,
                      max_tokens=MODELS[size][1],thinking="default" if size=="27" else "disabled",
                      prompt_sha256=r.sha(pack[arm][case][0]),request_sha256=r.sha(prepare(size,case,arm,pack)))
                 for size in MODELS for case,arm in ORDER])

def live(size,pack,env):
    model,cap = MODELS[size]
    env = dict(env,JUBENSHA_MODEL=model,JUBENSHA_MAX_TOKENS=str(cap))
    url,_,_ = r.config(env)
    if not re.fullmatch(r"ws-[a-z0-9]+\."+re.escape(HOST), url.hostname) or url.port not in (None,443) or url.path != "/compatible-mode/v1":
        raise ValueError("Check the approved Beijing API base URL")
    for case,arm in ORDER:
        data = pack[arm]
        batch = "pilot06-"+size+"-"+arm
        trial = r.LOCAL/"runs"/batch/case
        expected = prepare(size,case,arm,pack)
        def serialize(obj):
            if "prompt_sha256" in obj:
                obj = dict(obj,prompt_sha256={k:r.sha(v[0]) for k,v in data.items()},
                           paired_runner=r.sha(Path(__file__).read_bytes()))
            if size=="35" and ("prompt_sha256" in obj or "messages" in obj):
                obj = dict(obj,enable_thinking=False)
            encoded = DUMP(obj)
            if "messages" in obj and encoded!=expected:
                raise ValueError("Request drift")
            return encoded
        if trial.exists() and not (trial/"record.json").is_file():
            raise ValueError("Unverified attempt")
        if not trial.exists():
            r.dump=serialize
            try:
                try:
                    r.send(batch,case,data,env)
                except Exception:
                    log=trial/"record.json"
                    status=json.loads(log.read_bytes()).get("http") if log.exists() else None
                    print("Stopped:",batch,case,"HTTP",status or "unknown","Check key and matching workspace." if status==401 else "Inspect record.json.")
                    raise
            finally:
                r.dump=DUMP
        record=json.loads((trial/"record.json").read_bytes())
        if not (trial/"output.md").is_file():
            print("Stopped:",batch,case,"HTTP",record.get("http","unknown"),"no output. Previous attempts are never resent.")
            raise ValueError("Missing output")
        game=(trial/"output.md").read_bytes()
        if (record.get("status") not in ("review","returned") or record.get("model")!=model
            or record.get("finish_reason") not in ("length","stop")
            or record["request_sha256"]!=r.sha(expected) or (trial/"request.json").read_bytes()!=expected
            or record["output_sha256"]!=r.sha(game) or not game.strip()
            or record["evaluator_sha256"]!=r.sha(data[case][1]+game)):
            raise ValueError("Incomplete or mismatched attempt. Stop for review.")
        print(size,case,arm,record["finish_reason"],record["words"],flush=True)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--send",choices=MODELS)
    args=parser.parse_args()
    pack=packets()
    if manifest(pack)!=(HERE/"requests.json").read_bytes():
        raise ValueError("Manifest changed")
    print("Verified eight request hashes.")
    if args.send:
        try:
            live(args.send,pack,os.environ)
        except Exception as exc:
            raise SystemExit(type(exc).__name__ + ". Check private settings and recorded attempts. No automatic retry.") from None
