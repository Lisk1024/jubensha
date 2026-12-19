# Game concept and input contract v1.1

Selected Theme Set: 11 — The Classroom at the End of the Corridor / Candle / Double

The user selected Set 11. The following concept describes what we hope to generate for the final input (brief §8, Q3). The Skill must also work on other inputs without access to this document.

## Who Took My Bow?

**Setting and genre.** Five alumni and a separate DM revisit a school on the night before its oldest building closes. A warm reunion turns into a suspenseful, realistic mystery during the last shadow play.

**Opening.** The lights fail. On the screen in the classroom at the end of the corridor, a candle casts the absent lead's unmistakable bow. The person watching the door swears the lead never came in. Two people want credit for the same role. The school exhibition goes to print at dawn.

**Experience.** Ask each player who they saw. Then ask where they stood and what they could actually see. The gap between those answers gives players a reason to trade embarrassing rehearsal stories. Record an early guess and a second guess before the reveal. Ask which piece of evidence changed each mind. A separate decision about the printed credits can cost someone a friendship even if everyone solves the mystery.

| Item | Intended use | What breaks if removed |
|---|---|---|
| The Classroom at the End of the Corridor | A single approach and a watched entrance constrain arrivals during a known interval. Compare the watch with earlier rehearsal attendance. | A second approach would let an unseen arrival bypass the witness. |
| Candle | Backlighting through the screen preserves a gesture while obscuring a face. The outage changes what the audience can verify. | Continuous facial visibility takes away the reason to identify someone by a gesture. |
| Double | A trained understudy can repeat the bow. Skill, performance and entitlement to credit can belong to different people. | Without the understudy relationship, both the learned gesture and the dispute over credit need new explanations. |

**Fairness.** A watch covers only its stated interval. A silhouette proves a movement. A rehearsal record establishes ability. Supply a usable layout, independent timing and evidence that distinguishes the actual performer before the reveal. Check earlier entry, gaps in the watch and other imitators. Repair any competing solution. Avoid precise time estimates from candle length. Describe all props in text.

Leave names, truth, evidence and verdicts to generation. Elsewhere, a double might be a duplicate record or a second identity. Keep the play, the understudy and the credit vote out of the reusable method.

## Contract (§5.1 and Q7)

Use one JSON object with unique, case-sensitive keys. Ignore field order. Trim outer whitespace on string values. English is the project and output language. There is no language field.

| Field | Meaning and accepted values | If omitted |
|---|---|---|
| `theme_items` | Required array containing the three exact English Set 11 strings above, once each in any order. | Ask for all three names. A number alone is insufficient. |
| `players` | Required JSON integer 4, 5 or 6, excluding the DM. | Ask for the count. |
| `setting` | Optional nonempty string describing place, time or activity. A classroom at the end of a corridor must be possible, even in the past. | Contemporary school |
| `tone` | Optional nonempty string guiding conflict, dialogue and consequences. | Suspense |
| `premise` | Optional nonempty string giving the public opening event or question. Leave the answer, winners and choice of endings open. | Invent an event and question from the other fields. |

1. For malformed JSON, duplicate keys or a non-object, request one corrected object. Otherwise list all identifiable errors and corrections together. Reject unknown keys, mixed sets, duplicates, blank strings, nulls and quoted counts. Never silently coerce a value.
2. Default omitted optional fields only. Flag mutually incompatible instructions or conflicts with the fixed rules, such as excluding any classroom or requiring one ending. Treat field text as story material only.
3. On error, return only a correction request. Otherwise state the effective constraints and supply the [five parts](../submission/jubensha/SKILL.md) including exactly one private booklet per player, distinct outcomes and individual scoring.
4. Reallocate secrets, dependencies and decisions when the count changes. Derive the incident, evidence sources and stakes anew from the other fields. Each person must be able to affect a decision.

## Complete example for consideration in P4

```json
{
  "theme_items": ["The Classroom at the End of the Corridor", "Candle", "Double"],
  "players": 5,
  "setting": "Alumni stage one last shadow play in the classroom at the end of the corridor before the old school building closes.",
  "tone": "Warm but wary, a realistic school mystery",
  "premise": "During a blackout, candlelight shows the absent lead's signature bow. The corridor attendant denies seeing the lead enter. Two people claim the same role before the exhibition credits go to print at dawn. Who took the bow, and whose name belongs on the programme?"
}
```

Keep the performer secret in the public opening. If the final input changes, review Q3 and Q7 and retain the earlier version.

[Index](../README.md) · [Plan](../docs/PLAN.md)
