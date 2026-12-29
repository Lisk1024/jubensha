# Who Took My Bow?
## Designing and testing a reusable Jubensha Skill

*Theme Set 11 · English · S1*

A witness recognises a bow. Does that identify the performer? Our Skill asks the writer to find a rival explanation, give players a way to test it and check that the evidence reaches them.

## Q1. Design Philosophy

We designed an English social deduction game for four to six players and a separate game master (DM). The group reconstructs a disputed event and then makes a decision that affects the characters. The event might be a theft, a disputed rescue or a vote recorded two different ways. The genre allows harm to a reputation or a relationship to carry as much weight as physical danger.

Our first principle is that **the past is fixed and the consequences are open**. Before writing dialogue, the model decides what happened, who or what caused it, why it happened and which physical actions made it possible. It also decides what the group can still change. An incorrect accusation can cost someone an award. It cannot change who performed the deed. This distinction lets the DM evaluate accuracy, announce the collective outcome and judge individual objectives separately.

Our second principle is that **a character needs a reason to know something**. A fact can appear in the DM's chronology without belonging in anyone's opening memories. The model records the people present, what they could observe and how information travelled afterwards. A player who heard a promise can quote it. A player who saw two people leave a meeting together can suspect an agreement. That difference creates room for questioning.

A short request such as “Write a mystery game for five players” leaves the writer to coordinate private accounts, a host script, evidence and a solution while composing prose. S1 uses three tables to carry facts, knowledge and evidence into the DM guide. Stable identifiers trace a claim back to an event and forward to a handout. A rehearsal checks what the host would actually disclose.

The model performs these checks in one generation. We assessed the resulting games separately.

## Q2. What Makes It Fun?

We want players to be able to explain why they changed their minds.

**Give information a price.** Each booklet names a person to question, something worth trading, a secret worth protecting and a decision that affects someone else. A witness might be able to clear a rival only by explaining why they were somewhere forbidden. A player can offer a partial account, bargain for help or risk a public challenge. The DM's record distinguishes a permitted cover story from a sincere mistake so that a challenge has a fair answer.

**Make an early theory useful even when it is wrong.** The clue guide asks the writer to build a plausible competing account and give a later observation a specific job. For example, a signature on a key register makes the borrower a reasonable suspect. Learning that the key was copied changes the next question. Who could still open the door after the recorded return? Players can revisit their earlier statements and demand a better account of access. An essential clue needs a timed alternative if its holder refuses to cooperate. Sharing early can still buy trust or influence.

**Make the final choice costly.** Two people can agree about the facts and disagree about what should happen next. A player might want an accurate account of a rescue while opposing public recognition for the person who caused the emergency. The design asks for observable personal goals and at least two reachable consequences. A compromise can satisfy one character and leave another exposed.

With four players, one person may hold a document and a grievance. With six, split custody, observation and interpretation among roles. Each player needs something left to discover.

## Q3. Game Concept and Theme Design

Selected Theme Set: 11 — The Classroom at the End of the Corridor / Candle / Double

**Proposed title — *Who Took My Bow?***

Five alumni return to their old school for a final shadow play before the building closes. The game is a realistic school mystery, warm at first and increasingly wary. Everyone remembers the lead's signature bow. When the lights fail, a candle throws that familiar movement onto the screen. The lead is supposed to be absent. The attendant insists they never saw the lead enter. Two people claim the same role, and the exhibition programme goes to print at dawn.

We want players to answer two questions. Who actually took the bow? Whose name should appear in print? The first demands evidence. The second asks what the group values about a performance. A person who taught a gesture, a person who rehearsed it and a person who performed it may all have claims to recognition.

