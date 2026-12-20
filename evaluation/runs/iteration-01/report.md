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
