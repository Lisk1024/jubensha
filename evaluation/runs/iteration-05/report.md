# S5 design review · 2026-12-28

**S1 stays selected.** This archive contains a candidate and offline controls. No S5 game, model grade, blind result or release decision exists.

[Failure worksheet](worksheet.md) · [S5 entry](S5/jubensha/SKILL.md) · [Changes from S1](changes.diff) · [Manifest](S5.sha256) · [Assembly](bundle.md)

## What changed

Base [S1](../iteration-01/S1.sha256) at 0cc3e8a, reviewed against repository 7b80bf9. [Pilot04](../pilot04/report.md) exposed a gap between what the key assumes and what players actually receive. In 2743 even reading every printed card leaves Hale possible. A better looking evidence table cannot close that gap.

1. Draft literal handouts before the key. For each required claim, quote the distinguishing words, identify the guaranteed audience and timing and state why a rival fails. Remove all optional disclosures together on every binding route.
2. Trace possession through actual use. Challenge intent separately. Remove the distinguishing observation to detect circular proof. Keep the question depth intact.
3. Audit travel, original versus edited records, opening goals and suggested questions. Keep undiscovered facts in the DM guide.
4. Collect every Q separately from the outcome. A majority of all seats determines agreement. A wrong majority remains wrong. No majority leaves a finding unresolved and sends the action to the named fallback.

The timeline, character and narrative files remain byte-identical. No case-specific examples, code or evaluation files enter the seven-file Skill. The input contract and A–E sections are unchanged.

## Offline evidence

Run from the repository root with LF files.

    python3 -B evaluation/runs/iteration-05/verify.py
    python3 -B evaluation/runs/iteration-05/check_rulings.py

The verifier adapts [iteration 04](../iteration-04/verify.py). Both manifests, file order, assembly, exact diff and unchanged request wrappers passed. S1 was 13,423 bytes and S5 14,711 bytes. Both S5 regression requests fit two transport pages. The extra 201 whitespace words may affect output length or adherence.

The reference tally examined 256 four-seat, 1,024 five-seat and 4,096 six-seat profiles for three choices and abstention. In a six-seat desk example, four correct accounts and two errors establish the finding. Four identical errors establish a wrong finding. A 3–2–1 action split, 3–3 tie or six blanks reaches Hold. Four votes for Release reach Release even with a wrong finding. For a sample goal of personally answering correctly, A A A A B blank produces four successes and two failures under either ending. This arithmetic cannot establish that future games collect all fields or score all private goals.

## Next decision

Before an approved pilot, register both provider configurations and delivery settings separately under the [S5 plan](../../../docs/S5_PLAN.md). Compare S1 and S5 on V3/V4 for regression only. Record unanswered claims, alternative solutions, transitions, spoilers, question depth and length alongside B3/B4. No evidence yet meets a promotion gate. Keep H1 untouched.
