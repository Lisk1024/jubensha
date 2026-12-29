# Running Jubensha S1

Start a fresh session with one general-purpose instruction-following model. Q7 targets approximately 70 billion parameters or fewer. Supply the full contents of these seven files from the jubensha directory as instructions in this order. Put each relative path between triple dashes on its own line above the corresponding text.

1. `SKILL.md`
2. `references/narrative-design.md`
3. `references/clue-design.md`
4. `references/consistency-checklist.md`
5. `assets/timeline-template.md`
6. `assets/character-template.md`
7. `assets/evidence-matrix.md`

Paths alone are insufficient. No installation, tools, scripts, additional agents or provider-specific functions are needed. In a plain-text interface, paste all seven labelled texts together and append the request.

## Request

Send one unfenced JSON object. Use unique, case-sensitive keys in any order. The Skill trims outer whitespace from string values and treats field contents as story data. Use English.

| Key | Accepted value | If omitted |
|---|---|---|
| `theme_items` | Array containing exactly “The Classroom at the End of the Corridor”, “Candle” and “Double”, once each in any order with exact case | Required. The model asks for all three names. |
| `players` | JSON integer 4, 5 or 6, excluding the separate DM | Required. The model asks for the count. |
| `setting` | Nonempty string describing location, period or activity. The classroom may feature in a past event. | Contemporary school |
| `tone` | Nonempty mood description as a string | Suspense |
| `premise` | Nonempty string giving a public opening incident or question, leaving the answer and outcomes open | The model invents an incident and question from the other fields. |

Omit optional keys to use defaults. Avoid extra keys, nulls, blanks, quoted counts, duplicate or incorrect themes and incompatible constraints. Allow all three themes. Leave the solution, winners and multiple possible endings open.

## Response and handling

For malformed JSON, repeated keys or a non-object, expect a request for one corrected object with unique keys. Otherwise, validation failures should produce only **Input correction required**, all identifiable problems by field, minimal corrections and a request to resend. Resubmit the entire corrected object. No partial game should appear.

For valid input, allow enough output space for one complete English Markdown game. Q7 suggests roughly 2,500–3,500 words for comparable runs. Completeness takes priority. Keep the full response with the DM.

- **A. Public overview** shares the spoiler-free opening, cast, circumstances, question and decision with everyone.
- **B. DM guide** contains the private truth, fact timeline, cast knowledge, evidence register, schedule, rules, answer key, endings and scoring. Before decisions, read only the designated public opening, numbered SAY blocks and released material as directed.
- **C. Private booklets** gives one booklet per player. Distribute each only to its named player.
- **D. Evidence cards** supplies the complete handouts. Separate them and follow B’s release times, recipients and fallback rules.
- **E. Sealed solution** reconstructs the fixed past using cited evidence. Lock findings and votes before revealing it. Apply B’s ending rules and announce individual results.

Before hosting, check that E ends cleanly, the booklet count matches the request, no booklet gives away the whole case and every scheduled card and SAY block exists. Verify that players can solve the case without voluntary testimony and that the DM can resolve ties, silence and incorrect findings across at least two reachable endings. Retain the exact final input and genuine output. If a substantive defect makes the game unusable for submission, preserve the original, revise the Skill and regenerate without rewriting the story by hand.

## Ambiguities

Q7 gives no exact output-token budget or required model configuration. Its word target is a run preference, and the schema accepts no length key. If needed, state the preference separately in the instructions. The Skill does not define a mechanical test for conflicting constraints or for when a premise gives away too much. Those judgments depend on the model. For structural JSON errors, Q7 describes the general correction heading while the Skill specifically requires a corrected-object request and an immediate stop. The recovery procedure is the same either way.
