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
4. Write a short chain of public cards before the key. Every binding choice comes after the same compulsory evidence round. Players may trade earlier. For each finding combine at least two observations, one identifying the event and another distinguishing the actor or cause. Use the clue guide to challenge the inference.
5. Set release order and the consequential decision. Give at least two reachable endings with different consequences. Keep accuracy, group action and each person's success separately decidable.
6. Draft all five parts. Apply the complete consistency checklist to the draft and fix its defects before responding. Return the game alone. Use the filled tables compactly for the DM. Omit empty forms, working notes and the audit transcript.

## 3. Deliver in this order

### A. Public overview

Include title, effective themes, count plus DM, setting, tone, background, incident, public cast, question and decision. Write a spoiler-free opening. No hidden relationship, privileged fact or solution in public text.

### B. DM guide

Give the complete backstory, truth, theme functions, fact timeline, cast knowledge and evidence register from the templates. Distinguish all DM notes from words intended for players.

- **Public script.** Give separate blocks labelled SAY with unique numbers. Include setup, player rules, staged prompts, accusations, defence, final questions, ballot procedure, thresholds and tie or silence rules. Use matching Q numbers on spoken questions, answer fields and key. Collect findings separately from the outcome vote. Give no preferred answer, private success test or hidden explanation in these blocks.
- **Running order.** Provide durations, distribution instructions, special rules on lying and trading, exact release IDs, allowed actions, advancement, early-solution handling and a non-spoiling stall prompt. Direct the DM to read only specific SAY blocks, A's opening and released handouts before decisions. Never direct the DM to read a mixed section wholesale.
- **DM ONLY — lock decisions first.** Keep the acceptable findings and scoring key in a physically separate block from the questions. State how to aggregate answers, judge equivalents and resolve wrong answers, silence, abstentions and conflicting triggers. Define ordered endings with a fallback and text to read after the reveal. Give observable success conditions for every role. Announce all successes, possibly none.

### C. Private booklets

Write one self-contained, clearly labelled second-person booklet per player using the character template. Keep hidden information and unreleased evidence outside the knowledge of that reader.

### D. Evidence cards

Supply every numbered handout in full. Label each required card PUBLIC, with its automatic round and ID matching B. Private extras may influence bargaining but never complete a required proof. Write credible in-world text with dates, authors or provenance as needed. Describe visuals in words. Keep reliability judgements, fallback logic and deductions in B.

### E. Sealed solution

Read after decisions. Answer the central question. Reconstruct the cause, motive, mechanism and sequence with times. Cite relevant card IDs for each deduction. Account for important evidence, lies, errors, red herrings and the strongest rival explanation. Keep player-chosen consequences separate. Never introduce essential evidence here.


--- references/narrative-design.md ---
# Narrative design

Start with one decision the group cannot postpone. Derive its stakes from the requested place and period. Ask what each party can gain by learning the truth and what they might lose by admitting it. Use the requested mood in their dialogue, fears and possible consequences.

Choose a distinct function for each theme. What does the location at the corridor's end make possible or impossible? How does a candle change an event or the way someone reads it? What does Double mean to these characters? Take each away in turn. Rework the idea until at least two removals break specific dependencies in causation, time, relationships or evidence. The third must change a significant action or choice.

Build the cast around conflicting needs. Give each participant a contribution and a consequential action. Check who depends on whom. Divide knowledge and responsibility as the cast grows. Merge duties carefully in a small cast. A passive extra or an all-knowing role needs reassignment.

Choose a way of settling the conflict that belongs to this setting. A bargain, allocation or joint act may fit better than a hearing. Let the group confront two plausible accounts and give each side time to defend itself. Rebuild the conflict, evidence sources and deciding action from the current request each time.


--- references/clue-design.md ---
# Test the nearest rival

Construct two accounts that differ in a single consequential fact. Keep both compatible with the early clues. Write the later observation that would be different if the rival were true. Specify who could observe it, from where, when and with what limits. Players should combine this with an earlier source to infer the answer. A card must not announce the verdict.

For a sole contribution, try a rival who helped prepare or transfer something and then left. Trace the relevant interval from first preparation through use. Establish who could enter, communicate or affect the mechanism throughout that interval using credible independent observations. A trace at the final action covers only that action. If the setting cannot support exclusivity, redesign the event before writing the cast.

