# Jubensha

[S8 internal study · closed with four missing](evaluation/runs/internal01/report.md) · [Matched comparisons](evaluation/runs/internal01/evidence.md)

[Final 27B ablation](evaluation/runs/ablation01/report.md) · [48 outcomes](evaluation/runs/ablation01/evidence.md) · [24 blind comparisons](evaluation/runs/ablation01/blind.md)

[S0–S8 module map and final ablation options](docs/MODULES.md) · [Offline assembly check](evaluation/module_audit.py)

[Download the S8 PDF submission](deliverables/jubensha-S8-PDF.zip) · [Read the report](deliverables/report.pdf) · [Skill](deliverables/jubensha-skill.zip) · [Game and input](deliverables/jubensha-game.zip)

For the **PDF submission**, run the Markdown build below first, then `python3 -B evaluation/typeset_s8.py /workspace/deliverables`. The [typesetter](evaluation/typeset_s8.py) uses Python ReportLab and Liberation fonts for this fixed S8 layout. Use `jubensha-S8-PDF.zip` for the PDF version.

Build the final ZIP and standalone report with `python3 -B evaluation/package_submission.py /workspace/deliverables`. This inserts the [file guide](evaluation/file-guide.md) before Q1. The source report linked below is the frozen evaluation copy.

**S8 submission** · [English report](submission/report.md) · [Skill](submission/jubensha/SKILL.md) · [Request](submission/final/input.md) · [The Last Button](submission/final/output.md)

[Release review](evaluation/runs/release02/review.md) · [S8 changes](evaluation/runs/iteration-08/report.md) · [Archived S1 submission](evaluation/runs/release01/submission/report.md) · [S1 originality failure](evaluation/runs/release01/review.md)

Run `python3 -B evaluation/check_submission.py` from the repository root. For the complete release audit run `python3 -B evaluation/runs/release02/verify.py`. Keep all evaluation files outside the submission.

## Earlier experiments

[S7 candidate](evaluation/runs/iteration-07/report.md) · [Repeatability and ablation plan](docs/S7_PLAN.md) · [Pilot06 evidence](evaluation/runs/pilot06/report.md)

[Pilot07](evaluation/runs/pilot07/report.md) complete. Keep S1. S7 failed the consistency and unique-solution thresholds. [S1 baseline repeats on 27B](evaluation/runs/repeat01/report.md) are complete. Multi-arm repeats and ablations remain proposed.

**[S1](evaluation/runs/iteration-01/S1/jubensha/SKILL.md) was selected for the earlier comparisons.** [Pilot04 results](evaluation/runs/pilot04/report.md) · [Pilot05 results](evaluation/runs/pilot05/report.md) · [S5 plan](docs/S5_PLAN.md) · [S5 candidate and offline checks](evaluation/runs/iteration-05/report.md)

[S4 candidate and offline checks](evaluation/runs/iteration-04/report.md) · [Desk controls](evaluation/runs/iteration-04/desk.md). Paired testing complete.

[Research notes](docs/S4_RESEARCH.md) and [S4 iteration plan](docs/S4_PLAN.md)

[Pilot03](evaluation/runs/pilot03/report.md) · Keep S1. All four S3 games scored zero for fairness. Eight ratings and four blind reviews archived. One truncated baseline and two 35B packet limitations.

[S3 candidate](evaluation/runs/iteration-03/report.md) · S1 remains selected. S3 missed the portability targets.

[Smaller-model iteration plan](docs/PORTABILITY_PLAN.md) covers evidence, unique solutions and consistency.

An English-language NLP project for generating a playable mystery for four to six players and a separate DM. Everyone investigates the same past. Their decisions change the ending.

**Theme Set 11** — The Classroom at the End of the Corridor / Candle / Double

Multi-agent orchestration is used exclusively for development and evaluation. The submitted Skill must run independently without any platform-specific agent functionality.

[27B repeat](evaluation/runs/portability-v3-27b-02/report.md) completed with automatic paging.

[Automatic packet delivery](docs/DELIVERY.md) handles long role messages in new campaigns.

[Cross-model replay](evaluation/portability/README.md) is ready offline. The [V3 review](evaluation/runs/portability-v3/report.md) scored 19/30. The [Qwen4-35B-A3B repeat](evaluation/runs/portability-v3-35b-05/report.md) scored 17/30.

**[P3d validation](evaluation/runs/validation-02/report.md)** retained S1. On V3 and V4 S1 earned 60/60 and S2 59/60. Both first-seat blind findings recovered the required answers. See the [campaign](evaluation/runs/validation-02/campaign.md) for the two grading exceptions.

