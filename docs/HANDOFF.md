# Current handoff

Iteration 02 | 2026-12-21 | Codex | Pending review. [S2 candidate](../evaluation/runs/iteration-02/report.md). Formal trials pending. S1 remains selected.

**Iteration 01 complete through P3c.** Read the [report](../evaluation/runs/iteration-01/report.md), [campaign](../evaluation/runs/iteration-01/campaign.md) and [plan](PLAN.md). The original iteration and supplemental sample are published. The current request covers experiment settings only. P4–P6, F1 and held-out design remain pending.

- **New runs** — [R1-Astra](../evaluation/astra.md) pins Cloud children to `gpt-6.3-astra`, low effort and the default tier. On 2026-12-20 the model list offered this combination and a fresh child returned `ASTRA_READY`. The separate CLI connectivity probe failed with a proxy HTTP 403 and timed out. Neither probe supplied game data. No game was regenerated or regraded. The Cloud request confirms availability only at the time of the check.

- **Candidate** — [S1](../evaluation/runs/iteration-01/S1/jubensha/SKILL.md) at `0cc3e8a`. The two validation means were 29.5 for S1 and 28 for S0. P also scored 29.5. All ten games, ten grades and three pairs of blind findings and comparisons are archived. The last comparison is [m91](../evaluation/runs/iteration-01/m91/comparison.md).
- **Verification** — run the [runbook](RUNBOOK.md) preflight and `python3 -B evaluation/runs/iteration-01/verify.py`. Expect ten games, 26 roles and S1 selected. Frozen approval notices are historical. No external relay files are needed.
- **Additional evidence** — [Separate S0 development tests](../evaluation/runs/dev02/report.md) found gaps in evidence for remote coaching and deliberate misreporting. Keep these scores separate from Iteration 01. S1 selection and the P4 handoff stand.
- **Open risks** — check staff movement, event order, private sources, read-aloud boundaries and output length. One S1 blind finding lacked two details beyond the required answer. Scores come from one model family. Portability and unseen performance remain unverified.
- **Next authorised step once P4 is requested** — check `python3 -B evaluation/dispatch.py` and Cloud model availability, then verify the [seven-file package and assembled text](../evaluation/runs/iteration-01/S1.sha256), preserve a recoverable R1 checkout for S0, then stage only the selected Skill directory for submission. Use a separate valid final request and retain the untouched response under `submission/final/`. Keep provenance and review outside the Skill. Neither the bundle copy nor evaluation code belongs in the Skill.
- **Stop condition** — further changes informed by validation require fresh validation before a new selection. Keep H1 undesigned pending P4, P5, F1 and the independent operator check.

Multi-agent orchestration is used exclusively for development and evaluation. The submitted Skill must run independently without any platform-specific agent functionality.
