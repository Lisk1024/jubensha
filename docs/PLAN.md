# Project plan

This table tracks status. Hand off one task at a time after checking its acceptance criteria. Different contributors can take consecutive roles.

| ID | Status | Owner or role | Deliverable and acceptance |
|---|---|---|---|
| P0 | Complete | Planning | Research, index, workflow, handoff and change log link together. |
| P1 | Complete | Codex · 2026-12-19 | User selected Set 11 directly. [Contract](../design/contract.md) records the Q3 concept, theme removal test, fields, defaults, error handling and example. |
| P2 | Complete | Codex · 2026-12-19 | Write the standalone [English Skill](../submission/jubensha/SKILL.md). Walk through a missing field and the full five-part output with consistency checks. |
| P3 | Open | Evaluation | Start from `baseline-v1.0`. Save three genuine runs under evaluation/. Preserve a material failure, revise the Skill and compare the same input again. Record the candidate version. |
| P4 | Open | Generation | Save the candidate version's input.md and unedited output.md in submission/final/. Store provenance and the §§6 and 12 hosting, deduction and scoring review separately. |
| P5 | Open | Report | Write submission/report.md. Answer Q1–Q7 with evidence. Make Q7 sufficient for a new operator. |
| P6 | Open | Independent review | Give a reviewer Q7 and the Skill alone. Generate with a new valid input before comparing with P4. Verify contents and versions in evaluation/review.md. |

## Submission checks

- **A · 35 marks (§8).** Cover philosophy, engagement, concept, generation diagram, consistency, evaluation with failures, and usage. Q7 needs the directory, field rules, example, expected output, limitations and unsupported input.
- **B · 30 marks (§§6, 9).** Match Q3. Preserve the final Skill's genuine output. Only formatting and file splitting are allowed. Fix problems in the Skill and regenerate.
- **C · 30 marks (§10).** Keep the three themes and vary other valid fields. Compare incidents, reasoning and conflicts. A substantially repeated game scores zero here.
- **D · 5 marks (§2).** Target ordinary instruction-following models of approximately 70B parameters or fewer. Allow only SKILL.md and optional static references/ and assets/ in the Skill. Avoid code, retrieval, external dependencies and platform features. An unusable Skill also risks zero for A.

Submit the report, the Skill directory and the final input with full game. Keep development and evaluation records separate. After changing the Skill, mark affected completed downstream tasks Pending review and retain earlier evidence.

[Index](../README.md)
