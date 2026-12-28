# S4 plan · Test the rival before writing the story

2026-12-28 · Proposed. [Evidence review](S4_RESEARCH.md) · [S3 pilot](../evaluation/runs/pilot03/report.md) · [Earlier targets](PORTABILITY_PLAN.md)

**Decision.** Retain [S1](../evaluation/runs/iteration-01/S1/jubensha/SKILL.md). Preserve S0–S3. This plan authorises no implementation, inference, selection or submission. The immediate next task after design approval is the four desk checks below.

## 1. Reproduce the failures

Record the line or card, the competing account, the missing observation and a passing contrast for each case. Treat the proposed contrasts as tests of a rule. Never edit the historic games or reuse their plots as examples in the Skill.

| S3 source | Counterexample that must fail verification | Passing contrast to test |
|---|---|---|
| [27B V3](../evaluation/runs/pilot03/2733/rating.json) | Wax connects Kaelen to wax handling. Elara could still use the original key. | Account for the original key throughout the relevant interval and test whether the copy was used by the alleged actor. Custody alone cannot prove use. |
| [27B V4](../evaluation/runs/pilot03/2734/output.md) | Both twins remember replacing the same page. A rescue plus a prior repair also fits. | Identify one transfer and a trace that dates it. Mark any mistaken memory with a source and an accessible correction. |
| [35B V3](../evaluation/runs/pilot03/3533/rating.json) | Heinrich can reach the scene in time. An outside responder operates an interior bolt. | Recalculate the fastest feasible rival route and trace the side of the bolt at each operation. Reject an exclusion based on average walking time alone. |
| [35B V4](../evaluation/runs/pilot03/3534/rating.json) | A moving flame can damage both surfaces. Two marks do not establish two actors. | Require independent evidence of the second person's action. Remove it and verify that the solo explanation becomes possible again. |

Exit when all four failures are caught, each contrast has a stated assumption, and a harmless difference in unscored detail leaves the answer valid. Save the worksheet alongside the candidate.

## 2. Design a small case before expanding it

Start a separate seven-file candidate from S1. Port useful S3 checks selectively. Preserve the English Set 11 contract, error handling, four to six players plus DM, all A–E parts, individual objectives and consequential endings. Replace duplicated checks to limit instruction growth. Keep the planning work private and use compact DM records for essential results.

| Order and file | Required behaviour | Repair on failure |
|---|---|---|
| 1 · SKILL.md and narrative guide | Fix one central incident and the factual questions to be scored. Separate the past from a discretionary vote. Choose the fewest actors and state changes the premise needs. | Simplify a detour or redundant prop. Keep the requested challenge and every role's discovery. |
| 2 · Timeline template | For each event establish actor, time interval, starting location, access, action, resulting location, object custody and direct observers. Include staff, travel, return and setup. | Repair the first broken transition before deriving observations. Replay from that point. |
| 3 · Clue guide and evidence matrix | Construct the intended account and a plausible alternative for every feasible actor. Test other methods, motive, preparation, collusion and accident where material. Apply the rule below to each binding route. | Add a discriminating observation or redesign the event. Never exclude a rival by assertion. |
| 4 · Evidence and character templates | Assign each observation a source, recipient, availability time and unconditional fallback if essential. Give players reasons to exchange information early. | Remove all voluntary disclosures together. If an answer disappears, schedule an independent release before commitment. |
| 5 · Booklets and final checklist | Freeze the accepted events. Derive A–E from those same events. Track when each character learned each claim and distinguish lies, mistakes and deductions. | If new prose changes access, timing or motive, return to step 2 and recheck all dependent sections. |

### Decision rule for the evidence matrix

For each binding branch use only observations that can coexist before the decision. First hide the answer key. Try to reconstruct a different answer from those same observations. Label each observation **compatible**, **contradictory** or **unknown** for each account. Require a precise observation and an established rule for every contradiction. Repeating the same witness in multiple documents adds no independent support.

| Guaranteed observation | Intended account | Rival account | Consequence |
|---|---|---|---|
| A person handled a prop earlier | Compatible | Compatible | No exclusion |
| A witness could not see the doorway | Unknown | Unknown | No exclusion |
| A required action takes at least four minutes and the rival has only two | Compatible if the intended actor has sufficient time | Contradictory only if preparation, delegation and bypass are excluded | Check that players know both bounds and the restrictions |

If no account survives, revisit the facts. If two surviving accounts differ on any scored fact, restore the rival and repair the proof. If exactly one factual answer remains, remove its decisive observation and check what changes. Redundant independent evidence is permitted. If the answer still follows only from hidden facts, fail the check. Multiple permitted endings must remain possible.

## 3. Freeze and test after separate approval

1. **Offline review.** Archive the candidate, ordered bundle, S1 diff, hashes, length, worked controls and precise change rationale under a new iteration directory. Verify the wrapper, input bytes, delivery profile and contract. Never modify a pinned runner or historical output. Keep tools and examples outside the submitted Skill.
2. **Paired pilot.** Compare S1 and S4 on seen V3 and V4 within each model. Use Qwen3.6-27B with default thinking and 8,192 max tokens, Qwen4-35B-A3B with thinking disabled and 24,576 max tokens, subject to availability and cost review. Freeze model settings, scope, hashes, order and stopping rules before sampling. Alternate S1 first on V3 and S4 first on V4. Preserve truncations at earned points. If a cap changes, register a separate matched experiment. No best-of sampling.
3. **Budget.** Eight generations, eight shuffled anonymous R1 ratings, four first-seat V4 solves and four separate comparisons total 24 planned calls. Follow [delivery](DELIVERY.md) and [R1](../evaluation/protocol.md). Keep S3 historical results descriptive. A direct S3/S4 causal comparison would require a separately matched arm.
4. **Packet audit.** List opening possession, public release, private receipt, voluntary sharing and trigger conditions separately. Include an already held card even when its public disclosure is optional. Reproduce [Edmund's C4 omission](../evaluation/runs/pilot03/3514/comparison.md) as a negative control. Resolve [Marcus's C5 ambiguity](../evaluation/runs/pilot03/3534/comparison.md) against the actual instructions. If audience or timing remains indeterminate, flag the route and exclude it from clean comparisons. Strip stage directions. Recheck excerpts and lock packet hashes before solving. Lock findings before comparison.
5. **Report.** Per route record the number of unsupported factual claims over required claims, surviving distinct answers, unexplained transitions and premature disclosures. Mark unmeasurable cases explicitly. Record a concrete rival for every failed exclusion. Report paired totals, B1–B6, critical failures, word counts, termination, question depth, role agency and blind findings separately. Report complete pairs alongside the full sample if any output truncates.

## 4. Decide

Each S4 game must reach B3 ≥ 6/7 and B4 ≥ 4/5 with zero critical deductions. Require zero unsupported claims, unexplained state changes and answer leaks, and one surviving central answer on every binding route. Require improved mean B3 and B4 within each model against S1. Reject apparent gains obtained by dropping required claims or making the answer public. Incomplete verification leaves a gate pending.

If any target fails, retain S1 and log the earliest failure, repair hypothesis and same-input evidence for Q6. Passing only qualifies S4 for a separate [P3d review](RUNBOOK.md#6-p3d-candidate-review) using fresh cases. Apply the registered selection rule there. Reserve H1 and keep P4 separate.
