# S7 iteration | Can a shorter event record improve deduction?

**Decision:** keep S1 selected. [S7 design and offline checks](../evaluation/runs/iteration-07/report.md) are complete. [Stage A](../evaluation/runs/pilot07/report.md) failed on both models. Later stages remain proposed. The [Pilot06 review](../evaluation/runs/pilot06/report.md) found no S6 win across four matched pairs. All four S6 games earned 5/5 for themes, but none excluded the strongest alternative (B4.3). Both short 27B games also failed that check. Length alone cannot explain the failures.

## Design to test

Start from frozen S1. Replace repeated planning and audit prose with a compact event record used to draft all five sections. Keep the seven static files, English JSON contract, public premise, personal choices, competing explanations and separate ending vote. Keep the assembled instructions no longer than S1. Do not hard-code the examples below.

1. Plan four to six consequential events. For each record time window, actor, start and end location, action, object before and after, observer, and source. Reject an impossible transition before writing prose. Keep the same time and object state in every section.
2. For each binding question write the true account and one alternative that changes the answer. Describe an observable difference. Put the identifying clue and the distinguishing observation on guaranteed cards before the vote. If no observation can distinguish the accounts, change the event while preserving the question.
3. Derive private memories from the record. Label an intentional cover story separately. Give every player an unresolved discovery and a consequential choice. A player can conceal an act without forgetting it.
4. Solve from public text with all optional speech removed. Remove the discriminator, then restore it. Record which rivals survive each pass. Keep the separate outcome vote, default and personal scoring. Cut repeated exposition before cutting handouts.

## Desk checks before paying for generations

| Archived failure | Test of a new design | Reject when |
|---|---|---|
| [2763](../evaluation/runs/pilot06/2763/rating.json) Arthur's memory conflicts with F6 | Compare action, private recollection and authorised lie. Check that the exhibition is already happening. | A deliberate actor remembers only hearing the break, or the setting moves to preparations. |
| [2764](../evaluation/runs/pilot06/2764/rating.json) earlier swap | Keep the parcel transfer but move the swap earlier. Identify the last verified intact state and who had access after it. | Receiving a parcel or eligibility for an award is the only proof of performing the swap. |
| [3563](../evaluation/runs/pilot06/3563/rating.json) impossible escape | Trace the route with the stated dimensions and travel time. Separately try accidental ignition. | An exit is impassable, or the same facts still support accident and deliberate ignition. |
| [3564](../evaluation/runs/pilot06/3564/rating.json) conflicting dates and positions | Reconstruct one chronology from cards alone. Match every witness to a feasible vantage point. | The same interval is both two and six weeks, or one witness must occupy two places at once. |

## A. Original paired pilot · proposed

After separate approval, freeze hashes, costs, model settings, order and runner before any calls. Check both usage windows and stop at 20% or below in either. Compare S1 and S7 on seen V3 and V4 within each Qwen configuration in Pilot06 order, substituting S7 for S6. Eight new generations, no silent retries. Do not reuse old scores as controls. If testing brevity alone later, hold the event rules fixed and vary only wording.

Use fresh anonymous R1 graders and the registered delivery procedure. For each V4 game lock the first seat and forced releases before independent solving and comparison. Record unsupported claims, alternative solutions, leaks, impossible transitions, word counts, endings, B5 agency and all failures. Inspect any loss of question depth. Publish scores separately by model.

Require every S7 game to reach B3 >= 6/7 and B4 >= 4/5, zero critical deductions, one provable core answer per route and zero unsupported claims, leaks or broken transitions. Both B3 and B4 means must improve over concurrent S1 within each model. Missing checks leave the decision pending. A pass permits fresh P3d validation only. Preserve H1 for P6 and keep the submission directory unchanged.

