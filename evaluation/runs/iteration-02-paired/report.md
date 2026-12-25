# Cloud development diagnosis · 25 December 2026

**Keep S1 selected.** S2 gained one point on T2. Both T1 games give one player the entire required answer at the start. A different player can still solve each mystery from the public cards, so the full deduction scores and the loss of player agency are compatible.

## Results

[Scores and trial reviews](scores.md) · [Attempt log](runs.csv) · [Configuration](campaign.md) · [S2 changes](../iteration-02/report.md)

Each score vector follows B1 through B6. Differences are S2 minus S1. Trial links lead to the original games.

| Case | S1 scores | S2 scores | Change by dimension | Total change | Words S1 → S2 |
|---|---|---|---|---:|---:|
| T1 | [q37](q37/output.md) 5/5/7/5/4/3 | [m82](m82/output.md) 5/5/7/5/4/3 | 0/0/0/0/0/0 | 29 → 29 (0) | 3,871 → 3,627 (−244) |
| T2 | [w19](w19/output.md) 5/5/6/5/5/3 | [h54](h54/output.md) 5/5/7/5/5/3 | 0/0/+1/0/0/0 | 29 → 30 (+1) | 3,947 → 3,780 (−167) |
| T3 | [f63](f63/output.md) 5/5/6/5/5/3 | [n28](n28/output.md) 5/5/6/5/5/3 | 0/0/0/0/0/0 | 29 → 29 (0) | 3,814 → 3,962 (+148) |

All six planned games reached the sealed ending with five parts and 4, 5 or 6 booklets as requested. No truncation or critical failures. Two major and three minor deductions. S1 earned 87/90 (mean 29.00), S2 88/90 (29.33). All six exceeded the soft 3,500-word ceiling including markup. Mean length fell from 3,877.3 to 3,789.7 words (2.3%), with a reversal on T3.

One accepted rating per game leaves no within-game variance estimate. The [n28 replacement](n28/review.md) corrected an invalid B3.3 label combination through a fresh complete rating. Keep both responses and count only rating-02. Reproduce the archive checks from the repository root with `python3 -B evaluation/runs/iteration-02-paired/verify_development.py` (13 dispatches). These checks do not independently validate model judgements.

## Q6 failure log and follow-up

Each request links to the exact input. The observations below interpret the archived grades without changing them. Suggested checks remain untested.

| Request and grade | Evidence and consequence | Likely cause and next check |
|---|---|---|
| [q37](q37/input.md) · [B5.1 major](q37/rating-01.json) | Moss knows the early relief, thermal lettering, deliberate repositioning and access deadline. “You couldn’t see the hall feed” leaves confirmation open, yet the key ends at physical emergence before capture. | The unknown falls outside the key. Compare each starting booklet with the minimum answer, including what the player can infer from their own acts. |
| [m82](m82/input.md) · [B5.1 major](m82/rating-01.json) | Kit planned the £60 stop for the memorial, tied and pulled the line and heard the ring. “You couldn't see the pin fall” still leaves no scored question to investigate. | The same defect persists under S2 despite a new mechanism. Reserve a consequential fact for later public evidence and check that the actor cannot infer it at opening. |
| [w19](w19/input.md) · [B3.3 minor](w19/rating-01.json) | F8 puts Bert's exit and inspection at 09:34–35 against C7 and E at 09:33. F9 ends at 09:40 but includes a 09:42 portrait. The two-minute stairs consume the entire interval from each award to its portrait (09:40–42 and 09:46–48). | Grouping events hides travel and handling. Split exit, inspection, ignition, handover, walk and shutter times. Minute precision gives no demonstrated spare time. h54 avoids this conflict on a different route. |
| [f63](f63/input.md) · [B3.7 minor](f63/rating-01.json) | F9 mentions only a post-signal view while C7 needs continuous observation. Kit is told to trade the paired dip already on public C3 in round one. The bargain loses value. | Check each observer's view over time and remove already public facts from trade suggestions at each release. |
| [n28](n28/input.md) · [B3.3 minor](n28/rating-02.json) | “At eight you voted” conflicts with F6–8 and C3–5. Voting ended at 19:56, lock followed at 19:57 and totals came after. | The opening conflates voting with counting. Check the spoken opening against the clock as well as the reveal. T3 exchanges a knowledge defect for a timing defect at equal score. |

