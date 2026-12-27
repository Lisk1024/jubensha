# Smaller-model iteration plan

2026-12-27 · Design proposal only. S1 remains selected. Preserve S0–S2, the five-field input, A–E output, English, Set 11 and standalone execution. Keep evaluation tools outside the Skill. No development, sampling, P4 or H1 is authorised by this document.

## Evidence and hypothesis

| Seen S1 V3 game | B3 logic | B4 fairness | Regression to reproduce |
|---|---:|---:|---|
| [27B pilot](../evaluation/runs/portability-v3/report.md) | 3/7 | 0/5 | Hiding and planting are recorded, but the alleged theft is missing. |
| [27B repeat](../evaluation/runs/portability-v3-27b-02/rating.json) | 1/7 | 0/5 | A missing dealer study, incompatible key histories and another feasible swap. |
| [35B batch 05](../evaluation/runs/portability-v3-35b-05/rating.json) | 2/7 | 0/5 | Yusuf exits and returns the key, then appears inside. Elena retains plausible access. |

The prior thread reports 35B batch 03 at 1/7 and 0/5. Its original files are unavailable here. Exclude it from reproducible comparisons. The archived games share one seen input. Model family, reasoning settings, token budgets and delivery differed. Parameter count alone cannot explain these results.

[S1 already specifies alternatives and fallback clues](../evaluation/runs/iteration-01/S1/jubensha/references/clue-design.md). Test whether recording decisions once in compact DM tables and checking them before writing prose reduces omissions on each model. Replace repeated instructions where possible. Keep private planning and the answer out of player material.

## Proposed work order

Start a separate candidate from [S1](../evaluation/runs/iteration-01/S1/jubensha/SKILL.md) only after approval. Use the following checks inside one generation without external tools. Reuse the DM guide tables for the resulting facts and evidence references.

### 1. Trace each required answer to evidence

Update references/clue-design.md and assets/evidence-matrix.md. First split the final ballot into separately required claims, including identity, act, mechanism, motive or intent wherever scored. For each, record the following fields.

| Claim ID | Fact IDs | Card IDs and exact observation | Source and limits | Audience and latest guaranteed release | Fallback trigger and card |
|---|---|---|---|---|---|

Work backward from each claim, then forward from the actual player text. A loan proves access to supplies. It cannot establish who used them. Repeated accounts copied from one witness share a source. For each binding branch, remove optional trades, confessions and voluntary disclosures together. Verify that the remaining evidence is jointly available before the vote. Never combine mutually exclusive routes. If the dealer study is withheld, require a scheduled independent source establishing the missing fact. A DM summary is insufficient.

**Pass** when every required claim on every binding route has a complete, timely path. Record unsupported claims over total claims per route. Target zero unsupported claims.

### 2. Try to defeat the intended solution

Update references/clue-design.md and the answer key in SKILL.md. For each route, reconstruct the case from the guaranteed player material alone. Test each plausible actor and the strongest competing method or motive, including accident when intent matters.

| Rival account | Facts it fits | Necessary condition | Released observation that contradicts it | Card ID and round |
|---|---|---|---|---|

Give the rival every opportunity consistent with the text. For example, if Elena also has a key, a flicker proves neither identity nor exclusive access. Check whether an independent observation rules out her use of the room throughout the feasible interval. If a shorter swap still fits, the duration needs support. Silence, suspicious behaviour and the sealed answer cannot eliminate a rival.

**Pass** when the intended answer fits every reliable observation and exactly one answer survives at the precision the ballot demands. Zero survivors sends the case back to the timeline. Multiple survivors require a discriminating clue or a simpler incident. Narrow optional precision consistently across the ballot and scoring key while preserving required user constraints and a unique central truth.

### 3. Check state changes before and after drafting

Update assets/timeline-template.md, assets/character-template.md and references/consistency-checklist.md. Establish the factual sequence before step 1. Run this check again after drafting A–E.

- For each event record time range, actor, origin, destination, travel time, object holder before and after, door state, access mechanism and actual witnesses. Include staff. Require each start state to follow from the preceding end state. Distinguish possession, concealment and transfer.
- Replay each actor and object separately. Reject overlapping actions, unsupported re-entry, a bolt operated from the wrong side and an exit incompatible with the next photograph. If the key returns outside, an inside rescue needs a feasible intervening event.
- Map every private fact to a source and earliest learning time. Label deliberate lies and mistaken testimony in the DM guide. Compare the timeline with public prompts, each booklet, card text, release instructions and sealed reconstruction. Check that no opening booklet reveals the complete ballot.
- Repair the earliest broken event, regenerate dependent passages and rerun steps 1–3 before delivery. If complexity prevents reconciliation, remove an optional detour or redundant prop. Preserve mandatory themes, player agency and the supported input. Never patch a returned experimental game.

**Pass** with zero unexplained transitions, knowledge leaks or conflicting authoritative accounts. Log the first conflicting IDs and all affected sections for each failure.

## Evaluation after separate approval

1. **Desk review.** Use the three archived failures above as negative controls. For each, record the exact passage, failing check, expected repair and a counterexample that should pass, such as a documented return through an accessible entrance. Check all three controls are caught and intentional lies remain legal. Freeze candidate files, hashes and review results before sampling.
2. **Portability pilot.** Within each model pair S1 with the candidate on seen V3 and V4. Reverse arm order on V4. Hold wrapper, input, endpoint, sampling, thinking mode and cap fixed within model. Register settings and costs before dispatch. Plan eight generations and eight shuffled anonymous R1 ratings. Add four passive first-seat V4 solves and four separate comparisons for 24 calls total. Use [automatic delivery](DELIVERY.md) for fresh review roles. Preserve failures, truncations and original outputs. No best-of selection.
3. **Decision.** Report paired B3 and B4 changes by model and case, all six scores, critical failures, coverage, surviving rivals, state conflicts, length and blind findings. Proposed pilot targets for each candidate game are B3 ≥ 6/7, B4 ≥ 4/5, zero critical deductions and all three checks passed. Require improved mean B3 and B4 within each model and no new answer leaks. Investigate any blind counterexample separately without changing R1 points. Missing evidence leaves the result pending. If a target fails, return to the earliest failed check and record the revision for Q6.
4. **Selection boundary.** Pilot targets guide development only. Follow [P3d](RUNBOOK.md#6-p3d-candidate-review) separately for selection with fresh cases replacing the already seen V3/V4. Preserve the critical-game, mean-score and incumbent tie rule. Keep H1 reserved. Report length as a diagnostic. The course sets no game word cap.
