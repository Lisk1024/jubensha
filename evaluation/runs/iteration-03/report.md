# S3 · Smaller-model design review

2026-12-28. Based on S1 at 0cc3e8a and the [iteration plan](../../../docs/PORTABILITY_PLAN.md) at 849ac57. Scope covers a candidate and desk review only. S1 remains selected.

## Failure checks before drafting

Each row applies the proposed test to an archived passage. Positive controls are hypothetical local checks. They do not repair or rescore archived outputs.

| Source and observation | Failure and earliest repair | Passing contrast |
|---|---|---|
| [27B pilot](../portability-v3/output.md), B F4–F5 “hides it inside the hollow base”, F7 “Finds pedestal empty.” | B3.1. Trace the astrolabe from the base. No taking by Arthur connects these facts to the key. Record an actual transfer with a feasible route and evidence, or change the allegation. | A named removal from the base followed by a witnessed handover accounts for both changes. A witness lying about that event remains legal if the DM identifies the lie. |
| [27B repeat](../portability-v3-27b-02/output.md), B Round 1 “share C3/C5/C7/C8 voluntarily”, E “Aris was in the room <30 seconds” | B4.1 and B4.3. Remove every optional release. The dealer study can vanish. Even with all cards there is no proven minimum swap time. Schedule independent evidence and test a prepared swap. | A public duplicate before voting preserves coverage. An established unavoidable 45-second operation excludes a 30-second window only if advance preparation and assistance cannot bypass it. |
| [35B repeat](../portability-v3-35b-05/output.md), F4–F7 key returned outside at 7:08 then Yusuf inside at rescue. C8 gives Elena a “Backup key”. | B3.4 and B4.3. The rescue lacks a return path. Elena still has access. Resolve the route and the conflicting 7:15 and 7:18 opening times before deriving the clues. | A documented return through a usable entrance restores continuity. Elena remains viable until independent evidence excludes her throughout the feasible interval. |

All three defects are identifiable by hand. The second and third contrasts separate availability from proof and physical possibility from unique identification.

## Candidate and verification

[Entry](S3/jubensha/SKILL.md) · [assembled text](bundle.md) · [manifest](S3.sha256) · [offline verifier](verify.py)

S3 reuses S1's path labels and ordering. It changes the workflow, three templates, clue design and final checklist. Narrative design, input validation and A–E delivery format remain intact. The assembled instructions grow from 2,068 to 2,323 whitespace-delimited words. Longer instructions could compete with game content. Measure truncation and actual claim coverage on both models.

| Manual replay against S3 | Result |
|---|---|
| Trace the pilot object through F7 | The missing transfer fails the timeline and key check. A connected handover passes the custody check. A labelled lie passes only if the physical history remains consistent. |
| Replay the second 27B game with all trades withheld, then restore the study | Without the study the claim lacks a guaranteed source. With the study the short swap still survives. The independent duplicate fixes availability alone. The duration contrast excludes the swap only under the stated conditions. |
| Trace the 35B rescue and test the alternate key | A return event can fix the missing movement but leaves the timing conflict and Elena's opportunity. Require one authoritative rescue time and separate exclusion evidence. |

These are manual rule checks. Model adherence and improvement remain unmeasured. From the repository root run `python3 -B evaluation/runs/iteration-03/verify.py` after verifying the S1 manifest. For an approved pilot register S1 and S3 under the [plan](../../../docs/PORTABILITY_PLAN.md) before sampling. The current replay helper pins S1. Prepare a separate paired runner and check identical wrappers and JSON before any live call. Keep selection separate.
