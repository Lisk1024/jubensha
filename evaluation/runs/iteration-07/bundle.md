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

## 2. Build before narrating

1. Apply the narrative guide to the actual premise and setting. Preserve reports as reports. Choose the hidden cause, its motive and the concrete decision awaiting players.
2. Build one timeline of four to six consequential events. Use it for A–E. Check each transition before adding the next event. Derive every retelling from the same fact IDs.
3. Derive each booklet from the character template and witnessed facts. Keep actions distinct from excuses.
4. Draft the actual handouts before the key. Use the clue guide and evidence matrix to test each answer against a rival.
5. Schedule guaranteed evidence before commitment. Vote separately on findings and consequences. Provide two reachable endings and individual success tests.
6. Draft all five parts. Apply the complete consistency checklist to the draft and fix its defects before responding. Return the game alone. Use the filled tables compactly for the DM. Omit empty forms, working notes and the audit transcript.

## 3. Deliver in this order

### A. Public overview

Include title, effective themes, count plus DM, setting, tone, background, incident, public cast, question and decision. Write a spoiler-free opening. No hidden relationship, privileged fact or solution in public text.

### B. DM guide

Give the complete backstory, truth, theme functions, fact timeline, cast knowledge and evidence register from the templates. Distinguish all DM notes from words intended for players.

- **Public script.** Give separate blocks labelled SAY with unique numbers. Include setup, player rules, staged prompts, accusations, defence, final questions, ballot procedure, thresholds and tie or silence rules. Give no preferred answer, private success test or hidden explanation in these blocks.
- **Running order.** Provide durations, distribution instructions, special rules on lying and trading, exact release IDs, allowed actions, advancement, early-solution handling and a non-spoiling stall prompt. Direct the DM to read only specific SAY blocks, A's opening and released handouts before decisions. Never direct the DM to read a mixed section wholesale.
- **DM ONLY — lock decisions first.** Keep the acceptable findings and scoring key in a physically separate block from the questions. State how to aggregate answers, judge equivalents and resolve wrong answers, silence, abstentions and conflicting triggers. Define ordered endings with a fallback and text to read after the reveal. Give observable success conditions for every role. Announce all successes, possibly none.

### C. Private booklets

Write one self-contained, clearly labelled second-person booklet per player using the character template. Keep hidden information and unreleased evidence outside the knowledge of that reader.

### D. Evidence cards

Supply every numbered handout in full. Use a detachable round and recipient label. Write credible in-world text with dates, authors or provenance as needed. Describe visuals in words. Keep reliability judgements, fallback logic and deductions in B.

### E. Sealed solution

Read after decisions. Answer the central question. Reconstruct the cause, motive, mechanism and sequence with times. Cite relevant card IDs for each deduction. Account for important evidence, lies, errors, red herrings and the strongest rival explanation. Keep player-chosen consequences separate. Never introduce essential evidence here.


--- references/narrative-design.md ---
# Narrative design

Start with one decision the group cannot postpone. Derive its stakes from the requested place and period. Ask what each party can gain by learning the truth and what they might lose by admitting it. Use the requested mood in their dialogue, fears and possible consequences.

Choose a distinct function for each theme. What does the location at the corridor's end make possible or impossible? How does a candle change an event or the way someone reads it? What does Double mean to these characters? Take each away in turn. Rework the idea until at least two removals break specific dependencies in causation, time, relationships or evidence. The third must change a significant action or choice.

Build the cast around conflicting needs. Give each participant a contribution and a consequential action. Check who depends on whom. Divide knowledge and responsibility as the cast grows. Merge duties carefully in a small cast. A passive extra or an all-knowing role needs reassignment.

Choose a way of settling the conflict that belongs to this setting. A bargain, allocation or joint act may fit better than a hearing. Let the group confront two plausible accounts and give each side time to defend itself. Rebuild the conflict, evidence sources and deciding action from the current request each time.


--- references/clue-design.md ---
# Test the answer before expanding the story

