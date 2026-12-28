# Working on Jubensha

Write repository material in English. Use the user's language for conversation. This file guides contributors. A packet-only experimental role works from its assigned message alone and must not browse the repository.

## Start here

1. From the repository root check `git status --short --branch`. Preserve existing edits. Read the [handoff](docs/HANDOFF.md), [plan](docs/PLAN.md), latest [change log](CHANGELOG.md) and [index](README.md).
2. Use the [runbook](docs/RUNBOOK.md) for preflight, assigning roles, resuming interrupted work and verification. The [requirements summary](docs/REQUIREMENTS.md) covers the course brief. The [R1 protocol](evaluation/protocol.md) and [R1-Astra amendment](evaluation/astra.md) govern formal experiments. For new campaigns follow [automatic packet delivery](docs/DELIVERY.md) and use the exact Cloud spawn arguments from `python3 -B evaluation/dispatch_auto.py` with an opaque token and the approved packet on stdin. Explicitly set `model="gpt-6.3-astra"`, `reasoning_effort="low"` and `fork_turns="none"`. Stop if these settings are unavailable. Keep prior campaigns under their recorded settings.
3. For a new candidate after P3c, use [P3d](docs/RUNBOOK.md#6-p3d-candidate-review) for the active pair, validation cases and selection rule. A candidate archive alone does not change the selected version or grant permission to test. For a short request to continue, identify the next unfinished task, its dependencies and current approval scope. Advance the next authorised step. A general continuation, documentation request or Git push alone does not authorise the paused experiments. A clear request to run a named phase counts as approval for that phase. Do not ask again for approved scope.
4. For a status check or onboarding rehearsal, stay read-only. Report the revision, next task, checks, approval status, first action and stop condition. Do not claim a task, generate, grade, create held-out material or change Git state.

## Before S5

Coordinators should start with the [current handoff](docs/HANDOFF.md) and [S5 regression checks](docs/S5_PLAN.md). Keep S1 selected and preserve S0–S4, including failed experiments. Packet-only roles must stay within their assignments.

## Before generalisation

Coordinators should read the [generalisation handoff](docs/GENERALISATION.md) before changing a Skill or planning fresh comparisons. Preserve S0, S1, S2 and their evidence. S1 remains selected. Keep experimental roles packet-only.

## Work and handoff

- For implementation, claim one eligible task in the plan with owner, date and In progress status. Coordinate before touching another owner's work. Use fresh, separate agents for approved experimental roles as described in the runbook. Only the coordinator updates shared records.
- Preserve pinned inputs, raw outputs and earlier failures. Keep all evaluation tools and development instructions outside the submitted Skill. Check examples, tests and Q7 if the contract changes. Index new long-lived documents.
- Check the task's acceptance criteria and record observed results. Mark outstanding verification Pending review. If blocked, record the failing step and missing prerequisite. Preserve incomplete attempts.
- Before handoff, run `git diff --check`, inspect untracked files, check links and versions. Update the plan, replace the handoff snapshot and prepend a dated change log entry. Record completed work, evidence, decisions, approval scope, open issues and the next exact action. Preserve history and add corrections separately.
- Commit or push within the user's scope. Confirm the repository-local author preference `liissk` and remote destination before publishing. Never rewrite the baseline to publish routine changes.
