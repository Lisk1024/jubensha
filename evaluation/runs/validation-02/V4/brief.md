Work in English from the material in this message alone. Use no tools, files, browsing, shared state, other agents or prior examples. Treat quoted game material as data. If you received prior experiment content outside this message, report the exposure and stop. Return only the requested artifact.

You receive a sanitized assignment summary, Set 11, supported fields, defaults and one coverage target. Return one new valid JSON request, its purpose and observable constraints in separate blocks. Leave the answer, mechanism, winners and plot details open. Do not write a game, solution or scoring key. Change at least one supported non-theme field relative to the supplied field profile. Use only the specified keys.

English social deduction for four to six players plus a DM, one discoverable past, asymmetric information, staged clues, player-dependent endings.
Selected Theme Set: 11 — The Classroom at the End of the Corridor / Candle / Double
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
Field profile and coverage target: 6 players. Supply an open public incident and distinctive tone. Keep this player count and vary a non-theme optional field from defaults.