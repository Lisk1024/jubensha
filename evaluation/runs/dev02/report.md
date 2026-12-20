# Supplemental P3b | S0 development results

This separate campaign started from 71bd27d. Repair suggestions and pending work below refer only to this sample. See [Iteration 01](../iteration-01/report.md) for the team’s completed comparison and S1 selection. Do not pool the scores.

Can the frozen Skill produce complete, playable mysteries with four, five and six players?

| Case | Trial | Status | B1 /5 | B2 /5 | B3 /7 | B4 /5 | B5 /5 | B6 /3 | Total /30 | Critical items |
|---|---|---|---|---|---|---|---|---|---|---|
| T1 | [L7C](L7C/review.md) | Complete | 5 | 5 | 4 | 1 | 5 | 3 | 23 | None |
| T2 | [B3Y](B3Y/review.md) | Complete | 5 | 5 | 6 | 5 | 5 | 3 | 29 | None |
| T3 | [M6P](M6P/review.md) | Complete | 5 | 5 | 5 | 1 | 5 | 3 | 24 | None |

Both planned and completed-only means are **25.33/30**. All three scheduled games in [dev02](campaign.md) completed, no partial, missing, refusal or no-game outcomes. Three earlier [provider rejections](../dev01/runs.csv) produced no model response and are excluded as infrastructure failures. [Attempt ledger](runs.csv).

One fresh same-model evaluator per game, 30 binary items each. SD undefined. Six completed calls, reported token counters {'input_tokens': 103256, 'cached_input_tokens': 9216, 'cache_write_input_tokens': 0, 'output_tokens': 39767, 'reasoning_output_tokens': 627}. Same-model bias and case variation limit interpretation. No paired comparator, repeatability test, blind solver, originality check or human playtest. These are internal R1 scores. Submission compliance and course marks remain unassessed.

## Q6 evidence

**First repair candidate: T1 B4.1.** Eight major deductions reflect overlapping evidence gaps in T1 and T3, plus one major spatial issue in T3 (nine major items overall). No critical findings. Apply severity, case order and item order before choosing a repair. An incomplete inference in a single game may reflect sampling variation.

| Trial and input | Failed IDs and evidence | Severity and effect | Cause hypothesis | Proposed change only | Matched rerun | Remaining risk |
|---|---|---|---|---|---|---|
| [T1](L7C/input.md) | [B4.1–4.4](L7C/rating-01.json) • [Rowan](L7C/output.md) says “Nobody entered or communicated with you.” | Major. C3–C5 become public after R2 and C7 in R3. C6 excludes visitors. C9 explains the doubled shadow. If Rowan stays silent no card excludes remote coaching. The required finding “Rowan alone without coaching” exceeds the evidence. | Physical access treated as communication access | For every required answer identify an unavoidable pre-vote source and test the strongest rival after removing each role's disclosures. Narrow the question if no discriminator exists. | Pending T1 | Check timing and all other scores again |
| T1 | B3.3, B3.4, B3.7 • F5 “16:10:30” versus C5 “16:10:24” | Minor. Kit returns to the camera field and door at 16:12:20 despite twelve metres between them. June's two captions also lack version history. | Repeated details drift | Compare every timestamp, sight line and caption with a single event record | Pending | Avoid false precision |
| [T2](B3Y/input.md) | [B3.5](B3Y/rating-01.json) • [Felix](B3Y/output.md) “all three of you” versus C4 “with two adults and a child” plus Felix | Minor. Arrival party count differs. The first family open day, two genuine certificates and single prize are preserved. C3–C4 and C6–C7 must become public. The ballroom recording excludes a repeat appearance by Felix. | Group count drift | Check named participants against stated counts | Not scheduled | Keep comic tone |
| [T3](M6P/input.md) | [B3.4](M6P/rating-01.json) • [C8](M6P/output.md) “He turned bodily away from the hatch.” | Major. Samuel keeps the smoky face towards his chest for Martin. Eleanor's position relative to the glass after the turn is underspecified. A side view is possible, so this is a gap rather than proven impossibility. | Body rotation conflated with plate orientation | Trace both faces and both observers before and after the turn | Not scheduled | Preserve the chipped corner |
| T3 | B3.6 • Arthur “You do not know its contents.” versus “his college employment offer” | Minor. Success text discloses the letter's contents. | Goal reveals private information | Check objectives against starting knowledge | Not scheduled | Keep objective actionable |
| T3 | B4.1–4.4 • “Was either official deliberately falsifying the count?” | Major. R3 forces C4–C9 public and releases C10–C12. The marks support 4–2 retention. Samuel can conceal his motive. Martin could knowingly report reversed headings while recording the marks accurately. | Observation treated as proof of intent | Separate count, handling and intent. Require independent evidence or allow an unresolved intent finding. | Not scheduled | Check silence and deception separately |

## Verification and limits

All games used the intended player counts and settings. T1 applies school suspense defaults, T2 uses the reordered themes in shipboard comedy and T3 keeps the isolated school vote serious. Each game contains A–E. Approximate whitespace counts including formatting were 5,057, 5,489 and 5,572, above the soft target. No trimming or score adjustments.

The three offline checks accepted all 90 rows. Of 521 quoted fragments, 517 matched after basic normalisation. Manual checks located the other four. T2 B4.5 and T3 B3.6 change nested quotation marks, T3 B1.2 omits the trailing C4 citation before the full stop, and T3 B2.3 joins two blockquote lines. No substantive mismatch found in those four. See individual reviews for raw counters and hashes. Q6 still needs an implemented revision and same-input evidence. No further phase authorised.
