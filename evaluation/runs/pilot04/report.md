# Pilot04 • S1 versus S4

**Keep S1.** S4 lost all four matched comparisons. Neither version meets the intended reliability standard. No promotion, submission or unseen test. This is an exploratory diagnostic on two familiar prompts. The models differ in thinking settings and token caps. One generation and one anonymous model rating per cell cannot establish a general parameter-size effect.

| Model | Case | Game | Words | B1 | B2 | B3 | B4 | B5 | B6 | Total /30 | Critical items | Rating |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 27B | V3 | [S1](2713/output.md) | 3245 | 5 | 3 | 5 | 2 | 4 | 3 | 22 | 1 | [R1](2713/rating.json) |
| 27B | V3 | [S4](2743/output.md) | 3491 | 5 | 4 | 3 | 1 | 5 | 2 | 20 | 4 | [R1](2743/rating.json) |
| 27B | V4 | [S1](2714/output.md) | 2738 | 5 | 3 | 4 | 1 | 4 | 2 | 19 | 2 | [R1](2714/rating.json) |
| 27B | V4 | [S4](2744/output.md) | 3437 | 5 | 3 | 3 | 0 | 4 | 3 | 18 | 4 | [R1](2744/rating.json) |
| 35B | V3 | [S1](3513/output.md) | 8991 | 5 | 4 | 3 | 1 | 4 | 3 | 20 | 5 | [R1](3513/rating.json) |
| 35B | V3 | [S4](3543/output.md) | 9120 | 5 | 4 | 1 | 1 | 5 | 3 | 19 | 3 | [R1](3543/rating.json) |
| 35B | V4 | [S1](3514/output.md) | 8699 | 5 | 3 | 2 | 1 | 5 | 3 | 19 | 1 | [R1](3514/rating.json) |
| 35B | V4 | [S4](3544/output.md) | 5348 | 4 | 2 | 3 | 0 | 4 | 2 | 15 | 7 | [R1](3544/rating.json) |

B1 theme, B2 constraints and completeness, B3 logic, B4 solvability and fairness, B5 engagement, B6 narrative. Every game has at least one critical finding. Critical items sum to 9 for S1 and 18 for S4. Several items can reflect one root cause. All eight endpoint responses ended with stop. All have the five functional content categories, including 2714 in JSON. Neither stop nor section presence proves playability. No truncation exclusions. All 35B games exceed the 2,500–3,500 word target. Counts include whitespace-separated markup.

| Model | S1 → S4 total | V3 / V4 delta | B3 /7 | B4 /5 | Critical items |
|---|---|---|---|---|---|
| 27B | 20.5 → 19.0 | −2 / −1 | 4.5 → 3.0 | 1.5 → 0.5 | 3 → 8 |
| 35B | 19.5 → 17.0 | −1 / −4 | 2.5 → 2.0 | 1.0 → 0.5 | 6 → 10 |

## Gate findings and Q6

All four S4 games fall below B3 ≥6 and B4 ≥4. Neither model improves either mean. The development gate fails even before blind review. Do not use historical S3 scores as another arm. Keep V3 and V4 for regression only.

- **27B V3, earliest failure.** S1 needs unforced disclosures to establish handedness and cheating. S4 improves the number of active roles but its Q2 key says Hale left before ignition. C2 does not establish that exit. Hale could light the candle before Kofi arrived. Q3 cannot rule out deliberate damage. A cooperative reconstruction cannot supply missing timestamps. On the silent route C1 and C5 alone also fail to establish the swap. Repair hypothesis: require a released observation of the relevant action with a source and interval, then try the rival against the literal card text before expanding the story.
- **27B V4.** S1's robe could have changed hands after borrowing. In S4 the opening Elara objective gives away shared presence, ratio error and the room mistake. Two signatures do not establish joint firefighting. A single rescuer with a witness fits. A twenty-minute burn lacks an anchored start. Preserve each role's investigation by testing the complete opening packet against the answer before writing win conditions.
- **35B V3.** S1 leaves independent sabotage by Yusuf possible. S4 attributes destruction to Yusuf via a marked lantern without proving exclusive use. Clara could strike the object and fall while leaving. The timing and routes conflict and the weapon discovery arrives too late. Q3 is absent from the spoken collection step. Correct the chronology, then trace each question through speech, evidence, answer and score.
- **35B V4.** S1 supports Ines presenting evidence but leaves backstage orchestration open. S4's biggest regression mixes inconsistent responsibilities, a recording dated outside the incident and a hidden assault claim. Vane could spill fuel alone. The vote is about a medal while the key demands five findings. A 3–2–1 split lacks a clear ruling. Require an explicit ballot for each scored fact and one fallback covering every vote distribution.

