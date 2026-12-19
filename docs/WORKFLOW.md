# Generation and evaluation

Apply [contract v1.1](../design/contract.md). Set 11 is fixed. The shadow play is one possible commission. The [Skill](../submission/jubensha/SKILL.md) needs only a JSON request. The plain-prompt control runs separately. Use English throughout.

## One generation (§§4, 6–7, 12)

1. Validate the object, default omitted options and stop on errors. Derive stakes and test how removing each theme changes play.
2. Fix the hidden answer. Record events with F IDs, times, locations and witnesses. Check routes and possession.
3. Allocate objectives, leverage and secrets. Distinguish observation, belief and permitted deception. Prevent any single opening booklet from solving everything.
4. Work back to C cards. For each, specify holder, release, reliability, supported fact and an alternate release if needed. Make misleading evidence explicable.
5. Schedule discussion and adjudication. Resolve competing triggers, ties and silence. Give at least two reachable outcomes and score each role separately.
6. Draft the public overview, DM guide, private booklets, cards and sealed solution. Keep answers away from players until the agreed reveal.
7. Cross-check facts, timing, relationships, knowledge, access, deductions and theme use. Repair the earliest error, update dependent sections and check again.

## Evaluation inputs (§8 Q6, §10)

**Awaiting user approval.** After approval, follow the [experiment protocol](../evaluation/protocol.md). Each JSON block is the full request. Send only that block as data. Purpose and expectations stay with the coordinator. Every valid case requires English, all Set 11 items, an additional DM, one booklet per player, a discoverable invariant truth and player-driven endings. No reference story is prescribed.

The contract has no difficulty field. Compare the number of accounts, chronology and setting constraints as intended reasoning demands. Actual difficulty remains unmeasured. Do not insert a difficulty key or penalise failure to hit an unstated difficulty.

## Development set · T1–T3

These existing cases are visible to developers. Use for diagnosis, robustness across conditions and revision only. The P2 example is excluded.

### T1 · Minimal input

Expect four players, a contemporary school, suspense and an original premise. Check the defaults and distribution of secrets.

```json
{"theme_items":["The Classroom at the End of the Corridor","Candle","Double"],"players":4}
```

### T2 · Comedy away from campus

Expect five players. Check reordered themes, comic stakes and plausible evidence sources aboard a ship.

```json
{"theme_items":["Double","Candle","The Classroom at the End of the Corridor"],"players":5,"setting":"The first family open day on a cruise ship converted into a floating school","tone":"Absurd comedy","premise":"Two families have first-prize certificates for the only place in a taster class. Each family has proof that it won."}
```

### T3 · Isolated setting

Expect six active roles. Check solvability if one person withholds testimony.

```json
{"theme_items":["The Classroom at the End of the Corridor","Candle","Double"],"players":6,"setting":"A blizzard has trapped the last class of a village night school inside the school building.","tone":"Serious and restrained","premise":"As the school faces a merger, two surviving records of the closure vote give opposite results. Which record reflects the decision that night?"}
```

## Validation set · V1–V2

Designed in a separate context from a field-only brief. Use the same input bytes across conditions. Do not tune a candidate on these scores and still call them prospective results.

### V1 · Everyday dispute with partial defaults

Check a familiar five-player premise with setting and tone omitted. Expect a contemporary school, suspense and a meaningful way to compare the conflicting lists.

```json
{"theme_items":["The Classroom at the End of the Corridor","Candle","Double"],"players":5,"premise":"After rehearsal, the drama club finds two copies of its missing prop list on the teacher’s desk. Why do the copies disagree about who signed out the candle?"}
```

### V2 · Conflicting clocks and witnesses

Check six active roles, reordered themes, 1932 technology and a restrained melancholy tone. The two reports and clock mismatch must matter. Expect period-appropriate information that relates both accounts to the supper bell. This is a higher reasoning load by design.

```json
{"theme_items":["Double","The Classroom at the End of the Corridor","Candle"],"players":6,"setting":"A residential school on a remote island in 1932","tone":"Restrained, melancholy suspense","premise":"During a blackout, two groups report seeing the same pupil carrying a lit candle in different wings. The clocks in the two wings disagree, and each group places the sighting on a different side of the supper bell. How can the accounts be reconciled?"}
```

## Held-out set · H1

H1 replaces the former T4 placeholder. No input has been created. After the final freeze, a fresh designer supplies a valid new request, purpose and expectations. Keep the exact themes, vary a supported field and check novelty against the final and earlier inputs before generation. Never reuse the P4 example or a development case as unseen.

## Invalid cases · Separate diagnostic only

Change one thing at a time in T1. Omit players, use 7, use the string "4", replace Double with another Candle, add blank tone, add an unknown key or require a single ending in premise. Expect a correction and no game. Exclude these from the three valid runs.

## Evidence and review

Store exact requests, unedited responses, ratings, solver records and review notes following the [protocol](../evaluation/protocol.md). The [rubric](../evaluation/rubric.md) applies to valid games only. Keep invalid requests outside game scores. The [P2 walkthrough](../evaluation/p2/review.md) remains author evidence only.

[Index](../README.md)
