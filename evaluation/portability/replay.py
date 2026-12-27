"""Supplementary S1 portability test. No network unless --send is specified."""
import argparse
import hashlib
import http.client
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import getproxies, proxy_bypass

HERE = Path(__file__).resolve().parent
LOCAL = HERE / "local"
EVAL = HERE.parent
# Original generation events in validation-02/b75 and r31 at 197f005.
PINS = {
    "V3": "55f35f9bf63903458b81e95eecf4d3be1cad4409592107b635ede4d0b49c0ace",
    "V4": "64ecdc5aeeee0e5ea1b50e5b04feae74ed216605090d21b6cd929128dcb6ef11",
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def dump(obj):
    return (json.dumps(obj, indent=2, ensure_ascii=False) + "\n").encode()


def now():
    return datetime.now(timezone.utc).isoformat()


def role(name):
    return (EVAL / "roles.md").read_bytes().split(
        b"## " + name + b"\n\n")[1].split(b"\n##")[0].strip()


def packets():
    common = role(b"Common instruction")
    wrapper = role(b"Generator wrapper")
    bundle = (EVAL / "runs/iteration-01/bundle.md").read_bytes()
    rubric = (EVAL / "rubric.md").read_bytes()
    if sha(rubric) != "baf23a574fb7e83fe652fc4a2be357b6b714841259443188e2a864fea6b0bd48":
        raise ValueError("R1 rubric changed")
    result = {}
    for case, pin in PINS.items():
        request = (EVAL / "runs/validation-02" / case / "input.md").read_bytes()
        prompt = b"\n\n".join([common, wrapper, bundle, request])
        if sha(prompt) != pin:
            raise ValueError(f"{case} generation packet changed. Check LF checkout.")
        grade = b"\n\n".join([common, role(b"Evaluator"), rubric, request, b""])
        result[case] = (prompt, grade)
    return result


def config(env):
    base = env.get("JUBENSHA_BASE_URL", "").rstrip("/")
    model = env.get("JUBENSHA_MODEL", "").strip()
    key = env.get("JUBENSHA_API_KEY", "").strip()
    url = urlsplit(base)
    if (url.scheme != "https" or not url.hostname or url.username is not None
            or url.query or url.fragment or url.path.endswith("/chat/completions")
            or not model or not key or key in base or key in model):
        raise ValueError("Check HTTPS base URL, model and API key variables")
    cap = int(env.get("JUBENSHA_MAX_TOKENS", "8192"))
    if cap < 1:
        raise ValueError("Invalid token cap")
    return url, key, {"base": base, "model": model, "max_tokens": cap,
                      "prompt_sha256": PINS, "runner_sha256": sha(Path(__file__).read_bytes())}


def connection(url):
    proxy = getproxies().get("https")
    if not proxy or proxy_bypass(url.hostname):
        return http.client.HTTPSConnection(url.hostname, url.port, timeout=300)
    target = urlsplit(proxy)
    if target.scheme != "http" or not target.hostname or target.username is not None:
        raise ValueError("Expected an HTTP CONNECT proxy without credentials")
    conn = http.client.HTTPSConnection(target.hostname, target.port or 80, timeout=300)
    conn.set_tunnel(url.hostname, url.port or 443)
    return conn


def send(batch, case, data, env):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", batch):
        raise ValueError("Use a short alphanumeric batch ID")
    url, key, settings = config(env)
    folder = LOCAL / "runs" / batch
    folder.mkdir(parents=True, exist_ok=True)
    manifest = folder / "settings.json"
    if not manifest.exists():
        with manifest.open("xb") as f:
            f.write(dump(settings))
    if manifest.read_bytes() != dump(settings):
        raise ValueError("Batch settings changed")
    trial = folder / case
    if trial.exists():
        raise ValueError("Attempt already recorded. No retry.")
    trial.mkdir()
    prompt, grade = data[case]
    body = dump({"model": settings["model"], "max_tokens": settings["max_tokens"],
                 "messages": [{"role": "user", "content": prompt.decode()}]})
    (trial / "request.json").write_bytes(body)
    record = {"started": now(), "request_sha256": sha(body), "status": "incomplete"}
    log = trial / "record.json"
    log.write_bytes(dump(record))
    conn = connection(url)
    try:
        conn.request("POST", url.path + "/chat/completions", body,
                     {"Authorization": "Bearer " + key, "Content-Type": "application/json"})
        response = conn.getresponse()
        record["http"] = response.status
        if response.status != 200:
            raise ValueError("Provider returned HTTP " + str(response.status))
        raw = response.read()
        if key.encode() in raw:
            raise ValueError("Provider echoed credential. Response discarded.")
        (trial / "response.json").write_bytes(raw)
        record["response_sha256"] = sha(raw)
        obj = json.loads(raw)
        choice = obj["choices"][0]
        reason = choice.get("finish_reason")
        record.update(model=obj.get("model"), usage=obj.get("usage"), finish_reason=reason)
        text = choice["message"]["content"]
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Missing game text")
        game = text.encode()
        (trial / "output.md").write_bytes(game)
        (trial / "evaluator.md").write_bytes(grade + game)
        record.update(output_sha256=sha(game), evaluator_sha256=sha(grade + game),
                      words=len(text.split()), status="returned" if reason == "stop" else "review")
        print(case, record["status"], record["words"], "words", trial)
    finally:
        conn.close()
        record["ended"] = now()
        log.write_bytes(dump(record))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--send", choices=PINS)
    parser.add_argument("--batch")
    args = parser.parse_args()
    if bool(args.send) != bool(args.batch):
        parser.error("--send and --batch must be supplied together")
    data = packets()
    if args.send:
        send(args.batch, args.send, data, os.environ)
    else:
        preview = LOCAL / "preview"
        preview.mkdir(parents=True, exist_ok=True)
        for case, (prompt, _) in data.items():
            (preview / (case + ".md")).write_bytes(prompt)
            print(case, len(prompt), "bytes", sha(prompt))
        print("Offline preview only", preview)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        # Provider errors and invalid URL exceptions may include secrets.
        raise SystemExit(f"{type(exc).__name__}. Check frozen files, configuration and local "
                         "batch records. No automatic retries.") from None