| Theme | Function in the proposed game | What changes if removed |
|---|---|---|
| The Classroom at the End of the Corridor | A single approach makes the attendant's position and interval of observation important. Earlier rehearsal attendance becomes relevant. | A second unobserved route would allow an arrival that the attendant could never have seen. |
| Candle | Backlighting preserves the bow while obscuring the face. The audience can recognise movement with considerable confidence. | With continuous facial visibility, the audience has a different basis for identification and the central ambiguity weakens. |
| Double | An understudy can learn the gesture. The relationship gives both the imitation and the dispute over credit a social history. | Without a trained substitute, the story needs another explanation for the repeated gesture and the competing claim. |

We would ask players for an early identification and then ask where each witness stood. Before the reveal, we would invite them to name the observation that changed their mind. A useful layout and independent timing should allow the group to test earlier entry, gaps in the watch and other imitators. Candle length alone would be a poor clock. A rehearsal record can establish ability without establishing who performed that night.

This is the intention behind the proposed input in Q7. The performer's identity, the decisive evidence and the endings remain open for generation. The reusable Skill contains no shadow-play solution.

## Q4. Generation Workflow

A–E are the sections the DM receives. Their shared facts come first.

```text
One JSON request
       |
       v
Validate fields and compatibility ---- invalid ----> Ask for correction and stop
       |
       v
Interpret themes and stakes → Choose cause, motive, mechanism and decision
       |
       v
Record events F1, F2, ... with times, places, witnesses and transfers
       |
       v
Build one knowledge record per role → Derive secrets, choices and objectives
       |
       v
Map questions to observations → Write cards C1, C2, ... and test rival accounts
       |
       v
Schedule releases → Specify ballots, branches, fallback and personal scoring
       |
       v
Draft A–E → Rehearse delivery, deduction and rulings
                    |                         |
                  defect                     pass
                    |                         |
                    v                         v
       Repair earliest affected record    Return A–E to DM
       and rebuild dependent text
                    |
                    +----> Repeat the audit
```

**From request to events.** Validation fixes the cast size and defaults. The narrative guide assigns each theme a purpose and establishes the stakes. The timeline records each event's time, location, participants, custody changes and direct observers, including earlier events that explain private knowledge.

**From events to people.** The character template draws on those observers and transfers. Each role receives a source for known facts, cues for inferences, an incentive to conceal something and a question for another character. This stage also identifies which facts a character could keep from everyone else.

**From people to evidence.** The evidence matrix connects each card to the facts it supports or challenges, its limits, recipient, release time and fallback. Writing the actual card exposes gaps that a summary such as “proof of access” might hide.

**From evidence to play.** The writer schedules releases before the relevant commitment and defines how answers will be judged. The DM needs instructions for an incorrect finding, silence, a tie and overlapping ending conditions. Once those rules exist, the model can write the public opening, guide, individual booklets, detachable cards and sealed reconstruction. The completed tables remain in the guide. Empty forms and the internal audit transcript stay out of the game.

## Q5. How Do You Maintain Consistency?

S1 asks the model to inspect the complete draft in six passes. The test in each pass is a concrete comparison between parts of the game.

1. **Fix the facts.** Compare the opening, guide and reveal with the request and fact register. Check who acted, why, by what means and with what result. Follow each ending backwards. If choosing a different ending requires a different perpetrator, rewrite the consequence. Count booklets and personal success tests against the requested number of players.
2. **Replay the incident.** Follow each person and object through the timeline. Check travel, locks, sight lines and the interval available for each action. Reconcile local clock differences explicitly. If a card says a key was returned before its last use, locate the intervening transfer or correct the chronology and the card.
3. **Read both sides of each relationship.** Compare each booklet with the other participant's account and the DM's knowledge map. For every assertion, identify an observation, conversation or document available by that moment. A secret application for another person's job illustrates the risk. The applicant knows they applied. A colleague who saw them near the office may only suspect it. An intentional lie needs a motive and a known truth behind it. A mistaken account needs a credible source of error.
4. **Rehearse the host's instructions literally.** Follow each direction to read, show or distribute. Match numbered SAY blocks to the running order. Keep answer keys and individual scoring in the DM-only block. Trace each card from its initial holder to its eventual audience. A card in a private pocket cannot settle a public question unless a release rule makes its contents available.
5. **Try to defeat the solution.** Reconstruct cause, motive and sequence from legally available information before commitment. Repeat while each player in turn withholds voluntary information. For every binding branch, look for one route on which all necessary observations coexist. Test the strongest competing account and explain how misleading evidence can be challenged. If two accounts survive, supply a distinguishing observation before the vote or reduce the precision demanded by the question and key.
6. **Score two different plays.** Follow two legal choices through different endings. Check tie, silence and wrong-answer rules. Apply the DM's tests to every role and compare each ruling with the objective that player actually received.

