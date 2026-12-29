# Assignment requirements

This is an English working summary of the supplied *Jubensha.pdf*, §§1–14. It lets a contributor work from a checkout alone. For exact wording or a disputed interpretation, consult the course brief. The PDF is outside the repository. Its SHA-256 is `c58a0c1aeef36a767525ed8e2f212cb905a19b9bfb220b8bd536575f13883154`.

**Project decisions.** The user chose English and Set 11. The [five-field JSON contract](../design/contract.md), [R1 scoring checks](../evaluation/rubric.md) and multi-agent procedure are this team's design. The course gives the six scoring categories and their weights. The project defines their binary subtests.

Multi-agent orchestration is used exclusively for development and evaluation. The submitted Skill must run independently without any platform-specific agent functionality.

**One Skill directory can contain multiple files.** Under §2 only `SKILL.md` is mandatory. The course permits both `references/` and `assets/`. Under §11 A1, each resource should have a clear purpose. The frozen S0 baseline happens to use one file. Both [S1](../evaluation/runs/iteration-01/S1/jubensha/SKILL.md) and [S2](../evaluation/runs/iteration-02/S2/jubensha/SKILL.md) use both directories. Check the [handoff](HANDOFF.md) for the selected version.

## Deliverables and marks (§§2, 8–11)

| Component | Marks | What to verify |
|---|---:|---|
| A. Skill design and report | 35 | Workflow 10, consistency 10, evaluation and failure analysis 10, documentation and portability 5. A Skill that cannot run under the allowed conditions risks zero for A. |
| B. Submitted game | 30 | Preserve the exact final input and the complete genuine output from the submitted Skill. Missing input or manual rewriting of generated content risks zero for B. The teaching team may regenerate the game. |
| C. Unseen-input game | 30 | The teaching team changes supported fields while retaining the same themes. A substantially repeated game receives zero for C. Our H1 is a rehearsal. |
| D. Technical compliance | 5 | Check the directory, independence from external dependencies and completeness of both input and game. |

Submit **three items** using the repository paths below. The teaching team's unseen test is separate.

1. `submission/report.md` — one report addressing Q1–Q7.
2. `submission/jubensha/` — required [SKILL.md](../submission/jubensha/SKILL.md) and optional static `references/` or `assets/` only. Include usable text descriptions for images. Target general-purpose instruction-following models of approximately 70B parameters or fewer. The directory and user input must suffice. No executable code, retrieval, web, APIs, plugins, external tools, databases or provider-specific features.
3. `submission/final/input.md` and `submission/final/output.md` — complete input and game. Formatting and splitting are allowed. For a content defect, fix the Skill and regenerate. Keep the original response and revision evidence.

Keep development instructions, scripts, ratings and experiment logs outside the Skill. The report and final files are planned outputs until the [plan](PLAN.md) records completion.

## Game acceptance (§§1, 3–7, 12–14)

Selected Theme Set: 11 — The Classroom at the End of the Corridor / Candle / Double

- Require the three items in the input. Give all three a purpose. Removing at least two individually should break an important dependency in the plot, motivation, timing, evidence, relationships or solution. Avoid prewritten assessment stories in the Skill. A changed request should change the game materially.
- Generate for **4–6 players plus one separate DM**. Give characters different initial knowledge and reasons to bargain, accuse and defend. No single starting booklet may reveal the entire story.
- Establish a fixed truth before writing dependent material. A group should be able to deduce the cause, motive and sequence from evidence available before the decision. Let choices change consequences through multiple reachable endings. The DM must be able to decide the ending, each personal objective and who succeeded.
- Document each field's name, meaning, required status, types or allowed values and missing-value behaviour. Our only keys are `theme_items`, `players`, `setting`, `tone` and `premise`. Only the first two are required. No difficulty key.

| Generated material | Minimum review |
|---|---|
| Public overview | Title, setting, background, incident, characters and tone without spoilers. |
| DM guide | Truth, timeline, knowledge, setup, rounds, clues, special rules, decisions, final accusation or reveal, branches and scoring. |
| Character booklets | One per player with identity, relationships, secrets, known information, goals and reasons to interact. |
| Evidence | Actual clues with timing, recipients, implications and reliability. Separate private interpretation from handouts. |
| Final solution | Cause, responsibility, motive, method, timing and a reasoned account of important evidence including misleading clues. |

Run a final consistency check. Compare the timeline, movement, access, knowledge, relationships and ownership across all booklets, guide and solution. Resolve apparent contradictions through justified deception or misunderstanding. Repair accidental conflicts at their source and update dependent passages. Check that no essential evidence remains DM-only. The [rubric](../evaluation/rubric.md) applies the same B/C weights to both games — themes 5, constraints and completeness 5, logic 7, fairness and solvability 5, playability and engagement 5, narrative 3.

## Report checklist (§8)

Use the exact question numbers Q1–Q7. The suggested length is 2,500–4,000 words excluding the generated game. Sections 8 and 9 do not prescribe a report file format, typeface, spacing or page count. The PDF edition uses `report.pdf` in place of `report.md`.

| Question | Evidence to prepare |
|---|---|
| Q1 Design philosophy | Game type, design principles, information established first and benefits of staged generation. |
| Q2 What makes it fun? | Repeatable interactions, competing incentives, changing beliefs and consequential choices. |
| Q3 Concept and themes | Start with the exact selected-theme line above. State the intended title, setting, genre, premise, tone, player experience, distinctive feature and each theme's role before generation. |
| Q4 Workflow | Diagram showing stage outputs, dependencies, order and repair path. Match the actual final Skill. |
| Q5 Consistency | Explain concrete checks for truth, time, location, relationships, clue access, deliberate lies, misleading evidence and correction across documents. |
| Q6 Evaluation | Run the Skill on at least three meaningfully different valid inputs. Preserve failures. Show a real noticeable issue, exact input, evidence, likely cause, Skill revision and later evidence of improvement or persistence. Apply §11 criteria. |
| Q7 Usage | Give enough detail for a new operator to run the package unaided. Include directory, required and optional fields, accepted values, defaults, example, expected structure, limitations, unsupported cases and important instructions. |

[Runbook](RUNBOOK.md) · [Index](../README.md)
