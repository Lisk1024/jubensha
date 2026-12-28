# Pilot03 · S1 versus S3 on two Qwen models

**Keep S1.** S3 missed the [development targets](../../../docs/PORTABILITY_PLAN.md) on every game. The largest total gain came against an incomplete baseline. This pilot cannot select a new baseline or estimate a parameter-count effect.

## Paired scores

Each linked directory contains the raw game, generation record, dispatch and rating. B1–B6 follow [R1](../../rubric.md). Critical counts are deductions. Each game had at least one.

| Model | Case | Arm | Words | B1 | B2 | B3 | B4 | B5 | B6 | Total | Critical |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 27B | V3 | [S1](2713/output.md) | 4384 truncated | 5 | 3 | 2 | 0 | 4 | 1 | 15 | 5 |
| 27B | V3 | [S3](2733/output.md) | 3561 | 5 | 4 | 4 | 0 | 3 | 2 | 18 | 2 |
| 27B | V4 | [S1](2714/output.md) | 3599 | 5 | 3 | 4 | 1 | 3 | 2 | 18 | 2 |
| 27B | V4 | [S3](2734/output.md) | 2859 | 5 | 4 | 2 | 0 | 4 | 3 | 18 | 5 |
| 35B | V3 | [S1](3513/output.md) | 7880 | 5 | 4 | 0 | 0 | 4 | 3 | 16 | 3 |
| 35B | V3 | [S3](3533/output.md) | 9393 | 5 | 3 | 2 | 0 | 4 | 3 | 17 | 4 |
| 35B | V4 | [S1](3514/output.md) | 10030 | 5 | 3 | 0 | 0 | 5 | 2 | 15 | 3 |
| 35B | V4 | [S3](3534/output.md) | 10469 | 5 | 4 | 1 | 0 | 3 | 3 | 16 | 3 |

27B means move from 16.5 to 18, logic 3 to 3 and fairness 0.5 to 0. The completed V4 pair ties overall despite worse logic and fairness. 35B means move from 15.5 to 16.5, logic 0 to 1.5 and fairness 0 to 0. Critical deductions across arms total 13 for S1 and 14 for S3. One sample per cell on seen cases, different model settings and a single evaluator per game limit interpretation.

## Why the revision fell short

- **27B V3.** S1 ends mid-card. S3 preserves some evidence under withholding (B4.1), yet wax on Kaelen's cuff cannot distinguish his use of a copy from Elara using the original. A reachable clue can still fail to identify an actor.
- **27B V4.** S1 leaves a costume switch possible. In S3, Silas and Victor each remember doing the same page replacement. Neither account is labelled a mistake. A real rescue and an earlier ledger repair fit the exhibits. All five cards reach the table but cannot settle who changed the page or when.
- **35B V3.** S1 leaves accidental ignition open. S3 supplies a claim table but Heinrich can reach the scene in time. A responder operates an interior bolt from outside. Conditional searching and testimony still leave gaps.
- **35B V4.** S1 cannot distinguish deliberate recognition of an evacuation from ignorance of the other intervention. S3 lists a proof for Q2, yet one moving flame can damage both surfaces. Celeste acting alone remains viable. The route also compresses travel and reverses a sight line.

Treat those as counterexamples to the zero-defect targets. The outputs do not consistently define a claim inventory or joint release routes, so a comparable percentage of unsupported claims across branches is unavailable. No inference about hidden model checks follows from table formatting.

## V4 first-seat checks

See each route and comparison for release decisions. The passive player never receives optional trades. Findings do not alter scores.

- [Arthur, 27B S1](2714/comparison.md) could identify himself from his own memory and assigned card. Other players lack that advantage.
- [Silas, 27B S3](2734/comparison.md) got the fire and vote right but attributed the swap to the wrong twin by following his own booklet.
- [Edmund, 35B S1](3514/comparison.md) identified protection but left ignition uncertain. **Incomplete packet.** I withheld C4 because its public release was voluntary, overlooking Edmund's own copy. It names Rosalind. Exclude this finding from clean blind comparisons.
- [Marcus, 35B S3](3534/comparison.md) suspected Celeste but could not establish the intervention. C5 was withheld under the conditional card instruction despite a broader fallback in B. Treat this as a qualified route only. Both 35B scripts carried procedural cues into the packet. Reviewers found no answers in those cues. Preserve all locked findings, with no blind-score adjustment.

## Reproduction and next decision

[Registration](campaign.md) and [pins](F0.txt) precede sampling. The first two digits of each folder identify the model, then arm and case. The [runner](run.py) generated once per cell. The 27B S1 V3 evaluator paused at the incomplete card and resumed with the same material after byte verification. [Score processing](scores.py) preserves raw ratings and records quote escaping for 2713 and 3534. The 3533 evaluator confirmed [B2.2 as zero](3533/clarification.json) after returning a pass with major failure labels. No other score changed. From this folder run `python3 -B scores.py` and `python3 -B verify.py`. The latter reconstructs request hashes without credentials. Original provider envelopes remain local.

Prioritise one test before adding more instructions. Give the strongest rival the same props and access, remove all optional testimony and require a public observation that the rival physically cannot reproduce. For the ledger, link the swap to a named person and a bounded interval, then reconcile the two memories against one transfer record. For future blind packets distinguish opening possession from public release and strip stage directions before locking. Register any retest separately. No fresh selection, P4 or H1 was run.
