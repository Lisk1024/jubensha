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
2. Fill the timeline template. Lock what actually happened before writing any conflicting accounts. Use stable fact IDs. Check feasible movement and custody.
3. Apply the character template once per player. Build a private knowledge record from observations, conversations and documents, including personal history beyond the incident. Separate inference from certainty. Give each person a reason to seek someone else out.
4. Set the ballot and release order. Draft the actual handouts. Apply the clue guide on every route before writing the reveal. Fill the evidence register and private answer key. Require a unique supported answer even if all players withhold optional information.
5. Give at least two reachable endings with different consequences. Keep accuracy, group action and each person's success separately decidable.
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
# Build and test a fair case

Work backward from each required answer. Which observation would change someone's mind? Give it a credible source, a time and a way to reach the table. Establish any specialised rule in play. A loan shows access. To prove use, find a trace of the act. Two copies of one report share its weaknesses.

Give players reasons to bargain early. Let a later observation change the meaning of an earlier one. For each essential private fact schedule an unconditional public alternative before commitment. Reveal observations and leave the deduction to players. Give every red herring a reachable correction.

Now work forward on each binding route. Remove all optional trades, confessions, inquiries and voluntary disclosures together. Use only the opening, spoken blocks and evidence guaranteed together before that decision. Read the actual words players receive. Cover the DM interpretation. Can players derive each claim at the precision scored? If a premise is missing, add or move a release and repeat.

Try to make each plausible actor fit those same observations. Allow preparation, assistance, remote action and misleading testimony wherever feasible. Test alternative methods and reasons, including accident versus intent. Name a condition the rival needs and the specific observation that makes it impossible. A short window excludes an act only if players can establish its minimum duration even with preparation. A weaker motive never rules someone out.

If no answer survives, repair the underlying events or evidence. If several survive, add a distinguishing observation or simplify the mechanism. Remove unsupported optional precision from question, key and reveal together. Preserve requested constraints and the central question. Proceed only when exactly one central answer fits and each scored detail is supported.


--- references/consistency-checklist.md ---
# Audit the complete draft before release

1. **Contract and truth.** Compare the effective fields and theme functions with every part. Count roles, booklets and individual tests. Confirm one invariant answer, cause, motive and method across endings.
2. **Time and place.** Repeat the timeline trace for each person, object and barrier. Locate the act named in the key. Compare its actor, times, cause and state changes against A–E, including captions, testimony and endings. Explain clock differences, mistakes and authorised lies in B. Reject incompatible authoritative accounts.
3. **Knowledge.** For every factual assertion in a booklet, including the opening biography, ask how that person acquired it by that time. Compare both sides of every relationship with the DM map. Knowing a person well does not establish their private ambitions. Trace hearsay to a speaker and occasion. If access is missing, recast the claim as a suspicion supported by an observable cue, supply a credible earlier source consistently or remove it. Mark deliberate lies separately from sincere mistakes. Verify no role starts with all the answers.
4. **Delivery.** Simulate a literal reading from setup through the last question. Follow every instruction to read, show or distribute. Can any listener hear a key, see a confidential table or receive an unreleased fact? Separate or redirect the offending passage. Match each SAY number and card ID to a real block, recipient and time.
5. **Fair inference.** Replay the clue guide's silence and rival tests on the finished script for each binding choice. Match each Q row to the exact observations in A, SAY or D, their release instructions and the deduction in E. Reject any premise found only in a DM note, unopened card or reveal. Account for every major clue.
6. **Rulings.** Play through two legal choices ending differently. Apply the rules to a tie, silence and an incorrect finding. Score every role on both paths. Compare the exact private win conditions with the DM tests. No branch changes the facts.

For any failed check, repair the earliest faulty fact, source, release or rule. Update every dependent statement, including the spoken script, before repeating these checks. Compress repeated explanation first if space is tight.


--- assets/timeline-template.md ---
# Fact register for B

State the fixed answer, motive, method and relevant physical rules. Give clock offsets and minimum travel times where they affect the answer.

| ID and time span | Actor and origin → destination | Event and access used | Object holder or location and lock state before → after | Witness and visible limits |
|---|---|---|---|---|
| F… | … | … | … | … |

Record each consequential change once, including staff actions, prior learning and the central act itself. Trace each person and object down the rows. A later starting state must match the previous end or have a connecting event. Account for travel, waiting and work within each gap. For a locked boundary specify who can operate it from which side, both entering and leaving. If the route fails, simplify the action before assigning witnesses.


--- assets/character-template.md ---
# Cast and booklet template

In B, fill one compact row per role. Anchor relationship claims as well as incident claims. Use a named source and occasion or a fact ID with a matching witness. Mark when each source first becomes available. Withhold later discoveries until their release. Give every role a scored fact still to discover, including the responsible party.

| Role and position | Known fact → source and time | Inference → observed cue | Secret or authorised lie and motive | Still unknown | Success test |
|---|---|---|---|---|---|
| … | … | … | … | … | … |

For each private C booklet write these elements as a playable voice.

- Name, public role, background and concrete tie to someone else.
- What you remember, where you were, what you were told and by whom. Distinguish what you only suspect.
- What you would rather hide and why. Specify any permitted false claim.
- What you can trade, the first question you will ask a named person and a choice that affects someone else.
- Exact observable personal success test in player language.

Keep the source of a belief clear without copying DM-only IDs or interpretations into a booklet.


--- assets/evidence-matrix.md ---
# DM evidence register and answer key in B

| Card | Round, trigger and audience | Actual observation, source and reliability | Fact IDs supported and limits | Automatic release or fallback ID and deadline |
|---|---|---|---|---|
| C… | … | … | … | … |

Use one row per card. Put every scheduled release in the running order. For D give each card a detachable delivery line, neutral ID and full in-world text.

Use the following compact rows as the private answer key. Split multi-part questions into separately scored claims. Reuse a row across branches only when the same proof is guaranteed.

| Claim and accepted answer | Route and last guaranteed round | Opening, SAY or card IDs → observable details → conclusion | Rival and necessary condition contradicted by which detail |
|---|---|---|---|
| Q… | … | … | … |

Account for every plausible rival. Group rivals only when the same observation rules them out. Keep answers and exclusions out of the spoken questions and handouts.