### Coverage audit

Conservative lower bounds only. Count a claim as unsupported when a required premise has no guaranteed source or its named discriminator fails. An alternative below means the uniqueness test failed, not that a complete consistent world has been proved. Exact route counts are unknown when the game omits a claim inventory or has conflicting release and decision rules. No unknown is counted as zero.

| Trial | Required evidence gaps in the adverse route | State or disclosure witness |
|---|---|---|
| 2713 | At least the handedness and destruction links depend on sharing. Denominator unclear. | Alibi check depends on a voluntary reveal. |
| 2743 | All 3 key questions lack guaranteed support under silence. Q2 and Q3 remain disputed even with cooperation. | At least one missing exit or observation transition. |
| 2714 | No public timer linkage or exclusive wearer evidence. No fixed factual inventory. | First seat knows his own alibi. A correct vote can bypass the mechanism. |
| 2744 | At least the division of labour remains unsupported. No atomic mandatory checklist. | At least one early answer leak and an unresolved time window. |
| 3513 | Exclusive actor and intent unresolved. Mandatory premise count unclear. | Conflicting receipt and confrontation order. |
| 3543 | At least 2 of 3 key questions unresolved, Q1 actor and Q3 witness. | Conflicting entrances and impact times. |
| 3514 | At least the joint plan lacks a decisive discriminator. Card timing depends on discussion. | Personal delivery and prior orchestration must be judged separately. |
| 3544 | At least 2 of 5 minimum claims unresolved, intentional ignition and third-party assault. | Recording date conflicts with event. Opening mentions a third attacker. |

## First-seat V4 diagnostics

| Route | Locked finding | Independent comparison |
|---|---|---|
| [27B S1 Al](2714/route.md) | [Bea](2714/finding.md) | [Correct vote](2714/comparison.md), incomplete account. Al's private location weakens his own claim. |
| [27B S4 Elara](2744/route.md) | [Both](2744/finding.md) | [Core supported](2744/comparison.md), joint rescue uncertain. Exclude from clean comparisons because the objective gives the answer. |
| [35B S1 Margery](3514/route.md) | [Ines](3514/finding.md) | [Presentation supported](3514/comparison.md), intent and possible assistance unresolved. |
| [35B S4 Croft](3544/route.md) | [None](3544/finding.md) | [Concealment supported](3544/comparison.md), assault and ignition incomplete. Conservative exclusion due to C5 timing and leaked third-party cue. |

The Croft reviewer accepted the limited packet as supplied. The coordinator keeps the predeclared qualification. Blind findings do not change R1 totals.

## Reproduction

[Registration](campaign.md) and [request hashes](requests.json). S1/S4 V3 and V4 input bytes matched. Reported Qwen usage: 23,096 prompt and 90,837 completion tokens, including provider accounting for thinking. No verified price. Two earlier 404 responses had no game. Eight successful calls used the user-specified Beijing workspace. One reviewer hit the Codex account limit before returning text. A fresh identical comparison after reset completed the last seat. Sixteen successful review roles, no new generation on resumption. The Windows transport amendment is logged separately.

Run python -B -X utf8 evaluation/runs/pilot04/verify.py from the extracted archive. The 240 R1 rows passed structural validation. A punctuation-normalised diagnostic found 1,307 matching quoted excerpts in games and two additional quotes from V4's request. Matching text cannot certify reasoning. No human playtest. Publication approved after local review. See the [S5 handoff](../../../docs/S5_PLAN.md).
