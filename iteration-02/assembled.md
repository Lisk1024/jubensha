## SKILL.md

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
2. Fill the timeline template. Lock what actually happened before writing any conflicting accounts. Use stable fact IDs. Apply the route and state checks in the timeline template before assigning witnesses.
3. Apply the character template once per player. Build a private knowledge record from observations, conversations and documents, including personal history beyond the incident. Separate inference from certainty. Give each person a reason to seek someone else out.
4. Use the clue guide and evidence matrix to connect every indispensable inference to material available before commitment. Use the evidence matrix to define the minimum acceptable answer before drafting handouts. Reconcile competing accounts and prevent dependence on a confession.
5. Set release order and the consequential decision. Give at least two reachable endings with different consequences. Keep accuracy, group action and each person's success separately decidable.
6. Draft all five parts. Apply the complete consistency checklist to the draft and fix its defects before responding. Return the game alone. Use compact DM tables. Record each fact once in B and cross-reference its ID there. Preserve self-contained player text. Shorten repeated exposition before cutting cards or rulings. Omit empty forms, working notes and the audit transcript.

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


## references/narrative-design.md

# Narrative design

Start with one decision the group cannot postpone. Derive its stakes from the requested place and period. Ask what each party can gain by learning the truth and what they might lose by admitting it. Use the requested mood in their dialogue, fears and possible consequences.

Choose a distinct function for each theme. What does the location at the corridor's end make possible or impossible? How does a candle change an event or the way someone reads it? What does Double mean to these characters? Take each away in turn. Rework the idea until at least two removals break specific dependencies in causation, time, relationships or evidence. The third must change a significant action or choice.

Build the cast around conflicting needs. Give each participant a contribution and a consequential action. Check who depends on whom. Divide knowledge and responsibility as the cast grows. Merge duties carefully in a small cast. A passive extra or an all-knowing role needs reassignment.

Choose a way of settling the conflict that belongs to this setting. A bargain, allocation or joint act may fit better than a hearing. Let the group confront two plausible accounts and give each side time to defend itself. Rebuild the conflict, evidence sources and deciding action from the current request each time.


## references/clue-design.md

# Clue design

Begin with the claim a fair judge would accept. For each part of the answer ask what an honest sceptic would still dispute. Give that player an observable way to distinguish the best rival account. Explain any specialised rule within the fiction before it is needed.

Use sources that would actually exist here. A witness can report what they saw from a stated position. A record may establish an action without proving motive. Distinguish a plan from its execution. For motive, include a reason to prefer the intended explanation to an equally plausible alternative. Avoid relying on omnipresent surveillance or an unverified claim of completeness.

Let players trade useful information while it matters. A later clue should change the meaning of an earlier one. Make red herrings compatible with the true sequence and challengeable. Supply an unconditional, timed alternative to each essential voluntary disclosure. The substitute can be independent evidence. Avoid handing the table a completed deduction.

Build one reachable route containing the necessary evidence together. For each alternate branch with a binding decision, check the same question again. If an observation cannot support the requested level of precision, improve the evidence or relax the answer key consistently. Do not demand unobservable details.

Test the scope of each inference. Restricted physical access alone cannot exclude communication. Correct transcription alone cannot establish honest interpretation. To require intent, establish what the person knew before acting and what distinguishes a choice from an error. For absence claims define which channels and interval the source covers. Keep unsupported background out of required findings.


## references/consistency-checklist.md

# Audit the complete draft before release

1. **Contract and truth.** Compare the effective fields and theme functions with every part. Count roles, booklets and individual tests. Confirm one invariant answer, cause, motive and method across endings.
2. **Time and place.** Replay each fact in order. Follow people and physical evidence through the locations. Recompute the tightest route including nonplayers. Trace state changes from the first entry to the last. Check durations, access, clocks, sight lines and any transfer against the cards and reveal.
3. **Knowledge.** For every factual assertion in a booklet, including objectives, implied prior encounters and the opening biography, ask how that person acquired it by that time. Compare both sides of every relationship with the DM map. Knowing a person well does not establish their private ambitions. Trace hearsay to a speaker and occasion. If access is missing, recast the claim as a suspicion supported by an observable cue, supply a credible earlier source consistently or remove it. Mark deliberate lies separately from sincere mistakes. Verify no role starts with all the answers.
4. **Delivery.** Simulate a literal reading from setup through the last question. Follow every instruction to read, show or distribute. Can any listener hear a key, see a confidential table or receive an unreleased fact? Separate or redirect the offending passage. Match each SAY number and card ID to a real block, recipient and time.
5. **Fair inference.** Reconstruct the whole answer with only the material legally available before decisions. Remove all optional disclosures together. For each branch, walk the actual forced releases up to the ballot. A DM-only fallback counts only if its trigger guarantees delivery to the deciding players in time. Check that every crucial premise survives and every major clue is explained. Try the strongest rival account. If two solutions survive, add a reachable distinguishing observation and update the matrix and reveal.
6. **Rulings.** Play through two legal choices ending differently. Apply the rules to a tie, silence and an incorrect finding. Score every role on both paths. Check that omitting unscored details cannot change the verdict. Compare the exact private win conditions with the DM tests. No branch changes the facts.

For any failed check, repair the earliest faulty fact, source, release or rule. Update every dependent statement, including the spoken script, before repeating these checks. Compress repeated explanation first if space is tight.


## assets/timeline-template.md

# Fact register for B

Fixed answer • responsible party or force • underlying reason • method • place and access rules.

| Fact | Local time or interval | Place and participants | Action and custody change | Direct observers and limits |
|---|---|---|---|---|
| F… | … | … | … | … |

Use one row per consequential event. Define relative times or clock offsets where needed. Include prior events that establish private knowledge.

For every consequential move, including staff and objects, compare the actual departure point with the next required position. Earliest arrival = prior release time + travel + handling. If later than the next action, change a flexible time or route and propagate the change. Never assume someone is at their workstation. Order dependent actions within a shared interval. Distinguish overlapping windows from identical endpoints.

For a changing record or prop track the exact field or face, its initial value, each change and who could see it. Turning a person need not turn the object. Match participant counts to named people. Use the same target field in the errand, testimony and solution.


## assets/character-template.md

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


## assets/evidence-matrix.md

# Clue register for B

| Card | Round, release and recipient | Observation and reliability | Supported or challenged fact IDs and limits | Guaranteed fallback and timing |
|---|---|---|---|---|
| C… | … | … | … | … |

Fill one row per card. For an automatic public release, specify the release itself. For a voluntary release, specify the alternate route if essential.

For each final question connect the answer key to the cards, the decisive observation and the alternative it excludes. Only the question belongs in a SAY block.

For D use a neutral card ID, detachable delivery line and complete player-facing evidence text.

In B split each scored finding into independently required claims. Use a short line per claim: minimum accepted wording | guaranteed pre-decision observation IDs | closest rival and decisive difference. Mark optional reconstruction details unscored. If no difference survives, add a discriminating observation or narrow the question, key and scoring together. Preserve a uniquely inferable core answer.
