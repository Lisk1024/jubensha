# Ablation01 · closed

All attempts and reviews have ended. See the [report](report.md) and [evidence index](evidence.md). Do not resume queues or send supplements. The instructions below document the original workflow.

## Historical live handoff

See [campaign](campaign.md), [scope](approval.md), [three-wave amendment](amendment.md), [503 rule](events.md), [additional incidents](incidents.md) and [schedule](schedule.json). Use `python3 -B evaluation/runs/ablation01/status.py` to check private primary attempts and archived public outputs. PAUSE permanently disables the old serial queue. Before resuming, inspect live operators and any HOLD. Never dispatch an already started generation. Operator names are distinct from the anonymous solver, comparison and grading tokens. No interim selection.

Wave one covers S1, D and S8. Wave two covers S8+D, S7 and without-E. Wave three covers without-D and without-M. Resume existing arms only from unstarted cells. Record missing cells and supplemental attempts separately. A current HOLD blocks new sends. No scores from earlier campaigns can enter the comparison.

Use supplement.py with supplement.sha256 for the combined [timeout extension](timeout-approval.md) and 503 eligibility checks. The earlier recovery.py is superseded. Never run both.