**[Iteration 02](evaluation/runs/iteration-02/report.md)** compared S1 and S2 on the same three development inputs in two campaigns. Each recorded 87/90 for S1 and 88/90 for S2. Development results are separate from selection.

- [Windows report](evaluation/runs/paired-02/report.md) includes failure analysis and informs the [generalisation brief](docs/GENERALISATION.md).
- [Cloud scores](evaluation/runs/iteration-02-paired/scores.md) include a replacement grade. The [Cloud diagnosis](evaluation/runs/iteration-02-paired/report.md) traces five deductions across the six games. Report the two campaigns separately because transport and S2 file labels differed.

[Iteration 01](evaluation/runs/iteration-01/report.md) selected S1. Across two validation requests S1 and the plain prompt both averaged 29.5/30. S0 averaged 28. For historical S0 checks, use commit `a7bc6c3` as described in the [handoff](docs/HANDOFF.md).

## Generate a game

Give an instruction-following model the full [SKILL.md](submission/jubensha/SKILL.md) followed by the six labelled resources in its listed order. Then send a single JSON object. No installation or tools are required.

```json
{"theme_items":["The Classroom at the End of the Corridor","Candle","Double"],"players":4}
```

Optionally supply `setting`, `tone` and `premise`. See [Who Took My Bow?](design/contract.md) for a full example. Give the entire response to the DM. Players should receive only the public overview, their own booklet and the cards released to them.

The [S8 revision](evaluation/runs/iteration-08/S8/jubensha/SKILL.md) uses one Skill directory with `SKILL.md`, `references/` and `assets/`. For a text-only interface, the [complete assembled text](evaluation/runs/iteration-08/bundle.md) contains all seven files in order.

## Agent onboarding

Read [AGENTS.md](AGENTS.md), the [current handoff](docs/HANDOFF.md) and the [runbook](docs/RUNBOOK.md). A short request such as “Continue the project” lets a new coordinator recover the current state and check what is authorised. Use “Read-only handoff check” for a rehearsal. To authorise a particular experiment, name the phase explicitly.

## Contributor index

| Document | Purpose |
|---|---|
| [Requirements](docs/REQUIREMENTS.md) | Course deliverables, grading and report checklist |
| [Runbook](docs/RUNBOOK.md) | Preflight, role dispatch, interrupted attempts and publication |
| [Supplemental S0 tests](evaluation/runs/dev02/report.md) | Separate P3b sample on T1–T3, excluded from candidate selection |
| [Iteration 02 design review](evaluation/runs/iteration-02/report.md) | S2 [changes](evaluation/runs/iteration-02/changes.diff), [assembled instructions](evaluation/runs/iteration-02/assembled.md) and [file hashes](evaluation/runs/iteration-02/S2.sha256) |
| [Iteration 01 report](evaluation/runs/iteration-01/report.md) | Development, repair, validation, blind solving and selection |
| [Campaign](evaluation/runs/iteration-01/campaign.md) | Frozen variants, [register](evaluation/runs/iteration-01/runs.csv) and [offline verification](evaluation/runs/iteration-01/verify.py) |
| [Plan](docs/PLAN.md) | Status, ownership, acceptance and submission checks |
| [Research](docs/RESEARCH.md) | Design precedents and sources |
| [Contract v1.1](design/contract.md) | Concept, theme functions and input rules |
| [Workflow and cases](docs/WORKFLOW.md) | Generation steps, development and validation requests, held-out policy |
| [R1-Astra](evaluation/astra.md) | Current experimental settings for all roles · [Cloud profile](evaluation/astra.json) · [dispatch helper](evaluation/dispatch.py) · [pins](evaluation/astra.sha256) |
| [Frozen R1 protocol](evaluation/protocol.md) | Conditions, approvals, freezes, role boundaries and resource estimates |
| [R1 rubric](evaluation/rubric.md) | Evidence rules and 30 scoring checks |
| [Agent prompts](evaluation/roles.md) | Role-specific instructions and the plain prompt |
| [Records](evaluation/records.md) | Run log, failure analysis and [offline checks](evaluation/check.py) |
| [R1 manifest](evaluation/freeze.sha256) | SHA-256 pins for the evaluation design and initial Skill |
| [P2 walkthrough](evaluation/p2/review.md) | Example responses, adjudication and limits of verification |
| [Change log](CHANGELOG.md) | History and outstanding work |

Section numbers in the project notes refer to the supplied Jubensha.pdf brief. The user chose Set 11 and English. The concept, input fields and task breakdown are project design decisions.
