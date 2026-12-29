English social deduction for four to six players plus a DM, one discoverable past, asymmetric information, staged clues and player-dependent endings.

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

Supported field profile for comparison: five players. Coverage target: choose a different legal player count and a fresh inland urban setting outside the transport sector, keeping the hidden answer open.
