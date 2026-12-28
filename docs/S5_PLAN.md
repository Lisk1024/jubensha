# S5 handoff · Can players prove the answer?

**Keep [S1](../evaluation/runs/iteration-01/S1/jubensha/SKILL.md) as the official candidate.** Preserve S0–S4, their manifests, raw attempts, failures and ratings. S4 is a development archive. The submission directory still holds S0 for replay. This handoff authorises no S5 sampling, promotion or P4 work.

## Start here

1. Read the [handoff](HANDOFF.md), [course requirements](REQUIREMENTS.md), [generalisation brief](GENERALISATION.md) and [Pilot04 report](../evaluation/runs/pilot04/report.md). Run the two offline checks in the handoff. Recheck the current user scope.
2. When S5 design is requested, first write a worksheet under a new iteration directory. For each failure below, cite the exact claim, actual player text, surviving rival, first missing fact and a passing contrast. Remove the distinguishing observation to see whether the rival returns. Keep the old games unchanged.
3. Start a separate candidate from the [S1 manifest](../evaluation/runs/iteration-01/S1.sha256). Record a small diff and rationale. Preserve the Set 11 English contract, 4–6 players plus DM, A–E, personal choices and distinct endings. Keep runtime independent of code, retrieval and agents. Keep examples and test machinery outside the Skill.

## What the evidence supports

On V3 and V4, S4 lost all four pairs. Mean B3/B4 moved from 4.5/1.5 to 3.0/0.5 on 27B and from 2.5/1.0 to 2.0/0.5 on 35B. Critical deductions rose from 9 to 18. S1 also had critical problems in every game. The models used different thinking settings and output caps. One sample per cell cannot identify the cause. S4 was already shorter than S1. Treat simplification as a hypothesis to test.

## Priorities and acceptance checks

| Priority and evidence | Failure to reproduce | S5 change to test | Passing contrast |
|---|---|---|---|
| 1 · [2743 Q2 and Q3](../evaluation/runs/pilot04/2743/output.md), [B4](../evaluation/runs/pilot04/2743/rating.json) | The key assumes Hale left before ignition. C2 supplies no such departure. Even cooperative players cannot rule out Hale. | Write the literal guaranteed observations first. Link each scored claim to a short passage, source, audience and release time. Remove every optional trade and confession together. | On each route, a player can contradict the best rival using a timed observation and an established rule. If the only support is in the reveal, redesign the event. |
| 2 · [3543](../evaluation/runs/pilot04/3543/rating.json) and [2744](../evaluation/runs/pilot04/2744/rating.json) | A lantern in Yusuf's bunk does not establish who held it at impact. Two signatures permit one rescuer and a witness. | Separate possession, presence, action and intent. Choose the fewest essential transfers. Test a solo actor, substitution, accident and prior preparation where feasible. | Find specific evidence of each required act. Removing that evidence must reopen the rival unless independent proof remains. Preserve the original question depth. |
| 3 · [Elara](../evaluation/runs/pilot04/2744/route.md) and [Croft](../evaluation/runs/pilot04/3544/comparison.md) | A win condition states the answer. A missing-knowledge note names a third attacker. | Keep the audit in B. In C use observable goals and open questions. Compare each booklet plus starting cards against the complete key. | Every player still needs a consequential discovery. Keep legitimate firsthand knowledge and bargaining leverage. A correct guess after leakage earns no clean blind claim. |
| 4 · [3544](../evaluation/runs/pilot04/3544/output.md), [route](../evaluation/runs/pilot04/3544/route.md) | The dated recording predates the incident. C3 requires uncut audio but supplies an edit. C5 may appear after voting. | Track one clock, original versus copy, custody and actual contents. Distinguish held, voluntarily shared and forced evidence. Specify the exact pre-vote deadline and public substitute. | Replay the passive seat with the delivered text only. Check every transition, including staff travel. Quarantine ambiguous routes and strip DM judgements from player cards. |
| 5 · [3543 rulings](../evaluation/runs/pilot04/3543/output.md) and [3544 rulings](../evaluation/runs/pilot04/3544/rating.json) | Q3 is absent from collection. A 3–2–1 split has no result. A medal ballot cannot answer five factual questions. | Give every required fact a matching public question, response field and key. Keep a separate outcome vote with a final fallback. | Run correct and incorrect accounts, ties, 3–2–1, silence and abstentions. Each path produces one ending and a verdict for every role. |

## Evidence needed before changing selection

- Repeat the worksheet on the baseline. The [27B S1 case](../evaluation/runs/pilot04/2713/rating.json) depends on voluntary evidence too. Avoid treating any version as ground truth.
- Before an approved pilot, register exact versions, hashes, model settings, transport, budget, order and criteria. Follow [delivery](DELIVERY.md). Keep the two provider configurations separate. Preserve failed attempts and all raw replies. Never commit private connection data. Check both Codex usage windows before new calls and stop if either has 20% or less remaining under the current instruction.
- Use V3/V4 only for matched regression. For each binding route record unsupported / required claims, different surviving answers, broken transitions and early leaks. Mark unknown counts explicitly. Record question depth, agency, word count, termination and blind eligibility separately. A perfectly formatted table is insufficient.
- Proposed minimums carry forward the [S4 gates](S4_PLAN.md). Require B3 ≥6/7 and B4 ≥4/5 per game, no critical deductions, no unsupported claims, leaks or unexplained transitions, and one central answer per route. Require improved B3 and B4 means within each model against S1. Incomplete evidence leaves the gate pending.
- Even a pass only merits [P3d review](RUNBOOK.md#6-p3d-candidate-review) on fresh inputs. Register the pair and selection rule before seeing outcomes. Keep H1 unseen until the P6 prerequisites are met. Preserve S1 until a separate decision.
