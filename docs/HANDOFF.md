# Current handoff

**2026-12-21 · P3d paused after node 7.** The `iteration-02-s2` branch records six games and seven rating attempts across 13 verified dispatches. [Scores](../evaluation/runs/iteration-02-paired/scores.md) include six valid grades after one replacement. S1 remains selected.

| Version | Status | Evidence |
|---|---|---|
| S0 | Frozen baseline at the submission path | [R1 manifest](../evaluation/freeze.sha256) and [separate CLI sample](../evaluation/runs/dev02/report.md) |
| S1 | Selected incumbent at `0cc3e8a` | [Iteration 01](../evaluation/runs/iteration-01/report.md) scored S1 and P at 29.5, S0 at 28 on two validation requests |
| S2 | Challenger archived at `e024bf0` | [Package](../evaluation/runs/iteration-02/S2/jubensha/SKILL.md) and [changes](../evaluation/runs/iteration-02/changes.diff) from S1 |

## Resume

1. Run [preflight](RUNBOOK.md#1-recover-state-without-changing-it) and the [P3d package checks](RUNBOOK.md#6-p3d-candidate-review). The historical verifier should report ten trials, 26 roles and S1 selected. Confirm the latest [plan](PLAN.md) and inspect any new campaign log before dispatch.
2. The [campaign](../evaluation/runs/iteration-02-paired/campaign.md) verifier checks 13 dispatches, including the excluded original and [valid replacement](../evaluation/runs/iteration-02-paired/n28/review.md). Wait for approval before node 8. No further rating is needed.
3. Check evidence under silence, staff travel, intent, knowledge leakage and length. Keep S0 findings separate from S1 defects. V1 and V2 informed S2. Only fresh validation can promote the challenger under §6. Leave H1 untouched until P6 after P4, P5, F1 and the independent Q7 check.
4. If P4 is explicitly requested before review finishes, record that review is deferred and use the selected version by default. Preserve S0 and the experimental archives. Stage only the selected Skill files.

Multi-agent orchestration is used exclusively for development and evaluation. The submitted Skill must run independently without any platform-specific agent functionality.
