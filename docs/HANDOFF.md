# Current handoff

**Paused at the user's approval gate.** P3a prepares evaluation only. No formal generation, grading, blind inference or held-out design has started. Do not dispatch these tasks until the user confirms the scope. If only development is approved, stop after the three T1–T3 games and their ratings to report findings.

1. Check the [plan](PLAN.md), [protocol](../evaluation/protocol.md) and the exact user approval. Preserve [S0](../submission/jubensha/SKILL.md), tagged baseline-v1.0 at 4c17cd9. The experimental plain-prompt control is P.
2. From the repository root verify `sha256sum -c evaluation/freeze.sha256` and `python3 evaluation/check.py`. The R1 files are pinned. Complete F0 with the actual model, settings, scope and manifest digest before any formal generation.
3. Follow the [case register](WORKFLOW.md), [role prompts](../evaluation/roles.md), [rubric](../evaluation/rubric.md) and [record templates](../evaluation/records.md). Use English and fresh contexts. Context separation cannot restrict shared filesystem access. Do not expose the whole repository or prior game to a solver.
4. Keep the [P2 walkthrough](../evaluation/p2/review.md) separate. Retain failures. Q6 needs three distinct valid Skill inputs and real iteration evidence. The uncreated H1 replaces T4 and must wait for F1 after P4 and P5.

Open decisions are approval scope and the actual execution model. Model size and cross-model portability remain unverified. No new repository, environment or service is needed for the proposed Codex workflow.