Run each model in the order V3 S1, V3 S7, V4 S7, V4 S1. Keep the 27B default reasoning setting and 8,192 cap and the 35B disabled thinking setting and 24,576 cap from [Pilot06](../evaluation/runs/pilot06/campaign.md), subject to availability. This is a one-sample regression pilot. A stronger result on the familiar cases does not promote S7. Use [P3d](RUNBOOK.md#6-p3d-candidate-review) on fresh cases for selection.

## B. Repeatability and ablation · diagnostic protocol S7-R

[Repeat01](../evaluation/runs/repeat01/report.md) completed a separately authorised S1-only subset on 27B. The multi-arm options below remain proposed and require fresh controls.

The [frozen R1 protocol](../evaluation/protocol.md) limits ordinary comparisons to one sample per cell. Register S7-R separately before repeated sampling. Keep R1 scoring and role isolation. Change only the treatment set, replication and run order specified here. Preserve A and all previous campaigns separately. No live model call is part of this design task.

**Default diagnostic design.** Start with 27B to limit spending. Use both seen requests and three fresh draws per arm and case. Run S1, S7 and three leave-one-out variants in the same blocks. This includes the 12-game S1/S7 repeatability comparison. If only repeatability is approved, use those two arms alone. A later separate ablation campaign needs new concurrent controls. Replication on 35B is a separate extension. Confirm cost before activating any stage.

| Arm | E events | D deduction and decision | M memory | Contrast |
|---|---|---|---|---|
| S1 | original | original | original | Concurrent baseline |
| S7 | revised | revised | revised | Combined effect vs S1 |
| without-E | original | revised | revised | S7 minus this arm for B3.3 and B3.4 |
| without-D | revised | original | revised | S7 minus this arm for B4.3, then B4.1–4 and B3.7 |
| without-M | revised | revised | original | S7 minus this arm for B3.6 and B5.1 |

Use [the offline assembler](../evaluation/runs/iteration-07/variants.py) and [factor map](../evaluation/runs/iteration-07/report.md). Restore original clauses rather than deleting required instructions. Optional full factorial adds E, D and M alone against S1 to test whether effects depend on other changes. Choose the arm set before F0. A shorter prompt, a different vote and the other changes within each factor are possible confounders. Separate wording-length tests must hold rules constant.

### Order and safeguards

- For each model, block by case and repetition. Use V3 then V4 for draws 1 and 3, V4 then V3 for draw 2. Freeze a random permutation of arms and rotate it by one position per successive block. For two arms use the A order in odd draws and reverse the arms within each case in even draws. Randomise anonymous grading separately. Record the permutation, actual timestamps, provider revision and seeds when exposed. Block numbers do not imply shared randomness.
- Freeze prompt and input hashes, profile, budget, stop conditions, provider settings, costs, active arms and reviewer mapping before calls. Use the same endpoint, cap, sampling settings, wrapper and exact JSON within each model. Track identical output hashes and disclosed caching. Do not deduplicate or assume independent draws.
- Enforce the A quota rule for every stage. Pause on a provider mismatch, missing quota visibility or unclear approval. Save attempts and resume only unstarted cells. No regeneration to improve a weak result. Keep truncations at earned points and no-game responses at zero with a critical flag. Unresolved infrastructure failures remain missing and block conclusions.
- Use [automatic delivery](DELIVERY.md) for fresh packet-only roles. One anonymous grade per game. For each V4 game separately check starting possession, compulsory public and private releases, optional speech, timing and stage directions. Lock and hash the first-seat route, then lock the finding before a separate reviewer sees the solution. Flag uncertain routes. Blind findings stay outside R1 totals.

### Call budget

Each V4 game adds one solver and one comparison. Counts exclude infrastructure incidents. B options are alternatives, not additive.

| Scope | Generations | Ratings | Solves | Comparisons | Total calls |
|---|---:|---:|---:|---:|---:|
| A · both models, two cases, one draw | 8 | 8 | 4 | 4 | 24 |
| B · two arms, one model, three draws | 12 | 12 | 6 | 6 | 36 |
| B · five arms, one model, three draws | 30 | 30 | 15 | 15 | 90 |
| B · eight arms, one model, three draws | 48 | 48 | 24 | 24 | 144 |

A plus the default B design takes 114 calls, including 38 Qwen generations. A second model for B doubles only the B row.

### Analysis and stopping decision

Report individual scores, mean, sample standard deviation, range, critical-game fraction, completion and exact duplicate counts for each model × case × arm. For each matched block compute S7 minus S1 and S7 minus each ablation. Show win/tie/loss, raw B3 and B4, binary item pass counts, B5, unsupported claims, remaining rivals, leaks, broken transitions, word counts and question depth. Keep model and case strata visible. Include a completed-pair sensitivity view alongside full results. Do not select a best sample.

Three draws estimate variability descriptively. Mark a factor promising only if its target pass fraction improves in both cases without a higher critical-game fraction or loss of required question depth. For multiple target items report each and use their equally weighted mean for the screen. Mixed effects remain inconclusive. Investigate a concrete failure before proposing a revision. S7-R cannot override a failed A gate, validate unseen performance or select an arm for submission.
