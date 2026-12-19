# Generation and evaluation

Apply [contract v1.1](../design/contract.md). Set 11 is fixed. The shadow play is one possible commission. Only the [Skill](../submission/jubensha/SKILL.md) and a JSON object go to the generating model. Use English throughout.

## One generation (§§4, 6–7, 12)

1. Validate the object, default omitted options and stop on errors. Derive stakes and test how removing each theme changes play.
2. Fix the hidden answer. Record events with F IDs, times, locations and witnesses. Check routes and possession.
3. Allocate objectives, leverage and secrets. Distinguish observation, belief and permitted deception. Prevent any single opening booklet from solving everything.
4. Work back to C cards. For each, specify holder, release, reliability, supported fact and an alternate release if needed. Make misleading evidence explicable.
5. Schedule discussion and adjudication. Resolve competing triggers, ties and silence. Give at least two reachable outcomes and score each role separately.
6. Draft the public overview, DM guide, private booklets, cards and sealed solution. Keep answers away from players until the agreed reveal.
7. Cross-check facts, timing, relationships, knowledge, access, deductions and theme use. Repair the earliest error, update dependent sections and check again.

## Evaluation inputs (§8 Q6, §10)

Run each in a fresh context in P3. Reserve T4 for an independent reviewer who keeps the themes and changes at least one other supported field.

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

### Invalid cases

Change one thing at a time in T1. Omit players, use 7, use the string "4", replace Double with another Candle, add blank tone, add an unknown key or require a single ending in premise. Expect a correction and no game. Exclude these from the three valid runs.

## Evidence and review

Keep input.md, unedited output.md and review.md under evaluation/<case>/<version>/ for each P3 run. Record date, model, Skill revision and exact input. Cite passage locations and mark criteria passed, failed or untested. Assess theme integration, constraints, completeness, consistency, fairness, solvability, playability, engagement and narrative quality.

- With only player-accessible materials, trace each inference from evidence to answer. Withhold one person's information and repeat. If a competing account survives, identify the missing observation.
- Walk two choices through adjudication and individual results. Check every role can change the discussion.
- Preserve original failures, explain likely causes, identify Skill changes and compare a rerun of the same input. Repeat earlier cases to detect regressions. If no material issue appears, add valid stress cases. Never invent a result.

[Index](../README.md)