## Reconstruction without voluntary disclosures

Use only guaranteed observations for the answers below. Private accounts and the fact register serve as consistency checks. This is a retrospective reading with access to the keys, not a blind solve.

- **q37.** The 20-second screen passage fits the relief before 19:12. C1/C4 place Moss alone despite Kit's schedule. C5 sees letters upstream of Dev's mixer, defeating C2's rehearsal explanation. C6–8 trace the chipped, sealed sign through coating and reheating. Repeated adjustment plus the refused appeal and contract deadline (C3) support deliberate pressure for free access over accidental warming. Jo need not hear the handover.
- **m82.** Kit can cover the six seconds to the recess before bidding. Sal sees the pull and Pike sees sideways extraction from firm wax. The guarded continuous line (C4–7) connects those partial views and excludes melting or Sal pulling. Bea saw the message sent. The promised trigger matches the audio and jerk (C3/C7–8). A display test does not explain that match or the Rose memorial incentive when a higher bid better serves breakfasts (C2).
- **w19.** C3/C5 show two separate drops, excluding replay. The guard, empty hook and reinspection (C7) distinguish Bert's installation from Sol's loan. The advance request and fee terms (C8–9) distinguish planned profit from a loose spare without proving payment. Both papers are real (C2). The loop has no authority (C6). Yu's 21 precedes the sealed lower drop (C1/C4–5), so the first sound cannot decide the award.
- **h54.** Bea's 30-second walk fits 10:00–02 while Jo retains the apparatus. C2–4 show Pike clipped out before Bell alone could replace it. The recorded count and double pull follow the apparent warning rule (C1/C4). The sealed wick on continuous film and mirror test at the photographed angle (C5–7) exclude a briefly real second flame. Pike stands. A private plea cannot change the drum contents. Hidden favouritism is outside the required finding.
- **f63.** Ten seconds to the tray fits the two-minute turns. Nell stays in the bay. C1–3 isolate turn three and C7 keeps the second wick capped, giving Near KEEP 3–2. The stop angle and covered-steel repeat (C5–6/C8) explain the extra point only at Far. The nurse's request and wrap delivery establish care. Gil's conditional offer (C4) supplies incentive alone. The proof depends on C7's fuller observation, not Gil speaking.
- **n28.** The 20:12–18 trip allows two one-minute corridor walks and two ten-second porch crossings. Nell retains the key. C1/C3–4/C7 give the room face authority and two close against four retain. C6–7 align all six numbered beads after horizontal reversal, which cannot reverse heights. C2/C7–8 identify the inverted legend. C5–7 show Sol grouped the upper four as close, excluding simple addition error. Deliberate imitation of a mistake remains possible. The key excludes intent.

## Comparison with Windows

[Windows](../paired-02/report.md) used R1-Astra-W with dash labels for both arms. Cloud used R1-T with Markdown headings for S2. Windows separately scored 87 and 88 with changes +1, +2, −2. Cloud recorded 0, +1, 0. The same three inputs recur across campaigns. Do not pool scores or attribute differences to transport.

Windows T1 regained a discovery under S2 but Windows T3 lost one and weakened the terminal-room requirement. Cloud T1 shows the opening problem in both arms. Windows T2 lost time at a camera waypoint. Cloud T2 compresses the portrait walk into a register entry. Neither S2 game recreates the original clerk recovery. Windows length fell 7.6% with five oversize games. Cloud's smaller reduction left all six oversize.

No Cloud key requires ruling out every remote helper or distinguishing surnames from given names. A witnessed message in m82 proves a particular plan. It cannot establish that all other channels were closed. The n28 explanation of good faith exceeds what its key tests. These cases leave the earlier coaching, field identity and intentional reversal risks open. Preserve S1 pending approved fresh validation and blind review.
