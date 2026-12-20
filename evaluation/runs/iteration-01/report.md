# Iteration 01 · Can the table reach the truth without the guide giving it away?

**Selected for P4 — [S1](S1/jubensha/SKILL.md).** On two validation requests it averaged 29.5/30, tied the plain prompt and exceeded S0 by 1.5 points. The selected version still produced a timing error. See [paired results](#paired-results) and the [failure register](#q6-failure-register).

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

## Validation design and observations

All six generations were delivered before grading started. Each received the same case bytes within a block. Each grader received only the common instruction, evaluator prompt, R1, request and one complete game. Distinct formatting could reveal the treatment. The [register](runs.csv) lists planned dispatch order. Event times denote delivery, so concurrent tasks can finish in a different order. No validation result influenced the S1 package.

**V1** requested five players and a missing prop list with two conflicting copies. Setting and tone were omitted. P used a cut signature, a fast copier clock and a ranked festival decision. S0 used automatic prints, a tape patch and a job nomination. S1 used a queue, a stand-in's travel fare and a separate referral. All three relied on a physical alteration to the signature area. The premise narrows the range of mechanisms. In S0 the DM's spoken questions sit next to unquoted answers. Reading just the quoted questions works. S1 separates them from the private key.

**V2** required six players, a remote island school in 1932, restrained melancholy, a blackout, discordant clocks and sightings on opposite sides of supper. P and S0 both named the island or school Greyling and used a reflection. P links the event to a petition and two bells. S0 uses a memorial and one unheard bell. S1 has a second bearer signalling to a child. Recurrent names and meeting structures are worth tracking. These matched inputs cannot substitute for an originality review against a future submission.

### Paired results

Each link opens the review, raw game, exact input and thirty evidence rows. B1–B6 follow [R1](../../rubric.md). Every trial below completed, had one rating and had zero critical findings.

| Case | Arm | Trial | B1 /5 | B2 /5 | B3 /7 | B4 /5 | B5 /5 | B6 /3 | Total /30 | Words |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| V1 | P | [r74 · The Classroom at the End of the Corridor](r74/review.md) | 5 | 5 | 6 | 5 | 5 | 3 | 29 | 3,496 |
| V1 | S0 | [a61 · A Light for the Second Girl](a61/review.md) | 5 | 5 | 5 | 4 | 5 | 3 | 27 | 4,014 |
| V1 | S1 | [j08 · The Last Light Home](j08/review.md) | 5 | 5 | 6 | 5 | 5 | 3 | 29 | 4,127 |
| V2 | S1 | [c55 · The Bed by the Stove](c55/review.md) | 5 | 5 | 7 | 5 | 5 | 3 | 30 | 4,150 |
| V2 | S0 | [k33 · The Light at Greyling](k33/review.md) | 5 | 5 | 6 | 5 | 5 | 3 | 29 | 3,975 |
| V2 | P | [m91 · The Four Minutes of Grace](m91/review.md) | 5 | 5 | 7 | 5 | 5 | 3 | 30 | 3,662 |

| Case | P | S0 | S1 | S0 − P | S1 − S0 | S1 − P |
|---|---:|---:|---:|---:|---:|---:|
| V1 | 29 | 27 | 29 | −2 | +2 | 0 |
| V2 | 30 | 29 | 30 | −1 | +1 | 0 |
| Mean | 29.5 | 28 | 29.5 | −1.5 | +1.5 | 0 |

**Decision — select S1 for P4.** S0 and S1 each have zero validation games with critical failures. S1 has the higher mean. The tie preference for S0 does not apply. P is ineligible for selection and tied S1 on both requests. This experiment shows no scoring advantage over the plain prompt. S1 also averaged 4,138.5 words per validation game, versus 3,994.5 for S0 and 3,579 for P. The cost and recurring timeline errors matter when deciding how much further complexity to add.

### V2 blind solving

Each solver saw only one listed player's booklet and that player's scheduled information through the questions. Each comparison used a different fresh session after the finding was hashed. See each review for the ordered text, release trace and locked finding. A match means the comparison reviewer found support for that part of the solution.

| Arm and review | First seat | Truth | Cause | Motive | Mechanism | Timeline |
|---|---|---|---|---|---|---|
| [P](m91/comparison.md) | Agnes Bell | Match | Match | Partial | Match | Match |
| [S0](k33/comparison.md) | Nell Wade | Match | Match | Match | Match | Match |
| [S1](c55/comparison.md) | Nell Vale | Match | Match | Match | Partial | Match |

- P recovered the 17:57 filing, 17:58 reflection and the intention to leave the island. The silent packet never explicitly joins “Marian” and “Miss Kerr”. Introductions at the table could do so.
- S0 recovered the mirrored stumble at 17:59 and the purpose of the light. The later gong test only establishes what could happen with closed doors. The solver appropriately left their actual position open.
- S1 distinguished Nell in West at 17:59 from Meg in East at 18:01 and decoded the reassurance signal. The evidence did not uniquely identify the waived challenge or the book used to screen the flame. The private Q3 key only needs the disguise, lit pass and three signals. Withholding Meg's account therefore leaves a solvable scored route.

The two Nells already knew their own movements. Agnes was an observer. These are unequal information advantages. The comparison reviewers found no apparent leakage. A single silent path cannot measure social play or the experience of every seat. No blind verdict altered an R1 point.

## Q6 failure register

All eight scored deductions were minor. The hosting concern was a separate coordinator finding. The proposed checks for validation issues are suggestions for a later experiment. No validation case triggered edits or retries.

| Trial and input | Item and evidence | Severity and effect | Likely cause | Change or proposed check | Same-input result | Remaining risk |
|---|---|---|---|---|---|---|
| [z17 · T3](z17/review.md) | B3.6 “Now she wants your place” vs “without telling her” | Minor, unsupported certainty | Personal knowledge skipped | S1 sources personal claims | [b29](b29/review.md) +1 on item, 0 total | New story |
| [z17 · T3](z17/output.md) | Host “Read the decision and scoring procedure below aloud” includes “Require Eda's KEEP” | Major delivery risk, potential spoiler | Mixed question and key | S1 rehearsal and SAY blocks | b29 key separated, no score adjustment | DM still controls distribution |
| [b29 · T3](b29/review.md) | B3.3 “Both practise” vs “Practice completed together at desk. Lots drawn.” | Minor, event order | One timestamp masks substeps | Check ordering inside F2 | −1 on item, 0 total vs z17 | No further rerun |
| [r74 · V1](r74/review.md) | B3.3 “In the same interval” to “4:20:00” vs “4:19:10” | Minor, camera windows | Overlap treated as equality | Compare endpoints | No rerun | Both cover 4:18:12 |
| [a61 · V1](a61/review.md) | B3.6 “Ren’s gone down to props again.” | Minor, prior knowledge missing | Presupposed earlier visit | Source implied memories too | No rerun | C7 arrives later |
| [a61 · V1](a61/review.md) | B3.7 “blank list” vs “Bridge key already entered” | Minor, initial sheet differs | Empty cell generalised to form | Compare first recorded state | No rerun | Candle cell agrees |
| [a61 · V1](a61/review.md) | B4.5 “I haven’t put a penny of my own at risk” vs “guaranteed refunds personally” | Minor, hidden incentive | Refund rule omits guarantor | Check each permitted lie before voting | No rerun | Main event still solvable |
| [j08 · V1](j08/review.md) | B3.4 “foyer contains the issue shelf, box and copier” vs “Office, clerk” | Minor, recovery route short by two minutes | Work location confused with box location | Rehearse staff routes and object transfers | No rerun | Card C8 timing remains tight |
| [k33 · V2](k33/review.md) | B3.1 “surname” vs “first name had one n or two” | Minor, errand intent | Inconsistent naming | Match the precise field being checked | No rerun | Full name survives |

## Evidence limits and cost

- All 10 planned games had the five functional parts. Development 3/3, repair 1/1 and validation 6/6. Zero partial games, refusals, outages, missing ratings or retries. Completed-only and planned means coincide for each set and arm. Ten raw JSON arrays contain 300 item judgements. One grader per game leaves sample SD undefined and no inter-rater estimate.
- The coordinator checked cited passages, disputed facts, release paths and decision examples. A text scan compared quoted fragments after folding case, whitespace, emphasis and selected typography. Reviews flag nonliteral wording, including the change of pronoun in k33 and shortened line in r74. Text matching alone cannot validate a judgement. Original ratings were retained.
- Ten generations, ten ratings, three solves and three comparisons used 26 fresh contexts. The 10 games contain 38,931 whitespace-delimited words including Markdown syntax. Nine exceeded the soft 3,500 target. All role messages totalled 536,375 UTF-8 bytes in and 511,524 out, excluding the transport envelope and receipts. Model token counts, hidden reasoning, billing and effective runtime are unavailable. Work overlapped and was resumed after a pause.
- All roles used the same inherited model. Shared biases, near-ceiling results, one draw per pair and only two validation requests limit inference. The R1-T transport used a shared filesystem without role-specific access controls. No exposure was reported or detected. The records establish message contents, not access isolation. The [campaign](campaign.md) explains how to verify saved evidence.
- All inputs and unedited responses are retained. No provenance penalty was applied. Formal submission compliance, originality against P4, portability to a model around 70B or smaller, human play and held-out generalisation remain untested. Reusing V1 or V2 to tune a revision would make those results exploratory for that revision.