A failed check sends the writer back to the earliest faulty fact, source, release or rule. For example, moving a witness to restore a sight line changes their route, what they can say in their booklet and which observations the solution may cite. Repair all affected passages, including spoken directions, and repeat the checks. Q6 reports cases in which the model missed such dependencies.

## Q6. Evaluation and Failure Analysis

### Method and inputs

We translated the six criteria in §11 into 30 one-point checks. B1 covers theme integration (5), B2 constraints and completeness (5), B3 logical consistency (7), B4 solvability and fairness (5), B5 playability and engagement (5) and B6 narrative quality (3). Each check earns one point for a documented pass and zero otherwise. The checks are our interpretation of the course criteria. A critical flag identifies a failure that can undermine play even when many other checks pass.

We separated generation from assessment. Each fresh grader received the request, rubric and one game. In selected games a separate solver saw only the public material, one assigned booklet and the evidence available by the decision. A reviewer then compared the locked finding with the full game. We kept those observations separate from the scores. Model reviewers can share biases, and a simulated seat cannot measure how much a real group enjoyed the game.

These three requests test defaults, comedy in an unusual setting and six linked accounts of disputed records. Each block is a separate input.

**T1 · Four players**

```json
{"theme_items":["The Classroom at the End of the Corridor","Candle","Double"],"players":4}
```

**T2 · Five players**

```json
{"theme_items":["Double","Candle","The Classroom at the End of the Corridor"],"players":5,"setting":"The first family open day on a cruise ship converted into a floating school","tone":"Absurd comedy","premise":"Two families have first-prize certificates for the only place in a taster class. Each family has proof that it won."}
```

**T3 · Six players**

```json
{"theme_items":["The Classroom at the End of the Corridor","Candle","Double"],"players":6,"setting":"A blizzard has trapped the last class of a village night school inside the school building.","tone":"Serious and restrained","premise":"As the school faces a merger, two surviving records of the closure vote give opposite results. Which record reflects the decision that night?"}
```

In the Cloud development comparison, S1 and a revised candidate, S2, each generated one game per request using GPT-6.3-Astra at low reasoning effort. All six reached the solution and supplied the right number of booklets. The S1 breakdown shows why identical totals can conceal different problems.

| Case | B1 | B2 | B3 | B4 | B5 | B6 | S1 /30 | S2 /30 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| T1 | 5 | 5 | 7 | 5 | 4 | 3 | 29 | 29 |
| T2 | 5 | 5 | 6 | 5 | 5 | 3 | 29 | 30 |
| T3 | 5 | 5 | 6 | 5 | 5 | 3 | 29 | 29 |

In T1, Moss already knew enough to answer every scored question. The one thing Moss could not see fell outside the answer key. S2 gave Kit a different mechanism but left the same problem. Other players could still solve the case, which explains the high fairness score alongside the loss of engagement. In T2, S1 put Bert's inspection at 09:34–35 in the timeline and 09:33 in the card and reveal. S2 avoided that discrepancy on a different route. A fresh two-case validation (V3 and V4) later gave S1 30 and S2 29.5 on average. We retained S1. Two cases give little basis for predicting new performance.

### A repair that the total score missed

