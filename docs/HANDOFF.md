# Current handoff

**Next experimental task — P3b, awaiting user approval.** P3a prepared the evaluation design. The fresh-context onboarding rehearsal passed. Its scope covered documentation and read-only verification only. No formal generation, grading, blind inference or held-out design has started. Do not dispatch these tasks until the user confirms the scope. If only development is approved, stop after the three T1–T3 games and their ratings to report findings.

S0 alone is the single-file baseline. The user wants both `references/` and `assets/` in the planned P3c revision. Use the [S1 design](PLAN.md) and test the entire package. Keep P3b on the original S0.

Start with the [runbook](RUNBOOK.md) and [course summary](REQUIREMENTS.md). The first operation is a read-only preflight. If approved for P3b, record the scope in the campaign, complete F0 and dispatch only development tasks. The estimated development budget is six role calls and 16k–30k visible output tokens, excluding input and system costs.

1. Check the [plan](PLAN.md), [protocol](../evaluation/protocol.md) and the exact user approval. Preserve [S0](../submission/jubensha/SKILL.md), tagged baseline-v1.0 at 4c17cd9. The experimental plain-prompt control is P.
2. From the repository root verify `sha256sum -c evaluation/freeze.sha256` and `python3 evaluation/check.py`. The R1 files are pinned. Complete F0 with the actual model, settings, scope and manifest digest before any formal generation.
3. Follow the [case register](WORKFLOW.md), [role prompts](../evaluation/roles.md), [rubric](../evaluation/rubric.md) and [record templates](../evaluation/records.md). Use English and fresh contexts. Context separation cannot restrict shared filesystem access. Do not expose the whole repository or prior game to a solver.
4. Keep the [P2 walkthrough](../evaluation/p2/review.md) separate. Retain failures. Q6 needs three distinct valid Skill inputs and real iteration evidence. The uncreated H1 replaces T4 and must wait for F1 after P4 and P5.

Record later authorisation in the campaign log, plan and handoff. Preserve R1 unchanged. Open decisions are approval scope and the actual execution model. Model size and cross-model portability remain unverified. No new repository, environment or service is needed for the proposed Codex workflow.
