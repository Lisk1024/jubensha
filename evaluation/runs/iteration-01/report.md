# Iteration 01 · Can the table reach the truth without the guide giving it away?

## Development

Three fresh S0 generations and three separate model gradings. See [configuration](campaign.md) and [attempts](runs.csv). The original P2 walkthrough was excluded. These are project rubric judgements, not official marks.

| Case | Game and review | Players | B1 | B2 | B3 | B4 | B5 | B6 | Total | Words |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [T1](n83/input.md) | [The Black Square at Bellweather](n83/review.md) | 4 | 5 | 5 | 7 | 5 | 5 | 3 | 30 | 3,520 |
| [T2](q46/input.md) | [One Berth in the Gravy Boat](q46/review.md) | 5 | 5 | 5 | 7 | 5 | 5 | 3 | 30 | 3,791 |
| [T3](z17/input.md) | [The Third Bell](z17/review.md) | 6 | 5 | 5 | 6 | 5 | 5 | 3 | 29 | 3,931 |

All three attempts completed. Both planned and completed means were 29.67/30. All exceeded the soft length target by whitespace count, including Markdown syntax. One game per request cannot establish stability across repeated samples. Two maximal scores leave little room to detect gains.

The mechanisms varied from thermal damage to an obscured signal to a double projection. All three still used a hearing, late public evidence and majority decisions. Repeated structure deserves scrutiny when assessing generalisation. T1 and T2 also leaned on numerous recordings. The evaluations found no critical failures.

## Development failure analysis for Q6

The selected [T3 input](z17/input.md) asks which of two conflicting school closure records is correct. It exposed both an item-level error and a hosting hazard.

1. **B3.6, minor, knowledge.** In [Mara's booklet](z17/output.md) the line “Now she wants your place at the desk” presents certainty. Eda says “You have applied for her desk job without telling her.” An ambition could be inferred without knowing of an application, but there is no stated source for Mara's certainty. The [grader](z17/rating-01.json) found a gap, not an impossible ballot. Likely cause — the generator checked incident facts while leaving personal relationships less constrained.
2. **Coordinator observation, major delivery risk.** In B the DM is told to “Read the decision and scoring procedure below aloud, omitting the individual tests.” Immediately beside the first two questions the procedure specifies the correct return, margin, actor and mechanism. A literal reading can spoil the entire deduction. A careful DM might infer those sentences are private. The role-level checks did not test the spoken script. Keep the original pass on B2.4 and B4 unchanged. This ambiguity is the most consequential practical reason for a repair.
3. **Length.** Repetition across the fact register, knowledge map and card schedule may contribute to overshoot. Word counting includes table markup. Treat length as an engineering observation, not an extra deduction.

The two T3 issues point to the same rerun under the predeclared selection rule. Test whether every character's initial certainty, including side relationships, has an accessible source. Read all pre-decision instructions literally and check for answers. Compare the grade as well as these two mechanisms. Fresh content can change the opportunities for a particular error.

## Intervention

The [S1 entry](S1/jubensha/SKILL.md) now calls three short guides and three blank templates. The [character record](S1/jubensha/assets/character-template.md) pairs claims with their sources and distinguishes inference from observation. [Audit steps 3–4](S1/jubensha/references/consistency-checklist.md) cover personal ties and a literal rehearsal of everything read to players. The guide requires numbered SAY blocks separated from the scoring key. The timeline and evidence tables support the movement and withholding checks. The narrative and clue guides encourage a decision natural to the setting and evidence with believable limits. No development story or worked answer appears in the package.

| Treatment | Instruction words | UTF-8 bytes |
|---|---:|---:|
| Ordinary prompt P | 173 | 1,125 |
| Original S0 | 1,588 | 10,254 |
| Modular S1 | 2,152 | 13,980 |

Counts include the common role text and wrapper and exclude the request. S1 adds 564 words (35.5%) over S0. It changes several instructions and the format simultaneously. Any observed difference compares complete packages. This design cannot attribute effects to individual templates.

## Same-input repair · T3

| Trial | B1 | B2 | B3 | B4 | B5 | B6 | Total | Words |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [S0 · The Third Bell](z17/review.md) | 5 | 5 | 6 | 5 | 5 | 3 | 29 | 3,931 |
| [S1 · The Winter Register](b29/review.md) | 5 | 5 | 6 | 5 | 5 | 3 | 29 | 4,265 |

Identical requests, one new game. B3.6 recovered. In S1, F9 separates Ruth and Len's shared exhibition promise from Ruth's private request. Jo's suspicion about Asa stays an inference. The host can read SAY 1–8 without revealing the private ruling. Neither original symptom recurred. This checks a new story, so it cannot show how the instructions would handle every instance of Mara's situation.

B3.3 lost one point. F2 puts assignment before practice while the agent's docket C4 puts the draw after practice. The likely source is two separately written accounts of activity inside the same timestamp. Both agree on the eventual posts. A future audit should check order *within* an event as well as its time. The total stayed flat and the new game grew by 334 words (8.5%). S1 remained locked for validation.
