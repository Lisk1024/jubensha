# Current handoff

## 2027-01-01 · Internal01 closed with four missing outcomes

[Read the report](../evaluation/runs/internal01/report.md). The invisible-quota exception and single supplements are exhausted. No pending calls or automatic retries. S8 remains unchanged. Run `python3 -B evaluation/runs/internal01/audit_closed.py` for the available evidence. The original complete-design threshold remains unmet.

## 2027-01-01 · Ablation01 closed

Read the [report](../evaluation/runs/ablation01/report.md) and [blind review limits](../evaluation/runs/ablation01/blind.md). The eight arms returned 48 texts after three approved late supplements. One no-game return reduced the planned review count to 95. All receipts verified. Exclude c13 from independent blind evidence. S8 and the submission package remain unchanged. The next offline check is `python3 -B evaluation/runs/ablation01/verify.py --complete`. No generation, retry, release change or publication is pending. This round's quota confirmation and supplement permissions are exhausted.

## Historical registration · 2027-01-01

The user authorised 48 primary 27B generations, 96 independent review calls and subsequently three waves with one operator per arm. [Live record](../evaluation/runs/ablation01/progress.md) supersedes the earlier offline snapshot. Preserve original failures and verify active processes before resuming.

## 2027-01-01 · Component review complete

[Version map and proposed contrasts](MODULES.md) cover all nine designs. Run `python3 -B evaluation/module_audit.py` to verify the sources. The new eight-arm proposal differs from the original S7 factorial. No live campaign authorised. Before any generation, confirm scope, budget and quota and register a separate F0. S8 and its PDF package remain unchanged.

## 2026-12-29 · S8 PDF edition

The preferred archive is `jubensha-S8-PDF.zip`. Run the package command below followed by `python3 -B evaluation/typeset_s8.py /workspace/deliverables`. The layout is specific to this report. Check all pages after any changes. The PDF replaces the Markdown report in this archive only. No external submission.

## 2026-12-29 · S8 package with file guide

Use `python3 -B evaluation/package_submission.py /workspace/deliverables` for the final report and `jubensha-S8-complete.zip`. This supersedes the earlier direct packing instructions. The [file guide](../evaluation/file-guide.md) is added only during packaging to preserve the frozen report hash. The other nine files are unchanged. No external submission or push.

## 2026-12-29 · S8 ready for submission

The [S8 review](../evaluation/runs/release02/review.md) supersedes the historical snapshots below. S1 remains the historical baseline. Its [archived submission](../evaluation/runs/release01/submission/report.md) failed the H1 originality rehearsal. The user allowed invisible quota for this work and requested a separate revision. P4–P6 are complete for S8. H2 earned 28 twice and was judged distinct. See the review for timing, staging and coverage limitations. H1 and H2 are now seen. No further experiments, publication or uploads pending under this scope.

To recheck, run `python3 -B evaluation/runs/release02/verify.py` at the root. Deliver only the contents of [submission](../submission/). Keep diagnostics and the archived S1 files outside it. Use commit a7bc6c3 for the historical S0 tree. The quota exception ends with this task.

## Historical snapshots

## 2026-12-29 · Final request prepared

The pre-submission goal covers P4–P6. S1 and the [five-player request](../submission/final/input.md) match the report. Run `python3 -B evaluation/check_submission.py --preflight` from the repository root. No P4 call started. Both Codex quota checks returned HTTP 403. The user was asked to confirm both windows above 20% or allow this round without visibility. Do not assume the earlier experiment exception carries over.

Once resolved, register the P4 generation under R1-Astra-auto, preserve the unedited answer and review it. Freeze F1 before the independent Q7 check and H1 design. Expect nine calls including P4. Keep all verification files outside the submission. No external submission or push requested.

## 2026-12-29 · S1 copied to the submission directory

The [package](../submission/jubensha/SKILL.md) matches the seven frozen S1 files and the [report](../submission/report.md) Q7 reading order. Package update only. Keep final generation and independent testing paused. Once generation is authorised, confirm the Q3 concept and Q7 request against the actual input and retain the unedited output.

For current package verification run `diff -r evaluation/runs/iteration-01/S1/jubensha submission/jubensha` and `(cd evaluation/runs/iteration-01 && sha256sum -c S1.sha256)`. The historical runbook and R1 manifest reference S0 at the old submission path. Use a separate snapshot for those checks. Keep historical pins unchanged.

```sh
snapshot=$(mktemp -d)
git archive a7bc6c3c2c92d91a9301db1c455e909299db38d0 | tar -xf - -C "$snapshot"
(cd "$snapshot" && sha256sum -c evaluation/freeze.sha256 && python3 -B evaluation/check.py)
```

## 2026-12-29 · English report draft ready for review

[Q1–Q7](../submission/report.md) follow §8 of the original brief. Q3 and Q7 use the existing concept and candidate input. Q6 distinguishes development, validation and portability. P5 drafting only. No generation, staging or held-out review. At authorised P4, preserve S0, stage the seven S1 files and reconcile Q3 and Q7 with the actual request. Keep P6 independent.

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
