# Project plan

S8 is the submission revision. S1 remains the historical comparison baseline. The [generalisation brief](GENERALISATION.md) describes possible future work. Keep the two development campaigns separate.

This table tracks status. Hand off one task at a time after checking its acceptance criteria. Different contributors can take consecutive roles.

| ID | Status | Owner or role | Deliverable and acceptance |
|---|---|---|---|
| P0 | Complete | Planning | Research, index, workflow, handoff and change log link together. |
| P1 | Complete | Codex · 2026-12-19 | User selected Set 11 directly. [Contract](../design/contract.md) records the Q3 concept, theme removal test, fields, defaults, error handling and example. |
| P2 | Complete | Codex · 2026-12-19 | Write the standalone [English Skill](../submission/jubensha/SKILL.md). Walk through a missing field and the full five-part output with consistency checks. |
| P3a | Complete | Codex · 2026-12-19 | Prepare evaluation design only. Await user confirmation before experiments. |
| Onboarding | Complete | Codex · 2026-12-19 | Check the [brief summary](REQUIREMENTS.md) and [runbook](RUNBOOK.md) in a fresh read-only handoff. |
| Architecture | Complete | Codex · 2026-12-19 | Clarify the S0 baseline and planned modular S1. |
| P3b | Complete | Codex · 2026-12-20 | Verify [F0](../evaluation/protocol.md) and record the authorised scope. Run S0 on T1–T3 in fresh sessions and obtain three evidence-based ratings. See also the [separate P3b sample](../evaluation/runs/dev02/report.md). |
| P3c | Complete | Codex · 2026-12-20 | Build modular S1 from development evidence and rerun a material failure for Q6. Compare the plain prompt, S0 and S1 on V1–V2, including V2 blind trials. Selected [S1](../evaluation/runs/iteration-01/S1/jubensha/SKILL.md) at `0cc3e8a` under the frozen rule. |
| Experiment settings | Complete | Codex · 2026-12-20 | [R1-Astra](../evaluation/astra.md) pins Cloud dispatch to gpt-6.3-astra at low effort. Cloud connectivity and offline checks passed. R1 and archived results are unchanged. |
| Integration | Complete | Codex · 2026-12-21 | Verified both campaigns, historical selection and frozen files. Updated the handoff. |
| P3d runbook | Complete | Codex · 2026-12-21 | Aligned the handoff and verified both candidate packages and assemblies offline. |
| S2 development | Complete | Codex · 2026-12-21 | [Iteration 02](../evaluation/runs/iteration-02/report.md) archived seven files, an assembly, a diff and manual checks. |
| Windows development | Complete | Codex · 2026-12-21 | [Six games, six ratings and diagnosis](../evaluation/runs/paired-02/report.md) archived. |
| Cloud development | Complete | Codex · 2026-12-21 | [Six games and six valid grades](../evaluation/runs/iteration-02-paired/scores.md) from 13 dispatches including the [replacement review](../evaluation/runs/iteration-02-paired/n28/review.md). |
| Cloud diagnosis | Complete | Codex · 2026-12-25 | [Six reconstructions, Q6 failure log and separate Windows comparison](../evaluation/runs/iteration-02-paired/report.md) under [P3d §6](RUNBOOK.md#6-p3d-candidate-review). |
| Generalisation | Proposed | Unassigned | On approval, define coverage and freeze a new comparison under the [handoff](GENERALISATION.md). Keep development and fresh validation separate. |
| P3d selection | Complete | Codex · 2026-12-25 | [V3/V4 and both V4 blind reviews](../evaluation/runs/validation-02/report.md) complete. S1 retained by mean score after zero critical games for either package. |
| P3e portability setup | Complete | Codex · 2026-12-27 | [Replay](../evaluation/portability/README.md) restored. Eight tests passed. |
| P3e V3 pilot | Complete | Codex · 2026-12-27 | One V3 response verified. 3,570 words. |
| P3e V3 review | Complete | Codex · 2026-12-27 | [19/30, five critical deductions](../evaluation/runs/portability-v3/report.md). First-seat comparison complete. |
| P3e V3 repeat 05 | Complete | Codex · 2026-12-27 | [Qwen4-35B-A3B repeat](../evaluation/runs/portability-v3-35b-05/report.md) scored 17/30. Four critical deductions. |
| Packet delivery | Complete | Codex · 2026-12-27 | [Automatic paging](DELIVERY.md) passed six offline tests and the 57,794-byte replay. Prior pins preserved. |
| Pilot02 | Complete | Codex · 2026-12-27 | [27B repeat](../evaluation/runs/portability-v3-27b-02/report.md) scored 17/30. |
| Portability plan | Complete | Codex · 2026-12-27 | [Smaller-model plan](PORTABILITY_PLAN.md) defines checks and pilot targets. |
| Candidate desk review | Complete | Codex · 2026-12-28 | [S3 candidate](../evaluation/runs/iteration-03/report.md) frozen after manual controls and package verification. |
| S1/S3 portability pilot | Complete with limitations | Codex · 2026-12-28 | [Pilot03](../evaluation/runs/pilot03/report.md) missed fairness targets. One truncation and two qualified 35B routes. Retain S1. |
| S4 research and plan | Complete | Codex · 2026-12-28 | [Research](S4_RESEARCH.md) and [S4 plan](S4_PLAN.md) linked to four controls. |
| S4 desk review | Complete | Codex 2026-12-28 | [Controls and packet audit](../evaluation/runs/iteration-04/desk.md). |
| S4 candidate | Complete | Codex 2026-12-28 | [Seven-file S4](../evaluation/runs/iteration-04/report.md) frozen and checked offline. S1 stays selected. |
| S1/S4 pilot | Complete | Codex 2026-12-28 | [Pilot04](../evaluation/runs/pilot04/report.md) missed both model gates. S8 is the submission revision. S1 remains the historical comparison baseline. |
| S5 design | Complete | Codex · 2026-12-28 | [Worksheet, candidate and offline controls](../evaluation/runs/iteration-05/report.md) complete. No sampling or promotion. |
| Pilot05 | Complete | Codex · 2026-12-28 | [Eight games and four V4 reviews](../evaluation/runs/pilot05/report.md). Three ties and one S5 gain. Gates failed. Retain S1. |
| S6 | Exploratory review complete | Codex 2026-12-28 | [Eight games](../evaluation/runs/pilot06/report.md), no independent seat solves. Retain S1. |
| S7 design | Complete | Codex · 2026-12-28 | [Four controls and S7](../evaluation/runs/iteration-07/report.md) verified offline. S8 is the submission revision. S1 remains the historical comparison baseline. |
| S7 paired pilot | Complete | Codex · 2026-12-28 | [Pilot07](../evaluation/runs/pilot07/report.md) failed Stage A. Keep S1. Eight grades, four blind pairs. |
| S1 repeatability | Complete | Codex · 2026-12-28 | [Repeat01](../evaluation/runs/repeat01/report.md) · 27B, 6/6 games, 5 critical. No paired claims. |
| S7-R diagnostics | Proposed | Unassigned | [Stage B](S7_PLAN.md) after separate approval. Register three draws and the active ablation arms before sampling. |
| Internal01 | Closed with gaps | Codex · 2027-01-01 | [S8 internal contrasts](../evaluation/runs/internal01/report.md). 30 primary attempts, five authorised supplements, four missing and 51 role records. |
| Ablation01 | Complete | Codex · 2027-01-01 | [Eight arms on 27B](../evaluation/runs/ablation01/report.md), 48 outcomes including one no-game, 95 verified reviews. S8 retained. |
| Module review | Complete | Codex · 2027-01-01 | Verified [S0–S8 components and eight proposed arms](MODULES.md) offline. No model calls. |
| S8 PDF | Complete | Codex · 2026-12-29 | Check course formatting guidance and produce a typeset report and archive. |
| S8 file guide | Complete | Codex · 2026-12-29 | Keep only the file guide before Q1. |
| S8 disclosure | Complete | Codex · 2026-12-29 | Verified the [disclosed package](../evaluation/package_submission.py) against S8. Only the report front matter changed. |
| S8 release revision | Complete | Codex · 2026-12-29 | User-directed originality repair after S1 rehearsal. Preserved S1. [S8 reacceptance](../evaluation/runs/release02/review.md) completed P4–P6 with a distinct H2 and two 28/30 ratings. |
| P4 package | Complete | Codex · 2026-12-29 | All seven [submission files](../evaluation/runs/release01/submission/jubensha/SKILL.md) match S1. S0 preserved at a7bc6c3. |
| P4 | Complete | Codex · 2026-12-29 | [Input](../evaluation/runs/release01/submission/final/input.md) and S1 verified. User allowed this round without quota visibility. Preserve the unedited output. Store provenance and the §§6 and 12 hosting, deduction and scoring review separately. |
| P5 | Complete | Codex · 2026-12-29 | [English report](../evaluation/runs/release01/submission/report.md) checked against Q3, Q7 and the prepared input. Operator check recorded in P6. |
| P6 | Complete with originality failure | Codex · 2026-12-29 | Lock F1 and verify Q7 independently before commissioning H1 (formerly T4). Run the frozen Skill, obtain dual ratings and blind comparison, check originality against P4 and record findings in the campaign report. Verify final submission contents. |

## S1 design tested in P3c

Keep S0 intact for comparison. Build one portable Skill with three responsibilities.

| Location | Purpose | Acceptance check |
|---|---|---|
| `SKILL.md` | Input rules, stage order, resource index, repair procedure and output requirements | Each stage identifies the relevant resource and how its result feeds the next stage. |
| `references/` | Reusable design and review guidance, such as how to detect an alternative explanation | Link each guide to a concrete risk and specify when to apply it. |
| `assets/` | Blank, static templates, such as a timeline or clue distribution table | Each template is used by a named stage and contains no prewritten solution. |

The [campaign](../evaluation/runs/iteration-01/campaign.md) pins the seven files and assembly order. The [report](../evaluation/runs/iteration-01/report.md) covers input cost, regressions and whole-package comparisons under R1. A score difference alone cannot establish which individual resource caused it.

## Submission checks

- **A · 35 marks (§8).** Cover philosophy, engagement, concept, generation diagram, consistency, evaluation with failures, and usage. Q7 needs the directory, field rules, example, expected output, limitations and unsupported input.
- **B · 30 marks (§§6, 9).** Match Q3. Preserve the final Skill's genuine output. Only formatting and file splitting are allowed. Fix problems in the Skill and regenerate.
- **C · 30 marks (§10).** Keep the three themes and vary other valid fields. Compare incidents, reasoning and conflicts. A substantially repeated game scores zero here.
- **D · 5 marks (§2).** Target ordinary instruction-following models of approximately 70B parameters or fewer. Allow only SKILL.md and optional static references/ and assets/ in the Skill. Avoid code, retrieval, external dependencies and platform features. An unusable Skill also risks zero for A.

Submit the report, the Skill directory and the final input with full game. Keep development and evaluation records separate. After changing the Skill, mark affected completed downstream tasks Pending review and retain earlier evidence. Any held-out input that informs a revision becomes validation data. Freeze again before a fresh unseen test.

[Index](../README.md)