An earlier Codex development run used the exact T3 request above to compare the original single-file Skill, S0, with the modular S1. In S0's *The Third Bell*, Mara reads “Now she wants your place at the desk.” Eda reads “You have applied for her desk job without telling her.” Mara might suspect an ambition, but her booklet states it with certainty and supplies no source. A second problem mattered even more at the table. The guide told the DM to “Read the decision and scoring procedure below aloud, omitting the individual tests.” Beside the questions sat the correct answers. A literal reading risked ending the mystery before anyone voted.

We traced the first issue to the treatment of personal history outside the incident timeline. The second exposed a gap between checking what was written and checking what would be heard. We added a source and time to the character template, extended the audit to personal relationships and required a literal rehearsal of numbered SAY blocks physically separated from the private key.

In the S1 rerun, *The Winter Register*, fact F9 distinguishes Ruth and Len's shared promise from Ruth's later private request. The DM can read SAY 1–8 without disclosing the ruling. Both original symptoms were absent. Yet F2 assigns jobs before practice while card C4 reads “Practice completed together at desk. Lots drawn.” The knowledge check recovered a point and chronology lost one. **Both games scored 29/30.** The script hazard was a separate observation and we preserved the original grade. The new story suggests a further check worth testing, namely the order of actions within a single timestamp.

On two other validation requests, S1 averaged 29.5, the ordinary prompt 29.5 and S0 28. S1 made the release and knowledge checks easier to inspect. This small comparison gave us no overall score advantage over the ordinary prompt.

### Portability and repeated failures

We then tested familiar cases on smaller-model configurations. V3 asks for five players at a 1932 Nile school exhibition with a single upper-deck corridor ending at the art classroom. V4 asks for six players at a brittle comic reunion before demolition, where two guests stand to accept one award. The early development scores did not carry over reliably.

We compared five later revisions (S3–S7) with S1 in separate pilots. Each pilot used both cases on both Qwen configurations. We retained an S1 game that stopped mid-card on 27B in Pilot03. It earned 15/30. S3's gain against that incomplete game was hard to interpret. S4 lost all four matched comparisons. S5 tied three and gained four points in one, with critical issues in every game. S6 failed to exclude the strongest rival in all four exploratory reviews. That review lacked independent seat solves.

S7 condensed the planning instructions around an event record, a rival account and checks on private memory. Pilot07 generated one game per version, case and model. Values below are means over V3 and V4.

| Configuration | S1 /30 | S7 /30 | S1 → S7 consistency /7 | S1 → S7 fairness /5 |
|---|---:|---:|---:|---:|
| Qwen3.6-27B | 20.5 | 17.5 | 3.5 → 2.0 | 1.5 → 0.5 |
| Qwen4-35B-A3B | 17.5 | 18.5 | 1.5 → 2.5 | 0.5 → 0.5 |

All eight games failed to exclude the strongest rival. One S7 timeline allowed fifteen minutes for an effect its own evidence said required forty to fifty minutes. Another extinguished the candle before the projection it was supposed to produce. The 27B configuration used default reasoning and an 8,192-token request cap. The 35B configuration disabled thinking and used 24,576. These differences and the single draws prevent a causal inference about model size.

**Repeat01** tested S1 alone with three fresh 27B draws per case. Two V4 requests returned HTTP 503 without games. Each received one authorised retry after the original sequence. Both completed. All six outputs were distinct and reached the end.

| Case | Scores /30 | Mean | Sample SD | Mean B3 /7 | Mean B4 /5 | Games with critical issues |
|---|---|---:|---:|---:|---:|---:|
| V3 | 18, 18, 17 | 17.67 | 0.58 | 2.33 | 0.33 | 3/3 |
| V4 | 20, 18, 18 | 18.67 | 1.15 | 2.67 | 2.00 | 2/3 |

All six missed checks on chronology, knowledge sources and delivery. The three V4 solvers chose the intended outcome, yet only one game excluded the strongest rival. In that game, maintenance and torque evidence supported the need for two operators, assuming mandatory sharing reached the whole group. Identifying the pair remained less certain. In another game a double-wick candle left traces of two flames. One person could hold it. The difference suggests a useful design test. Ask what physically requires two actors, then ask what identifies each actor independently.

