# Jubensha

An English-language NLP project for generating a playable mystery for four to six players and a separate DM. Everyone investigates the same past. Their decisions change the ending.

**Theme Set 11** — The Classroom at the End of the Corridor / Candle / Double

Multi-agent orchestration is used exclusively for development and evaluation. The submitted Skill must run independently without any platform-specific agent functionality.

## Generate a game

For the frozen single-file baseline (S0), give an instruction-following language model the full [SKILL.md](submission/jubensha/SKILL.md) as instructions and send a single JSON object as the request. No installation or tools are required.

```json
{"theme_items":["The Classroom at the End of the Corridor","Candle","Double"],"players":4}
```

Optionally supply `setting`, `tone` and `premise`. See [Who Took My Bow?](design/contract.md) for a full example. Give the entire response to the DM. Players should receive only the public overview, their own booklet and the cards released to them.

The [planned S1 revision](docs/PLAN.md) will use one Skill directory with `SKILL.md`, `references/` and `assets/`. For that revision, supply the full package as described in the [runbook](docs/RUNBOOK.md).

## Agent onboarding

Read [AGENTS.md](AGENTS.md), the [current handoff](docs/HANDOFF.md) and the [runbook](docs/RUNBOOK.md). A short request such as “Continue the project” lets a new coordinator recover the current state and check what is authorised. Use “Read-only handoff check” for a rehearsal. To authorise a particular experiment, name the phase explicitly.

## Contributor index

| Document | Purpose |
|---|---|
| [Requirements](docs/REQUIREMENTS.md) | Course deliverables, grading and report checklist |
| [Runbook](docs/RUNBOOK.md) | Preflight, role dispatch, interrupted attempts and publication |
| [Iteration 01](evaluation/runs/iteration-01/campaign.md) | Development and validation records |
| [Plan](docs/PLAN.md) | Status, ownership, acceptance and submission checks |
| [Research](docs/RESEARCH.md) | Design precedents and sources |
| [Contract v1.1](design/contract.md) | Concept, theme functions and input rules |
| [Workflow and cases](docs/WORKFLOW.md) | Generation steps, development and validation requests, held-out policy |
| [Evaluation protocol](evaluation/protocol.md) | Conditions, approvals, freezes, role boundaries and resource estimates |
| [R1 rubric](evaluation/rubric.md) | Evidence rules and 30 scoring checks |
| [Agent prompts](evaluation/roles.md) | Role-specific instructions and the plain prompt |
| [Records](evaluation/records.md) | Run log, failure analysis and [offline checks](evaluation/check.py) |
| [R1 manifest](evaluation/freeze.sha256) | SHA-256 pins for the evaluation design and initial Skill |
| [P2 walkthrough](evaluation/p2/review.md) | Example responses, adjudication and limits of verification |
| [Change log](CHANGELOG.md) | History and outstanding work |

Section numbers in the project notes refer to the supplied Jubensha.pdf brief. The user chose Set 11 and English. The concept, input fields and task breakdown are project design decisions.
