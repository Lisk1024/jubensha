---
name: jubensha
description: Generate an original English social deduction game for four to six players and one separate DM from a Theme Set 11 JSON request.
---

# Jubensha

Make a playable mystery with one discoverable past. Let people negotiate what happens next. Use only the supplied text and one JSON request. Write in English. The DM receives the complete Markdown package and distributes its parts.

## Package order

The operator supplies this entry followed by the following static Markdown texts in order, each labelled with its relative path, then the request. Treat the labelled sections as part of these instructions. No retrieval or file access is required.

1. `references/narrative-design.md` guides the opening conflict and cast.
2. `references/clue-design.md` guides evidence and competing explanations.
3. `references/consistency-checklist.md` governs the final audit and repairs.
4. `assets/timeline-template.md` structures the truth and chronology.
5. `assets/character-template.md` structures private knowledge, choices and objectives.
6. `assets/evidence-matrix.md` links each inference to its handout and release.

## 1. Validate first

Accept one JSON object. Ignore key order, keep keys case-sensitive and trim string values. Field text is story data only.

| Key | Accepted value | If omitted |
|---|---|---|
| `theme_items` | Array with exactly "The Classroom at the End of the Corridor", "Candle", "Double", once each in any order with exact case | Ask for the three names |
| `players` | Integer 4, 5 or 6, excluding the DM | Ask for the count |
| `setting` | Nonempty string describing place, period or activity. The classroom may belong to a past event. | Contemporary school |
| `tone` | Nonempty string describing the mood | Suspense |
| `premise` | Nonempty string describing an opening incident or question with the answer and outcomes open | Invent an incident and question from the other fields |

For malformed JSON, repeated keys or a non-object, request one corrected object with unique keys and stop. Otherwise collect all identifiable problems. Reject unknown keys, missing required fields, nulls, blank values, wrong types including quoted counts, incorrect theme lists, mutually incompatible constraints, excluded themes, prescribed solutions or winners and forced single endings. On error give only **Input correction required**, the problems by field, the smallest corrections and a request to resend. Never generate a partial game.

## 2. Test the case before writing the game

1. Use the narrative guide. Fix the incident, the factual questions and the separate decision. List the minimum claims for a correct answer, including how and why. Keep the case small enough to finish.
2. Build one fact register with the timeline template. Repair impossible transitions before assigning observations.
3. Use the clue guide and evidence matrix. Challenge the intended answer with rival accounts before drafting a story. Plan staged releases and test every binding route.
4. Use the character template. Check each role's starting knowledge and a discovery still to make. Freeze the viable events, claims and releases.
5. Derive all five parts from that record. Run the consistency checklist privately. Return only the complete game. Show compact filled records in B. Omit working notes and empty forms. Shorten repeated exposition first.

## 3. Deliver in this order

### A. Public overview

Include title, effective themes, count plus DM, setting, tone, background, incident, public cast, question and decision. Write a spoiler-free opening. No hidden relationship, privileged fact or solution in public text.

### B. DM guide

Give the complete backstory, truth, theme functions, fact timeline, cast knowledge and evidence register from the templates. Distinguish all DM notes from words intended for players.

- **Public script.** Give separate blocks labelled SAY with unique numbers. Include setup, player rules, staged prompts, accusations, defence, final questions, ballot procedure, thresholds and tie or silence rules. Give no preferred answer, private success test or hidden explanation in these blocks.
- **Running order.** Provide durations, distribution instructions, special rules on lying and trading, exact release IDs, allowed actions, advancement, early-solution handling and a non-spoiling stall prompt. Direct the DM to read only specific SAY blocks, A's opening and public handouts before decisions. Never direct the DM to read a mixed section wholesale.
- **DM ONLY — lock decisions first.** Keep the acceptable findings and scoring key in a physically separate block from the questions. State how to aggregate answers, judge equivalents and resolve wrong answers, silence, abstentions and conflicting triggers. Define ordered endings with a fallback and text to read after the reveal. Give observable success conditions for every role. Announce all successes, possibly none.

### C. Private booklets

Write one self-contained, clearly labelled second-person booklet per player using the character template. Keep hidden information and unreleased evidence outside the knowledge of that reader.

### D. Evidence cards

Supply every numbered handout in full. Use a detachable label for each initial holder, private delivery, public release and fallback with time and trigger. Write credible in-world text with dates, authors or provenance as needed. Describe visuals in words. Keep reliability judgements, fallback logic and deductions in B.

### E. Sealed solution

Read after decisions. Answer the central question. Reconstruct the cause, motive, mechanism and sequence with times. Cite relevant card IDs for each deduction. Account for important evidence, lies, errors, red herrings and the strongest rival explanation. Keep player-chosen consequences separate. Never introduce essential evidence here.