For each binding question write the intended account and the strongest rival that changes the answer. Give the rival the same access. Try earlier action, help, substitution and accident. What would players observe differently? Distinguish holding from using and action from intent.

Put identification and the distinguishing observation on guaranteed public cards before the vote. Establish any specialised rule in play. Let early trading matter. A later observation should change an earlier reading. Give every misleading lead a reachable correction.

On each route remove all optional speech, searches and trades together. Solve from the remaining public text. For each plausible rival, name a condition it needs and quote the words that contradict that condition. Check the strongest rival even if the culprit confesses. Remove the distinguishing observation, record which accounts fit, then restore it and record again in the private key. If the rival stays excluded without it, name the independent proof. An unknown fact excludes nobody.

If both fit, change the event or observation. If neither fits, repair the facts. Retest until only one core answer survives and each required detail follows. Keep question depth intact.


--- references/consistency-checklist.md ---
# Audit the complete draft before release

1. **Contract and truth.** Compare the effective fields and theme functions with every part. Count roles, booklets and individual tests. Confirm one invariant answer, cause, motive and method across endings.
2. **Continuity.** Trace each actor and object through the timeline. Match dates, routes, custody and witness positions across A–E, including prior events and staff.
3. **Knowledge.** Trace each memory, relationship, opening question and goal to a timely source. Check both sides. Mark lies and mistakes in B. No seat starts with all answers.
4. **Delivery.** Simulate a literal reading from setup through the last question. Follow every instruction to read, show or distribute. Can any listener hear a key, see a confidential table or receive an unreleased fact? Separate or redirect the offending passage. Match each SAY number and card ID to a real block, recipient and time.
5. **Proof.** Repeat the clue guide test using the finished public words on every binding route. Check each major clue and rival against E.
6. **Rulings.** Test correct, wrong, split and silent ballots. Apply the named default when no outcome wins. Tally each finding against the key regardless of popularity. Announce disagreement if no answer wins. Score everyone on two distinct paths. Match booklet tests to B.

For any failed check, repair the earliest faulty fact, source, release or rule. Update every dependent statement, including the spoken script, before repeating these checks. Compress repeated explanation first if space is tight.


--- assets/timeline-template.md ---
# Event record for B

Fix the actor, cause, motive, method and access rules. Use four to six rows. Include earlier sources and staff movements where relevant.

| ID and time window | Actor and route from → to | Action | Object and access before → after | Observer, vantage and source |
|---|---|---|---|---|
| F… | … | … | … | … |

Carry each end state forward. Account for preparation, travel and return within the gap. Check dimensions, clock offsets, lock side and sight lines. Reject impossible moves. Track the last verified object state through actual use. Simplify the event if necessary. Keep the request's timing and these facts fixed as you write.


--- assets/character-template.md ---
# Cast and booklet template

In B use one row per seat. Source biography and relationships too.

| Role | Own acts and witnessed facts with time and source | Inference and cue | Secret, lie or error and reason | Unknown | Success test |
|---|---|---|---|---|---|
| … | … | … | … | … | … |

Write C in second person. Give a name, background, public role and concrete tie. Derive memory from your actions, vantage and what others told you by then. Keep your own act in memory. Label a permitted cover story separately. Explain any honest mistake. Withhold later discoveries.

Give each seat a secret, reason to hide it, trade, opening question for a named person, consequential unknown, meaningful choice affecting another and observable personal success test. Omit DM IDs and deductions.


--- assets/evidence-matrix.md ---
# Evidence register for B

| Card | Round, trigger and audience | Observation, source and reliability | Fact IDs and limits | Guaranteed release and time |
|---|---|---|---|---|
| C… | … | … | … | … |

Use one row per card. Match the running order and D. Distinguish opening possession from public release. Schedule a public substitute for essential private facts.

For each finding in the private key cite card IDs, decisive words and surviving accounts with and without that observation. Speak only the question. Give D a neutral ID, detachable delivery label and full in-world text.