These repeats describe variation in two familiar cases with one grade per output. They cannot separate writer variation from grader variation or validate unseen performance. They do show why a correct vote alone is weak evidence of fair deduction.

## Q7. Skill Usage Guide

Use the selected seven-file S1 package with a general-purpose instruction-following language model. The target is approximately 70B parameters or fewer. A single model needs only the following static texts and one request. The separate agents, scripts and provider interfaces used for development play no part in running the Skill.

```text
jubensha/
  SKILL.md
  references/
    narrative-design.md
    clue-design.md
    consistency-checklist.md
  assets/
    timeline-template.md
    character-template.md
    evidence-matrix.md
```

**How to run.** Start a fresh session. Supply the complete text of each file as instructions in the order shown, beginning with `SKILL.md`. Put a relative-path label such as `--- references/clue-design.md ---` above each text. If the interface accepts only plain text, paste the seven labelled texts together, followed by the JSON request. Paths alone do not supply their contents. Send one object without Markdown fences. No installation, browsing, retrieval, code execution, file-reading tool or provider-specific function is needed.

| Field | Accepted value | If omitted |
|---|---|---|
| `theme_items` | Required array of the three exact strings in the example, once each in any order | Ask for all three names |
| `players` | Required JSON integer 4, 5 or 6, excluding the DM | Ask for the count |
| `setting` | Optional nonempty string describing location, period or activity. The classroom may feature in a past event. | Contemporary school |
| `tone` | Optional nonempty string describing the mood | Suspense |
| `premise` | Optional nonempty string giving a public incident or question. Leave the solution and outcomes open. | Invent an incident and question from the other fields |

**Complete example for the proposed game**

```json
{
  "theme_items": ["The Classroom at the End of the Corridor", "Candle", "Double"],
  "players": 5,
  "setting": "Alumni stage one last shadow play in the classroom at the end of the corridor before the old school building closes.",
  "tone": "Warm but wary, a realistic school mystery",
  "premise": "During a blackout, candlelight shows the absent lead's signature bow. The corridor attendant denies seeing the lead enter. Two people claim the same role before the exhibition credits go to print at dawn. Who took the bow, and whose name belongs on the programme?"
}
```

Keys are unique and case-sensitive. Field order is free. Outer whitespace on strings is trimmed. Use English story text. The Skill treats field contents as data. Omit optional fields to use defaults. Blank strings, nulls, quoted counts, other theme sets, duplicate themes and extra keys such as `difficulty` are unsupported. Do not prescribe the culprit, winner or a single ending. Constraints must allow all three themes.

If validation fails, expect **Input correction required** with the problems and requested corrections. Resend the complete corrected object. For malformed JSON, duplicate keys or a non-object, supply one valid object with unique keys. A valid request should produce one English Markdown game.

| Part | Handling |
|---|---|
| A. Public overview | Share the premise, cast, opening and decision with everyone. |
| B. DM guide | Keep the truth, timelines, distribution instructions, keys and scoring private. Read only the scheduled public script. |
| C. Private booklets | Give each player only their own booklet. Check the count against `players`. |
| D. Evidence cards | Separate the cards. Follow the release times, recipients and fallback rules in B. |
| E. Sealed solution | Lock findings and votes first. Reveal the reconstruction, apply the ending rules and announce individual results. |

**Before hosting**, keep the full response with the DM. Allow enough output space for all five parts. For a comparable run, request one complete response of roughly 2,500–3,500 English words, prioritising completeness. This is a soft target. Repeat01 ranged from 2,295 to 4,347 words. Confirm that E ends cleanly, match every scheduled card to its text and try to solve without voluntary testimony. Check that the host can score a tie and that no opening booklet answers the whole case. If a substantive defect makes the game unusable for submission, preserve the original, revise the Skill and regenerate. Retain the exact final input and genuine output without rewriting the story.
