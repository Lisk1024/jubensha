# Iteration 02 | S2 candidate, pending review

Source archive commit d0908e4effddbaccc5f3eac047afb9c7f28dd54b. Coordinator: Codex, 2026-12-21. Scope: S2 development only. S1 remains selected. No P4 game, held-out design or submission replacement.

## Evidence and repair decisions

| Prior evidence | Change | Acceptance test for the next run |
|---|---|---|
| Iteration 01 j08 B3.4, clerk recovery short by two minutes | Include staff travel and handling from actual last location | Recompute arrival against next event, reject negative slack |
| Iteration 01 k33 B3.1, surname versus given name | Lock the field being checked | Match task, card, testimony and sealed solution |
| Supplemental S0 L7C B4.1-4.4, visitors excluded but remote help possible | Separate channels and require discriminating evidence | Withhold all voluntary disclosures and reconstruct only from forced observations |
| Supplemental S0 M6P B4.1-4.4, accurate marks compatible with deliberate reversal | Separate observation, interpretation and intent | A knowing act must be distinguishable from a mistake before voting |
| Supplemental M6P B3.4 and B3.6, viewing geometry and private goal leakage | Track face and viewer independently, audit objective text | Trace the view after rotation and check every implication against starting knowledge |

The supplemental cases concern S0. They motivate robustness checks and are not S1 failures. V1 and V2 informed this revision and are exploratory for S2. Historical scores cannot establish improvement.

## Manual counterexample walkthroughs

1. A fictional worker released at 10:00 needs three minutes walking and one minute handling before a 10:02 action. Earliest ready 10:04. Move the action to 10:04 or later and update all dependent releases. At 10:04 the check passes exactly.
2. A card establishes only a family name. A key requiring the spelling of a given name fails. Narrow all references to the family name if that answers the core question, otherwise supply a given-name source.
3. With all voluntary speech removed, a guarded door leaves a phone call possible. Reject an unassisted finding until a forced source covers the open channel, or require only the independently established physical act.
4. An accurate tally plus reversed labels supports both mistake and deceit. Require independent evidence of prior knowledge and deliberate choice or drop intent from scoring if peripheral.

These are specification checks, not generations. No blind solve, model score or portability result. The extra checks may increase length. Monitor truncation.

## Reproduction and next step

Use S2/jubensha as the seven-file candidate. assembled.md supplies the same instructions in package order for text-only use. Send a valid JSON object separately. changes.diff compares S1 to S2. Keep evaluation materials outside the Skill.

Archive CRC and both frozen SHA-256 lists verified in Python. Input contract unchanged. Git history and tags unavailable in the ZIP. The pinned dispatch helper requires /tmp and POSIX quoted heredocs, unavailable in this Windows PowerShell workspace. No formal packets dispatched. No changes to pinned tools.

On the compatible Cloud runner, verify source revision and pins per docs/RUNBOOK.md. Register a new campaign before dispatch. Use the same development inputs T1-T3 for paired fresh S1 and S2 runs under the pinned Astra profile, independent blinded grading with the R1 rubric and preserved raw attempts. Check the primary evidence gap first, plus B3, B4, completeness and length. Report paired changes, including ties and regressions. Keep previous runs separate. Do not promote on manual checks alone.
