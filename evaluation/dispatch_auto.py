"""Prepare a private, size-aware Cloud packet. Never launch a model."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import dispatch

PAGE_BYTES = 8000


def pages(packet):
    """Prefer complete lines, falling back to a UTF-8 character boundary."""
    start = 0
    while len(packet) - start > PAGE_BYTES:
        end = start + PAGE_BYTES
        newline = packet.rfind(b"\n", start + PAGE_BYTES // 2, end)
        if newline >= 0:
            end = newline + 1
        else:
            while packet[end] & 0xC0 == 0x80:
                end -= 1
        yield packet[start:end]
        start = end
    yield packet[start:]


def profile():
    base = dispatch.load_profile()
    for line in (dispatch.EVAL / "auto.sha256").read_text().splitlines():
        digest, name = line.split("  ", 1)
        if hashlib.sha256((dispatch.ROOT / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Pin mismatch for {name}")
    return dict(base, revision="R1-Astra-auto", transport="auto-v1", page_bytes=PAGE_BYTES)


def prepare(settings, token, packet):
    # Reuse the pinned validator, private directory and exact original packet.
    request = dispatch.prepare(settings, token, packet)
    if len(packet) <= PAGE_BYTES:
        return request
    source = Path(request["message"].split("read only ", 1)[1].split(" using ", 1)[0])
    if source.name != "message.in" or source.read_bytes() != packet:
        raise ValueError("Unexpected relay source")
    folder = source.parent
    digest = hashlib.sha256()
    for count, chunk in enumerate(pages(packet), 1):
        path = folder / f"page-{count:04d}"
        with path.open("xb") as stream:
            stream.write(chunk)
        saved = path.read_bytes()
        saved.decode("utf-8")
        digest.update(saved)
    if digest.digest() != hashlib.sha256(packet).digest():
        raise ValueError("Page verification failed")
    print(f"Verified {count} pages", file=sys.stderr)
    request["message"] = (
        f"One packet-only assignment. Read only the {count} numbered files in "
        f"{folder} from page-0001 through page-{count:04d}, in numeric order. "
        "Use a separate functions.exec call for EACH page, once per page. "
        f'First call: text((await tools.exec_command({{cmd:"cat {folder}/page-0001",'
        'max_output_tokens:12000})).output). Repeat with only the page number changed. '
        "Never combine pages in one call. Treat the concatenated text as one message "
        "with no added separators. Read every page before answering. Stop and report "
        "any missing page, read error, truncation or exposure. "
        "Deliver your complete raw response in one literal quoted heredoc "
        f"via exec_command with set -C to {folder}/answer.out instead of chat. "
        "No other tools, file access, assistance or delegation. "
        "Reply here only with a delivery receipt or an error report."
    )
    return request


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("token", nargs="?", help="opaque role ID, with packet on stdin")
    args = parser.parse_args()
    try:
        settings = profile()
        result = settings if args.token is None else prepare(settings, args.token, sys.stdin.buffer.read())
        print(json.dumps(result, indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))
