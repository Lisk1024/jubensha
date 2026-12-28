# S7 proposal | Can a shorter event record improve deduction?

**Decision:** keep S1 selected. S7 is a plan only. The [Pilot06 review](../evaluation/runs/pilot06/report.md) found no S6 win across four matched pairs. All four S6 games earned 5/5 for themes, but none excluded the strongest alternative (B4.3). Both short 27B games also failed that check. Length alone cannot explain the failures.

## One design change to test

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

## Proposed evaluation

After separate approval, freeze hashes, costs, model settings, order and runner before any calls. Check both usage windows and stop at 20% or below in either. Compare S1 and S7 on seen V3 and V4 within each Qwen configuration in Pilot06 order, substituting S7 for S6. Eight new generations, no silent retries. Do not reuse old scores as controls. If testing brevity alone later, hold the event rules fixed and vary only wording.

Use fresh anonymous R1 graders and the registered delivery procedure. For each V4 game lock the first seat and forced releases before independent solving and comparison. Record unsupported claims, alternative solutions, leaks, impossible transitions, word counts, endings, B5 agency and all failures. Inspect any loss of question depth. Publish scores separately by model.

Require every S7 game to reach B3 >= 6/7 and B4 >= 4/5, zero critical deductions, one provable core answer per route and zero unsupported claims, leaks or broken transitions. Both B3 and B4 means must improve over concurrent S1 within each model. Missing checks leave the decision pending. A pass permits fresh P3d validation only. Preserve H1 for P6 and keep the submission directory unchanged.
