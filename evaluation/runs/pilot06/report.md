# Pilot06 | S1 vs S6 regression review

Exploratory Windows review of eight Qwen generations. One game per cell. SHA-256 checks cover each request against the manifest and each game and evaluator packet against the record. No live calls in this review. No changes to S1 selection.

The 30 binary R1 checks are internal, not official course grades. Counts of critical items can overlap. Separate first-seat blind solves and comparisons were not performed. This review uses local packet delivery rather than the registered POSIX auto-v1 workflow. Do not pool with earlier campaigns or treat familiar V3 and V4 as unseen tests.

| Trial | Model | Case | Arm | B1 | B2 | B3 | B4 | B5 | B6 | Total | Critical items | Words |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2713 | qwen3.6-27b | V3 | S1 | 5 | 4 | 3 | 1 | 4 | 3 | 20 | 3 | 3085 |
| 2763 | qwen3.6-27b | V3 | S6 | 5 | 3 | 2 | 0 | 5 | 3 | 18 | 5 | 3418 |
| 2764 | qwen3.6-27b | V4 | S6 | 5 | 4 | 3 | 1 | 5 | 3 | 21 | 3 | 3178 |
| 2714 | qwen3.6-27b | V4 | S1 | 5 | 4 | 4 | 1 | 4 | 3 | 21 | 3 | 4064 |
| 3513 | qwen4-35b-a3b | V3 | S1 | 5 | 4 | 2 | 1 | 4 | 3 | 19 | 2 | 8432 |
| 3563 | qwen4-35b-a3b | V3 | S6 | 5 | 3 | 1 | 1 | 4 | 1 | 15 | 4 | 9761 |
| 3564 | qwen4-35b-a3b | V4 | S6 | 5 | 3 | 0 | 2 | 4 | 3 | 17 | 2 | 9170 |
| 3514 | qwen4-35b-a3b | V4 | S1 | 5 | 3 | 3 | 2 | 4 | 3 | 20 | 2 | 7927 |

## Matched means

- 27B S1: total 20.5/30, B3 3.5/7, B4 1/5.
- 27B S6: total 19.5/30, B3 2.5/7, B4 0.5/5.
- 35B S1: total 19.5/30, B3 2.5/7, B4 1.5/5.
- 35B S6: total 16/30, B3 0.5/7, B4 1.5/5.

## Decision

Retain S1. S6 needs B3 >= 6 and B4 >= 4 in each game, no critical deductions and improvements on both means within each model. See each rating for evidence. No claim of statistical significance or model ranking.

## What changed

S6 lost three pairs and tied 27B V4. Its four scores averaged 17.75 versus 20 for S1. Theme integration remained 5/5 throughout S6. No S6 game passed B4.3. Making a clue public does not establish that it distinguishes rival actors. Both 27B S6 games met the soft length target while both 35B S6 games exceeded 9,000 words.

- [2763](2763/rating.json) gives the culprit a bystander's memory. [2764](2764/rating.json) establishes transfer without excluding an earlier swap.
- [3563](3563/rating.json) requires escape through a gap too small for a person. [3564](3564/rating.json) conflicts on both the disciplinary interval and witness location.

[Method and deviations](review-method.md) / [Campaign](campaign.md) / [S7 proposal](../../../docs/S7_PLAN.md). Each numbered folder contains input, unchanged output, audit and 30 verdicts. Run python -B evaluation/runs/pilot06/verify.py to recompute counts.
