# Current handoff

## 2026-12-28 · S1 baseline repeat complete

[Repeat01](../evaluation/runs/repeat01/report.md) covered S1 only on 27B. Six games and 180 scored rows, three independent blind comparisons. Two HTTP 503s recovered once each with user permission. No outstanding retries. Verify with `python3 -B evaluation/runs/repeat01/verify.py`. Keep S1 and stop here. Any multi-arm campaign requires separate scope, fresh concurrent controls, quota check and registration. H1 unseen and P4 paused.

## 2026-12-28 · Pilot07 complete

Keep S1. [S7](../evaluation/runs/iteration-07/report.md) failed [Stage A](../evaluation/runs/pilot07/report.md). Eight normal returns, 240 scored rows and four qualified blind comparisons. [Exceptions](../evaluation/runs/pilot07/events.md) cover quota visibility, two rating format issues and disputed C4 delivery. Verify with `python3 -B evaluation/runs/pilot07/verify.py`. Do not resend any cells.

Stop here. [Stage B](S7_PLAN.md) requires separate approval and registration. The quota visibility exception expired with Stage A. Check both windows before any new generation and stop at or below 20% remaining in either. Keep H1 unseen and P4 paused.

## 2026-12-28 · Pilot05 complete

**Keep S1.** [S5 design](../evaluation/runs/iteration-05/report.md) and [Pilot05 review](../evaluation/runs/pilot05/report.md) are archived. Eight games, 240 accepted rows, four qualified first-seat tests and four comparisons. [Campaign exceptions](../evaluation/runs/pilot05/campaign.md) include a replacement review and syntax transcription. Verify with `python3 -B evaluation/runs/iteration-05/verify.py` and `python3 -B evaluation/runs/pilot05/verify.py`. S5 tied three pairs and gained four points on 35B V4. All games have critical issues.

Stop before further experiments or P4. If another design is approved, first reproduce the 2754 helper alternative and the 3554 missing ignition evidence. Keep V3/V4 for regression only, H1 unseen and S0 recoverable. Preserve the 20% stop threshold in both windows.

## Earlier S4 and Pilot04 publication

**S1 is the official candidate.** Preserve the [S1 package](../evaluation/runs/iteration-01/S1.sha256) and [selection evidence](../evaluation/runs/validation-02/report.md). The user approved publication of S4 and Pilot04 and requested [S5 guidance](S5_PLAN.md). No S5 generation, selection or submission change was requested. The S0 submission path remains available for replay.

[Seven-file S4](../evaluation/runs/iteration-04/report.md) · [Desk checks](../evaluation/runs/iteration-04/desk.md) · [Pilot04 results](../evaluation/runs/pilot04/report.md) · [Campaign history](../evaluation/runs/pilot04/campaign.md)

S4 lost all four pairs. 27B means were 20.5 versus 19.0, 35B means 19.5 versus 17.0, S1 first. Neither version passed the reliability targets. The final 2744 comparison completed after a quota interruption. Keep both S4 V4 blind results qualified because of leakage or uncertain delivery. No provider credentials or raw HTTP responses belong in Git.

### Reproduce from an LF checkout

Run the [runbook](RUNBOOK.md) preflight and then:

```sh
python -B -X utf8 evaluation/runs/iteration-04/verify.py
python -B -X utf8 evaluation/runs/pilot04/verify.py
```

Expect a 12,827-byte S4 bundle, two pages per generator request, eight games, eight 30-row ratings and 16 successful review roles including four solves and four comparisons. No model access needed.

[Project plan](PLAN.md) · [Generalisation](GENERALISATION.md) · [Earlier handoff](https://github.com/Lisk1024/jubensha/blob/3542bc6b057281c5b4b23b8e400891219dfcda13/docs/HANDOFF.md)
