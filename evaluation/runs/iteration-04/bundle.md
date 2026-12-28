--- SKILL.md ---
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


--- references/narrative-design.md ---
# One incident, a consequential choice

Treat reported events as reports. Build the simplest sequence that preserves the requested challenge. Cut unnecessary transfers and detours. Ground motives, dialogue and the cost of delay in the requested setting and tone. Vary the incident, mechanism, relationships and choice with the request.

Move the classroom away from the end, remove the candle, then remove the Double, one change at a time. Each must change a concrete action or inference. Make the terminal location itself matter. At least two removals must break a causal, temporal, evidential or relational dependency.

Create two defensible accounts worth debating. Let a later observation change an earlier interpretation and allow time to respond. Give everyone leverage, a reason to approach someone and a feasible personal stake. Make at least two materially different endings reachable. Judge the factual answer, group decision and individual successes separately. No choice rewrites the past.


--- references/clue-design.md ---
# Try to defeat the answer

For each claim identify the action, its trace and the rule connecting them. Give players the rule and its limits before commitment. Access does not prove use. Possession later leaves earlier custody open. One moving source can leave several traces. Establish each participant's act independently. For intent distinguish prior knowledge and deliberate choice from a mistake.

For each binding route remove all optional testimony, trades, searches and confessions together. Hide the key. Use only observations guaranteed together to those deciding by that deadline. Try each feasible actor, including outsiders. Vary method, motive, preparation, assistance, accident and remote access where relevant. Try a solo account of a joint act and an earlier innocent cause of a trace.

Privately compare each observation against each account. Mark compatible, contradictory or unknown. Only a contradiction excludes an account. Name the observation and established rule it violates. Repeated reports from one source count once. Absence requires coverage of the relevant channels and interval. For timing use the fastest feasible route and shortest necessary action. Averages, weaker motives and missing alibis cannot exclude anyone.

Group surviving accounts by scored answers. Ignore harmless differences in unscored detail. If none survive, repair the facts. If different answers survive, add a credible discriminator or redesign the event and retest. Preserve question depth. With one answer left, remove its decisive observation. Identify the returning rival or the independent evidence still excluding it. Hidden facts cannot rescue an inference.


--- references/consistency-checklist.md ---
# Final replay

1. Check every field, theme function and role count. Compare the event register with every retelling, including names, counts, travel, transfers and object states. Both ends of every relationship must agree. Trace each claim to knowledge available then. Mark authorised lies and sourced mistakes in B. Make errors correctable in play.
2. Follow each seat through setup and every round. Match actual card text, holders, triggers and deadlines across B, C and D. Read only the specified public words. Keep stage directions, private cards, keys and explanations out of public speech.
3. Repeat the clue test on the finished handouts for each route. Check every minimum claim without optional speech. No essential premise may first appear in E. Explain each major clue and rival in the reveal.
4. Play two paths to different endings. Test a tie, silence, an incorrect answer and conflicting choices. Score every role on both paths against its booklet. Vary an incidental unscored detail and confirm the verdict holds.

If prose changes a fact, return to the earliest affected event. Update all dependent accounts, releases, rulings and the solution. Repeat the checks before delivery.


--- assets/timeline-template.md ---
# Fixed events for B

State the answer, responsible party or cause, method, motive, layout, clocks and access rules once. Use one row per consequential change, including setup, staff, return trips and earlier sources of knowledge.

| Fact | Interval | Actor and start | Access and action | End position, object state and holder | Direct observers and limits |
|---|---|---|---|---|---|
| F… | … | … | … | … | … |

Carry each ending state into the next row. Account for travel, waiting and handling. Order overlapping actions. Track which side can operate a barrier, which face a viewer sees and where each original or copy goes. A transfer needs a giver, receiver and time. Check sight lines from the actual position. Repair the earliest break and replay the rest.


--- assets/character-template.md ---
# Cast map and private voices

In B give one row per player. Include relationships, promises, the basis of errors and facts learned before play.

| Role and position | Known fact, source and time | Belief and cue | Secret or permitted lie and reason | Missing claim | Success test |
|---|---|---|---|---|---|
| … | … | … | … | … | … |

In C give each reader a public identity, personal history, concrete tie, timed memories, suspicions, secrets and exact permissions to lie. Explain what they hold, what they can bargain with, a first question for a named person and a choice affecting another player. State their observable win condition in player language.

Read the opening, one booklet and its held cards together. Even the responsible person must still need a later discovery for a required answer. If necessary change who witnesses a consequential step. Never erase a known act or invent unexplained amnesia. Keep private objectives from disclosing facts their owner cannot know.


--- assets/evidence-matrix.md ---
# Evidence register and answer key for B

| Card | Observation, source, reliability and limits | Fact IDs | Initial holder or private receipt time | Optional sharing | Public trigger and unconditional deadline |
|---|---|---|---|---|---|
| C… | … | … | … | … | … |

Use one row per handout. State “none” where applicable. Deliver held cards privately with the booklet. Later sharing cannot cancel initial possession. Give players reasons to trade early. If essential, schedule a guaranteed public release or independent substitute by ID before the relevant decision. Record the actual words in D without interpretations. Give every misleading clue an accessible correction.

In the DM-only key give one line per required claim and identify any route differences.

| Question and minimum accepted claim | Guaranteed observations and timing | Strongest rival | Decisive conflict and rule |
|---|---|---|---|
| Q… | … | … | … |

Tie claims to precise passages. Mark optional detail unscored. Only the questions go in the public script.