For a causal finding separate access, initiating action, immediate effect and later response. Give an independent source for the decisive transition and a separate way to connect the actor to it. Test mistaken identity, accident and later intervention. Prove intent separately when required. Preserve the requested question depth.

Hand out the decisive texts to everyone on a fixed schedule even after silence, refusal or an early accusation. Test a route with no requests, trades or confessions. Remove the decisive words: the rival should survive unless another cited public source independently rules it out. Restore them and check that only the intended account survives. Repair missing evidence in D, then update B and E.


--- references/consistency-checklist.md ---
# Audit the complete draft before release

1. **Contract and truth.** Compare the effective fields and theme functions with every part. Count roles, booklets and individual tests. Confirm one invariant answer, cause, motive and method across endings.
2. **Time and place.** Replay each fact in order. Follow people and physical evidence through the locations. Allow travel and handling from each last sighting, including staff. Check sight lines. Date the event, original and every copy separately. Track custody and what survives each edit.
3. **Knowledge.** For every factual assertion in a booklet, including the opening biography, ask how that person acquired it by that time. Compare both sides of every relationship with the DM map. Knowing a person well does not establish their private ambitions. Trace hearsay to a speaker and occasion. If access is missing, recast the claim as a suspicion supported by an observable cue, supply a credible earlier source consistently or remove it. Mark deliberate lies separately from sincere mistakes. Read each booklet with its starting cards, goals and suggested questions. Keep unknowns in B. Remove hints that presuppose hidden actors or deeds. Leave each seat a necessary fact to discover later.
4. **Delivery.** Simulate a literal reading from setup through the last question. Follow every instruction to read, show or distribute. Can any listener hear a key, see a confidential table or receive an unreleased fact? Separate or redirect the offending passage. Match each SAY number and card ID to a real block, recipient and time.
5. **Fair inference.** Reconstruct the whole answer with only the material legally available before decisions. Withhold every optional trade, admission and request together. Count only actual released text. Give essential private evidence a compulsory public substitute before the first binding answer. Check that every crucial premise survives and every major clue is explained. Try the strongest rival account. If two solutions survive, add a reachable distinguishing observation and update the matrix and reveal.
Compare the last required public handout time with the first binding choice. Reject any proof relying on a conditional or private card. For each reported event, check observation precedes recording and release. Recompute travel from the last actual position and check that no object changes hands without a transfer.
6. **Rulings.** Play through two legal choices ending differently. Score each numbered finding independently for correct, wrong, split or missing answers. Count only complete answers per seat. Require more than half of all seats for agreement. Record no agreement as unresolved. Resolve every outcome without a majority, including unequal pluralities, ties, silence and abstentions, by one named fallback. Score every role on both paths. Compare the exact private win conditions with the DM tests. No branch changes the facts.

For any failed check, repair the earliest faulty fact, source, release or rule. Update every dependent statement, including the spoken script, before repeating these checks. Compress repeated explanation first if space is tight.


--- assets/timeline-template.md ---
# Fact register for B

Fixed answer • responsible party or force • underlying reason • method • place and access rules.

| Fact | Local time or interval | Place and participants | Action and custody change | Direct observers and limits |
|---|---|---|---|---|
| F… | … | … | … | … |

Use one row per consequential event. Define relative times or clock offsets where needed. Include prior events that establish private knowledge.


--- assets/character-template.md ---
# Cast and booklet template

In B, fill one compact row per role. Anchor relationship claims as well as incident claims. Use a named source and occasion or a fact ID with a matching witness. Record absence of knowledge when it matters.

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

For each seat name in B one unanswered part of the central question and the later public observation that resolves it. Let the actor remember their own actions accurately while another person's independent action or a hidden consequence remains open. If the opening already settles every finding, redistribute the underlying actions. Check goals and prompts for implied answers.


--- assets/evidence-matrix.md ---
# Clue register for B

| Card | Round, release and recipient | Observation and reliability | Supported or challenged fact IDs and limits | Guaranteed fallback and timing |
|---|---|---|---|---|
| C… | … | … | … | … |

Fill one row per card. For an automatic public release, specify the release itself. List private extras separately. In the running order list all compulsory IDs before the first binding choice.

In the private key give one compact line per required claim.

Q number and minimum claim | two public IDs and rounds | exact distinguishing words | rival prediction contradicted

Check the quoted words against the actual player copy. A label, deadline or DM interpretation supplies no missing observation. Put the question alone in the public script.

For D use a neutral card ID, detachable delivery line and complete player-facing evidence text.
