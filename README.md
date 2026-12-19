# Jubensha

An English-language NLP project for generating a playable mystery for four to six players and a separate DM. Everyone investigates the same past. Their decisions change the ending.

**Theme Set 11** — The Classroom at the End of the Corridor / Candle / Double

## Generate a game

Give an instruction-following language model the full [SKILL.md](submission/jubensha/SKILL.md) as instructions and send a single JSON object as the request. No installation or tools are required.

```json
{"theme_items":["The Classroom at the End of the Corridor","Candle","Double"],"players":4}
```

Optionally supply `setting`, `tone` and `premise`. See [Who Took My Bow?](design/contract.md) for a full example. Give the entire response to the DM. Players should receive only the public overview, their own booklet and the cards released to them.

## Contributor index

Start at the [current handoff](docs/HANDOFF.md) and follow the [collaboration instructions](AGENTS.md).

| Document | Purpose |
|---|---|
| [Plan](docs/PLAN.md) | Status, ownership, acceptance and submission checks |
| [Research](docs/RESEARCH.md) | Design precedents and sources |
| [Contract v1.1](design/contract.md) | Concept, theme functions and input rules |
| [Workflow](docs/WORKFLOW.md) | Generation sequence, test inputs and review protocol |
| [P2 walkthrough](evaluation/p2/review.md) | Example responses, adjudication and limits of verification |
| [Change log](CHANGELOG.md) | History and outstanding work |

Section numbers in the project notes refer to the supplied Jubensha.pdf brief. The user chose Set 11 and English. The concept, input fields and task breakdown are project design decisions.
