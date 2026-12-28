# Pilot07 | S7 dual-model initial test

**Keep S1. S7 fails Stage A.** One win and three losses on familiar inputs. No S7 game reaches either B3 ≥6/7 or B4 ≥4/5. All eight fail B4.3 (exclude the strongest rival). No promotion, fresh P3d validation, repeat draws or ablations in this run.

[Plan](../../../docs/S7_PLAN.md) · [Frozen campaign](campaign.md) · [Exceptions](events.md) · [Dispatch log](review.md) · [Packet hashes](packets.json)

## Matched results

Internal R1 scores out of 30. Eight scheduled, eight complete with A–E and normal stop, zero partial, empty, missing or retried. Completed and scheduled means coincide. Seven exceed the 2,500–3,500 word target. Critical rows overlap. Trial links open accepted ratings. See the same folder for output.md and record.json.

| Trial | Case | Arm | B1 | B2 | B3 | B4 | B5 | B6 | Total | Words | Critical rows |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [2713](2713/transcription.json) | V3 | S1 | 5 | 4 | 4 | 2 | 4 | 2 | 21 | 4042 | B3.6, B4.3, B5.1 |
| [2773](2773/rating.json) | V3 | S7 | 5 | 4 | 3 | 0 | 5 | 2 | 19 | 4265 | B3.3, B4.1, B4.2, B4.3, B4.4 |
| [2714](2714/rating.json) | V4 | S1 | 4 | 4 | 3 | 1 | 5 | 3 | 20 | 2783 | B4.1, B4.2, B4.3 |
| [2774](2774/rating.json) | V4 | S7 | 4 | 4 | 1 | 1 | 3 | 3 | 16 | 3940 | B3.3, B4.1, B4.2, B4.3 |
| [3513](3513/rating.json) | V3 | S1 | 5 | 3 | 1 | 0 | 4 | 3 | 16 | 7716 | B3.3, B4.1, B4.2, B4.3 |
| [3573](3573/rating.json) | V3 | S7 | 5 | 4 | 3 | 0 | 5 | 2 | 19 | 7703 | B4.1, B4.2, B4.3 |
| [3514](3514/rating.json) | V4 | S1 | 5 | 3 | 2 | 1 | 5 | 3 | 19 | 7735 | B2.3, B4.1, B4.3 |
| [3574](3574/rating.json) | V4 | S7 | 5 | 3 | 2 | 1 | 4 | 3 | 18 | 8770 | B2.3, B3.3, B3.5, B4.1, B4.3 |

| Model | S1 → S7 | Δ V3 / V4 | B3 mean | B4 mean | B5 mean |
|---|---|---|---|---|---|
| Qwen3.6-27B | 20.5 → 17.5 | −2 / −4 | 3.5 → 2 | 1.5 → 0.5 | 4.5 → 4 |
| Qwen4-35B-A3B | 17.5 → 18.5 | +3 / −1 | 1.5 → 2.5 | 0.5 → 0.5 | 4.5 → 4.5 |

35B gains on V3 include narrative fit and agency. Neither model improves both required means. The 35B V4 grade has a delivery exception. Even excluding it, each of the other three S7 trials independently fails the gate. One sample per cell cannot establish stable model differences or isolate the effect of wording, length or reasoning settings.

## Evidence and question depth

- 27B V3. S1 booklets disclose the thief before the accusation and Marcus could have planted the scarf. S7 asks for name, method and motive plus a separate exhibition decision. C2 needs 40–50 minutes of heat but F2–3 allow 15. The purchase and preservation notes cannot identify the user. Omar could have kept access. More questions increase the proof burden.
- 27B V4. S1 permits an accidental curtain fire during authorised disposal. Only the medal is voted on. S7 separates attribution from distribution but reduces the finding to three categories. F2 extinguishes the light before F3 projects its shadow. C4–5 support an optical possibility without excluding a helper outside the frame. Private text gives away both answer and mechanism. Agency drops from 5 to 3.
- 35B V3. S1 alarm times conflict and Yusuf could have moved his candle accidentally. S7 separates naming the starter from reporting the event. Exit and tip times drift. Checkout does not prove exclusive access, alteration of the key or who ignited the rag. Victor could frame Thomas. Five agency points coexist with dependence on disclosures.
- 35B V4. S1 asks three written questions before the award. Wax cannot distinguish a blow from a startled drop. S7 retains the dinner tone but three booklets claim two standing places. The key date shifts and the witness arrives after the act she sees. Missing inventory cannot date removal or exclude accident. The oral questions allow deception and only the social award binds. The actor has privileged knowledge, while the public cannot establish who sent the note.

## V4 first-seat checks

| Route | Locked finding and independent comparison | Limit |
|---|---|---|
| [Arthur](2714/route.md) | [No One](2714/finding.md) · [partial reconstruction](2714/comparison.md) | His own admission supports responsibility. Joint intent and ignition unresolved. |
| [Elara](2774/route.md) | [Solo](2774/finding.md) · [optics supported](2774/comparison.md) | Her goal states the answer. The unknown-facts line leaks more. A supported explanation need not be unique. |
| [Margaret, S1](3514/route.md) | [Rescuer and papers](3514/finding.md) · [anonymity incomplete](3514/comparison.md) | Full C4 release disputed. Even this generous route leaves uncertainty. |
| [Margaret, S7](3574/route.md) | [Withdraw](3574/finding.md) · [actor and motive](3574/comparison.md) | Her own account supplies the act. The tool remains implicit and withdrawal is discretionary. |

No clean demonstration of unique public deduction. Before repeating, test whether a non-actor can eliminate a named rival from guaranteed evidence and verify event durations and object states against the actual cards. Keep the registered first seat for comparability. Any additional seat requires prospective registration.

From repository root run `python3 -B evaluation/runs/pilot07/verify.py` and from this folder run `sha256sum -c SHA256SUMS`. Mechanical checks cover byte identity and score structure. Interpretive judgments remain reviewable in the ratings and comparisons.
