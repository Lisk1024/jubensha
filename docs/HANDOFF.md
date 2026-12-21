# Current handoff

## 2026-12-21 • Round 2 archived

Read the [generalisation brief](GENERALISATION.md) before planning another revision. The user approved publication of the paired evaluation and this handoff. A future generalisation phase is under consideration. No new experiments, candidate change, P4–P6 or H1 design have been requested.

[Six games and six ratings](../evaluation/runs/paired-02/report.md) on T1–T3 gave S1 87/90 and S2 88/90. S2 lost two points on the six-player case. B4 tied across all pairs. The Windows transport is recorded separately in the [campaign](../evaluation/runs/paired-02/campaign.md). The last role f8d graded h4v. Reproduce with `python -B evaluation/runs/paired-02/verify.py` from the repository root using LF files. Expect twelve distinct role IDs and deltas +1, +2, −2.

First action for a new coordinator: check the current request, Git state, frozen files and both verification scripts. If generalisation is requested, start by defining what varies and how success will be measured. If only status is requested, stop after preflight.

## Earlier selection and submission path

- **Candidate** — [S1](../evaluation/runs/iteration-01/S1/jubensha/SKILL.md) at `0cc3e8a`. The two validation means were 29.5 for S1 and 28 for S0. P also scored 29.5. All ten games, ten grades and three pairs of blind findings and comparisons are archived. The last comparison is [m91](../evaluation/runs/iteration-01/m91/comparison.md).
- **Verification** — run the [runbook](RUNBOOK.md) preflight and `python3 -B evaluation/runs/iteration-01/verify.py`. Expect ten games, 26 roles and S1 selected. Frozen approval notices are historical. No external relay files are needed.
- **Additional evidence** — [Separate S0 development tests](../evaluation/runs/dev02/report.md) found gaps in evidence for remote coaching and deliberate misreporting. Keep these scores separate from Iteration 01. S1 selection and the P4 handoff stand.
- **Open risks** — check staff movement, event order, private sources, read-aloud boundaries and output length. One S1 blind finding lacked two details beyond the required answer. Scores come from one model family. Portability and unseen performance remain unverified.
- **Next authorised step once P4 is requested** — check `python3 -B evaluation/dispatch.py` and Cloud model availability, then verify the [seven-file package and assembled text](../evaluation/runs/iteration-01/S1.sha256), preserve a recoverable R1 checkout for S0, then stage only the selected Skill directory for submission. Use a separate valid final request and retain the untouched response under `submission/final/`. Keep provenance and review outside the Skill. Neither the bundle copy nor evaluation code belongs in the Skill.
- **Stop condition** — further changes informed by validation require fresh validation before a new selection. Keep H1 undesigned pending P4, P5, F1 and the independent operator check.

Multi-agent orchestration is used exclusively for development and evaluation. The submitted Skill must run independently without any platform-specific agent functionality.
