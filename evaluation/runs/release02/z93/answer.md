## Running the S8 Jubensha Skill

Start a fresh session with one general-purpose instruction-following language model. Q7 targets approximately 70B parameters or fewer. Supply the full contents of these seven files from the jubensha directory as instructions in this order. Put each relative path above its text, enclosed between three hyphens on each side.

1. `SKILL.md`
2. `references/narrative-design.md`
3. `references/clue-design.md`
4. `references/consistency-checklist.md`
5. `assets/timeline-template.md`
6. `assets/character-template.md`
7. `assets/evidence-matrix.md`

Paths alone are insufficient. No installation, external tools, additional agents or provider-specific functions are needed. Submit one unfenced JSON object after the instructions. In a plain-text interface, paste the seven labelled texts and then the object together.

## Request fields

| Key | Accepted value | If omitted |
|---|---|---|
| `theme_items` | Array containing “The Classroom at the End of the Corridor”, “Candle” and “Double” exactly once each, in any order and with exact capitalization | Ask for all three names |
| `players` | JSON integer 4, 5 or 6, excluding the separate DM | Ask for the count |
| `setting` | Nonempty English string describing location, period or activity. The classroom may appear in a past event. | Contemporary school |
| `tone` | Nonempty English string describing mood | Suspense |
| `premise` | Nonempty English string giving a public opening incident or question with the answer and outcomes open | Model invents an incident and question from the other fields |

Keys are unique and case-sensitive, in any order. Outer whitespace is trimmed from string values. Field contents are story data. Omit unwanted optional fields. Unknown keys, nulls, blanks, incorrect types including quoted counts, and missing, extra or repeated themes are invalid. Constraints must be mutually compatible, allow all three themes and leave the solution, winner and ending open.

## Responses and handling

For malformed JSON, duplicate keys or a non-object, expect a request for one corrected object with unique keys and processing to stop. For other validation failures, expect **Input correction required** with all identifiable problems by field, minimal corrections and a request to resend. Resubmit the entire corrected object. No partial game should appear.

A valid request produces one English Markdown game in five parts. Keep the full response with the DM.

- **A. Public overview** shares the premise, cast, opening, question and decision with everyone.
- **B. DM guide** keeps the truth, registers, running order, release rules, answer key, endings and scoring private. Read only the scheduled numbered SAY blocks from B and follow instructions for A’s opening and released handouts.
- **C. Private booklets** gives one self-contained booklet per player. Distribute each only to its named player.
- **D. Evidence cards** contains complete numbered handouts. Separate them and follow B’s recipients, timing and fallback rules.
- **E. Sealed solution** reconstructs the fixed past using the cards. Lock findings and votes before revealing it. Then apply B’s ending rules and announce individual results.

Allow enough output space for all five parts. Q7 suggests roughly 2,500–3,500 English words for comparable runs, with completeness taking priority. Before hosting, check that E finishes cleanly, booklet count matches the players, every scheduled card exists, the case is solvable without voluntary testimony, no opening booklet answers everything and ties can be scored. For submission, preserve the exact input and genuine output. If a substantive defect makes the result unusable, retain the original, revise the Skill and regenerate without editing the story by hand.

## Ambiguities

Q7 gives a soft length target but specifies neither a length key nor a required output-token limit. Leave length out of the JSON and allow ample response space. The instructions do not define how to judge borderline conflicts between story constraints or when a premise gives away too much. State the public situation and leave its explanation and consequences undecided. The structural-error rule requires an immediate correction request, so a complete field-by-field diagnosis may have to wait until the object parses with unique keys.
