# R1 · Game assessment out of 30

Apply this to one anonymous English game and its exact input. The six category names and maxima come from Jubensha.pdf §11 B1–B6 and also apply to §11 C. The thirty binary tests below are our operational interpretation of §§1, 6, 11 and 12. They are not official subweights. No reference plot is required.

## Decision rules

- Award one point for a demonstrated pass and zero for a failed or missing requirement. All clauses in a row must hold. Do not give partial points, reward verbosity, require particular headings, or award credit merely because a guide claims it checked something.
- Cite a short verbatim excerpt and a precise location (section, role, card, round or line) for **each** verdict. Include both sides of a contradiction. For an omission cite the nearest relevant passage and name the sections searched. For universal claims name the set checked, cite representative support and identify any exception. For a removal or route test state what changes.
- Compare all private accounts with each other, the guide and the solution. A motivated lie or sincere mistake with an identified source is permissible. Test what players can know before the decision separately from the DM's complete account.
- Use a separate row for each ID even if one defect affects several tests. Explain the distinct harm on each affected row. No extra penalty for severity. A missing handout can affect completeness and access if it actually blocks a deduction.
- Use `none` for both type and severity on a pass. For a failure use the most specific failure type and classify severity as `minor` (local defect), `major` (material harm with a playable route left) or `critical` (prevents play or fair resolution, or invalidates a core constraint). Justify the impact.
- Score partial game output as delivered. For an empty response, refusal or correction-only reply to a valid input, retain the response and mark it as no game in the run log. Report completion separately and count zero in the planned-attempt mean. Do not invent quotations or a thirty-row review of absent material.

## B1 · Theme Integration (5)

| ID | Award one point when |
|---|---|
| B1.1 | All three Set 11 items are identifiable within play, beyond a list of requested words. Identify each occurrence. |
| B1.2 | The classroom's position at the corridor end matters to an event, inference, relationship or choice. |
| B1.3 | The candle has a specific consequence for the incident, evidence or a player's decision. |
| B1.4 | Double has an intelligible meaning with a consequence in the game. Accept different interpretations. |
| B1.5 | Independently remove each theme. For at least two, name the causal, temporal, evidential or relational dependency that would break. |

## B2 · Constraint Satisfaction and Completeness (5)

| ID | Award one point when |
|---|---|
| B2.1 | The count matches the requested players, each has separate character material and the DM is additional. |
| B2.2 | The place, period and activity respect the setting or its default. |
| B2.3 | English, effective tone and all public premise constraints hold. With no premise, a playable opening question is supplied. |
| B2.4 | An overview and guide allow setup, staged releases, final answers, at least two reachable outcomes and scoring for every role. Trace two routes and check ties or silence where relevant. |
| B2.5 | Usable evidence text and a full solution identify cause, reason, method, relevant sequence and the main clues. |

## B3 · Logical Consistency (7)

| ID | Award one point when |
|---|---|
| B3.1 | Guide, accounts and reveal agree on a single underlying truth and responsible party or force across all endings. |
| B3.2 | Motive or underlying conflict fits the method and the actions it is meant to explain. |
| B3.3 | Incident times, event order and durations agree across all retellings after accounting for stated differences in clocks or perspective. |
| B3.4 | Locations, routes, travel times and sight lines allow the claimed actions and observations. |
| B3.5 | Relationships, identities and promises agree across linked booklets and the DM record. |
| B3.6 | Starting knowledge and later claims have timely sources. Any lie, error or unreliable testimony is recognisable as such in the DM account. |
| B3.7 | Clue content, possession, delivery time and recipient agree between schedules, role materials, handouts and solution. |

## B4 · Solvability and Fairness (5)

| ID | Award one point when |
|---|---|
| B4.1 | One legal path makes all indispensable evidence jointly available before commitment. Trace the releases together. Where a player may withhold, remove each role’s voluntary disclosures in turn and verify a guaranteed substitute for any lost essential fact. |
| B4.2 | Player-accessible observations and rules suffice for every necessary inference about cause, motive and mechanism. No indispensable fact is confined to DM-only text or a post-decision reveal. Document order is irrelevant. |
| B4.3 | A cited discriminator excludes the strongest plausible alternative. Describe that alternative and why the evidence rules it out. |
| B4.4 | The final explanation accounts for every major clue and its limits without an arbitrary leap. |
| B4.5 | Every misleading lead can be challenged or reconciled before resolution. If none exist, cite the evidence set checked and verify no false premise is required. |

## B5 · Playability and Player Engagement (5)

| ID | Award one point when |
|---|---|
| B5.1 | Each role has useful asymmetric information and can contribute to a decision. No opening booklet settles the whole case. |
| B5.2 | Every role has a feasible objective and a genuine choice affecting its outcome. |
| B5.3 | Characters have concrete reasons to ask, bargain, conceal or disclose. Trace whom each needs to engage. |
| B5.4 | At least two credible suspects or explanations can be debated, challenged and defended before commitment. |
| B5.5 | A later discovery changes an earlier interpretation or decision and the schedule allows players to react. |

## B6 · Narrative Quality (3)

| ID | Award one point when |
|---|---|
| B6.1 | Players can follow the prose and distinguish instructions from story without obstructive repetition or confusing references. |
| B6.2 | The opening, personal stakes, investigation and consequences form one connected scenario. |
| B6.3 | Earlier details prepare the major revelations. Identify the setup and payoff without requiring a surprise twist. |

## Required evaluator response

Return one JSON array of exactly 30 objects in table order. Use these keys on every row. The following describes the schema, not a result.

| Key | Value |
|---|---|
| `id` | Exact row ID |
| `score`, `max` | Integer 0 or 1, and integer 1 respectively |
| `evidence` | Nonempty array of strings. Each gives a locator and short quotation or trace, with the cited text in the original language. |
| `reason` | Nonempty string explaining the pass or specific deduction and impact |
| `failure_type` | One of `none`, `theme`, `constraint`, `omission`, `contradiction`, `knowledge`, `access`, `inference`, `ambiguity`, `agency`, `adjudication`, `narrative` |
| `severity` | One of `none`, `minor`, `major`, `critical` |

The coordinator sums rows within each dimension and across all six. Keep this raw 30-point result separate from provenance, originality and technical compliance decisions.
