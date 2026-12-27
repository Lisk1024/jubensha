# Automatic packet delivery

Follow the [runbook](RUNBOOK.md) for preflight and role assignment. For new campaigns replace its dispatch command and single-read transport with the steps here.

```sh
sha256sum -c evaluation/auto.sha256
python3 -B evaluation/dispatch_auto.py
python3 -B evaluation/test_dispatch_auto.py
```

For new campaigns register `R1-Astra-auto` and `auto-v1` at F0. Record both manifest digests and recheck them on resumption. This extends [R1-Astra](../evaluation/astra.md) only for delivery. Keep model settings, role separation, approval, evidence and scoring rules unchanged. Preserve the original helper for earlier campaigns. Keep different profiles separate.

After checking the approved packet, run the following from the repository root with the actual opaque token and private path.

```sh
python3 -B evaluation/dispatch_auto.py a09 < /tmp/approved-packet
```

The [helper](../evaluation/dispatch_auto.py) prints spawn JSON on stdout and a packet digest on stderr. Use the JSON unchanged. Only the coordinator handles the source path. The child receives private temporary paths on the shared machine. Packets through 8,000 UTF-8 bytes use the original single read. Larger packets use numbered pages capped at 8,000 bytes to leave room under the display limit. The helper verifies their concatenated digest against the original before emitting the request. Archive the complete original and launch settings outside the submitted Skill.

The child may read each assigned page once in order, one display call per page, and write one exclusive answer. Stop on missing material, truncation or exposure. Log failures and preserve evidence. Paging does not expand the model context window or guarantee the child read every page. No automatic retries. Run [offline tests](../evaluation/test_dispatch_auto.py) before dispatch.
