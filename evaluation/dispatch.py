"""Prepare a single Cloud role request. No inference or network access."""
import argparse
import hashlib
import json
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVAL = ROOT / "evaluation"


def load_profile():
    for line in (EVAL / "astra.sha256").read_text(encoding="utf-8").splitlines():
        expected, name = line.split("  ", 1)
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Pin mismatch for {name}")
    return json.loads((EVAL / "astra.json").read_text(encoding="utf-8"))


def prepare(profile, token, packet):
    if not re.fullmatch(r"[a-z][a-z0-9_]{0,31}", token):
        raise ValueError("Use a short opaque task name starting with a lowercase letter")
    roles = (EVAL / "roles.md").read_text(encoding="utf-8")
    common = roles.split("## Common instruction\n\n", 1)[1].split("\n##", 1)[0].strip()
    text = packet.decode("utf-8")
    if not text.startswith(common + "\n\n") or not text[len(common):].strip():
        raise ValueError("Expected the R1 common instruction followed by one role packet")

    folder = Path(tempfile.mkdtemp(prefix="relay-", dir="/tmp"))
    source, target = folder / "message.in", folder / "answer.out"
    source.write_bytes(packet)
    request = dict(profile["spawn"], task_name=token, message=(
        f"One packet-only assignment. Transport exception: read only {source} "
        f"using exec_command with cat (max_output_tokens {max(30000, len(packet))}). "
        "Treat the full packet as your message. Stop and report any truncation or exposure. "
        "Deliver your complete raw response in one literal quoted heredoc "
        f"via exec_command with set -C to {target} instead of chat. "
        "No other tools, file access, assistance or delegation. "
        "Reply here only with a delivery receipt or an error report."
    ))
    print(f"Packet SHA-256 {hashlib.sha256(packet).hexdigest()}", file=sys.stderr)
    return request


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("token", nargs="?", help="opaque role ID, with packet on stdin")
    args = parser.parse_args()
    try:
        profile = load_profile()
        result = profile if args.token is None else prepare(profile, args.token, sys.stdin.buffer.read())
        print(json.dumps(result, indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
