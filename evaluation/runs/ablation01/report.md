# Final 27B ablation · 1 January 2027

**Keep S8 unchanged.** None of the tested modules improved its target on both cases. The most consistent failure was access to proof. Across 47 assessable games, zero met the withholding test for indispensable evidence (B4.1), two supported all essential inferences (B4.2), three excluded the strongest rival (B4.3) and zero adequately explained every major clue (B4.4). These are diagnostic rubric results on two familiar prompts. They do not regrade the submitted game.

[Arm definitions](../../../docs/MODULES.md) · [Tables and individual item counts](results.md) · [Cell data](results.csv) · [Evidence index and sensitivity](evidence.md) · [Blind review](blind.md) · [Incidents](incidents.md)

## What changed

Each entry below shows the mean out of 30 across three scheduled draws and the number of B4.3 passes. D combines discrimination and voting rules. E constrains event chronology and routes. M constrains sources of character knowledge. D alone means S1 with D. Each “without” arm restores the named S7 component to its S1 form.

| Arm | V3 mean | V3 passes | V4 mean | V4 passes | Critical outcomes / 6 |
|---|---:|---:|---:|---:|---:|
| S8+D | 17.33 | 0 | 16.00 | 0 | 6 |
| S8 | 18.00 | 0 | 19.33 | 1 | 5 |
| D | 19.33 | 0 | 18.33 | 0 | 6 |
| S1 | 17.33 | 0 | 20.33 | 1 | 6 |
| S7 | 19.00 | 0 | 19.67 | 0 | 6 |
| without-E | 18.67 | 0 | 20.33 | 0 | 6 |
| without-D | 19.33 | 0 | 20.33 | 1 | 6 |
| without-M | 11.67 | 0 | 19.00 | 0 | 6 |

A critical outcome means at least one grader flag or a no-game return. Graders flagged 46 of 47 games. Only c17 avoided a critical flag, yet it still failed B4.1, B4.2 and B4.4. Severity reflects one review per game and can vary between reviewers.

- **Primary D contrast.** S8+D minus S8 yielded 0 and −33.3 percentage points on B4.3 for V3 and V4. D minus S1 gave the same pair, so both differences of differences are zero. The floor and three draws per case preclude an equivalence claim. On V4, removing the pair containing truncated c20 also removes S8's pass c17. The remaining pairs tie on B4.3 and favor S8 by 2.50 total points. S7 minus without-D also gives 0 and −33.3 points, with the V4 difference coming from truncated c22. Only one game passed setup through scoring (B2.4), in D on V3.
- **E.** S7 minus without-E yielded −16.7 and 0 points on the average of B3.3 and B3.4. On V3 neither arm passed chronology and route passes fell from one to zero. On V4 chronology fell from one to zero while routes rose from one to two. In [c15](c15/rating.json) guards are distracted but the locked classroom still has no explained entry. In [c21](c21/comparison.md) the sighting occurs at 20:02 on a card and 20:45 in the solution.
- **M.** S7 minus without-M yielded +33.3 and −33.3 points. Both arms had zero passes on B3.6 in both cases. Starting information (B5.1) moved from zero to two passes on V3 and two to zero on V4. Excluding the no-game pair cuts the V3 mean total advantage from 7.33 to 2.00 and the target gain to 25 points. In [c04](c04/transcription.json), the recruiter's booklet links her recruit to Clara while her register leaves the identity unknown.
- **Package check.** S7 minus S1 total differences were +2, +1, +2 on V3 and 0, +1, −3 on V4. Wins/ties/losses were 3/0/0 and 1/1/1. The total can improve with no gain on proof. On V4 B5 averaged 2.67 for S8+D against 4.33 for S8. Only two games across both cases passed B3.7.

## How proof breaks

In [c41](c41/transcription.json) a single student can patch damage with a dinner candle and move between sightings. Removing the silhouette leaves both solo and joint accounts alive. Restoring “Same silhouette” still allows both because the observations need not overlap. The [first seat](c41/comparison.md) can choose the intended account without proving it. In [c06](c06/rating.json), a signed replica establishes authorship but leaves Marcus able to use it. The DM's missing-bundle observation never reaches Sophie's account and even that observation permits concealment.

The three passes illustrate a narrower success under cooperation. [c17](c17/rating.json) needs two voices during exertion, matching fabric and Charles's account to counter a solo operator with an aid. The photograph alone leaves that rival alive. [c22](c22/rating.json) uses Julian's sighting of heating, Ophelia's sighting of the bundle and Marcus's placement of Elara to exclude a passive Barnaby. [c48](c48/rating.json) combines Diana's witnessed swap with the damaged original and Penny's joint claim to rebut lone restoration. These routes depend on private observations or conditional cards before voting. Withholding can remove essential support even where a narrower rival has been excluded.

**Question depth and reuse.** V3 ranges from naming the swapper (c06) to explaining method (c32), intent (c39) or a separate disclosure choice (c05). Ledger substitution recurs in c05 and c07, and artwork replacement in c02 and c28. On V4 the mirror and shadow recur in c43 and c47. A credit vote can hide very different demands, from the explicit answer in c20 to resolving a mechanism and eligibility in c17. This qualitative check cannot establish equal depth or unseen originality. There were no byte-identical outputs.

**Next design priority.** For each necessary inference, specify one observable contradiction of the strongest rival and the exact words every required recipient gets before commitment. Remove one speaker at a time, then restore only mandatory releases. If a rival survives, change the observation or narrow the claim. Check the same time, location, access and knowledge source in the guide, printed evidence and booklets. Trace a tied ballot and silence separately. Strip DM adjudication from each player-facing line before locking a blind packet. These are proposed checks, untested in this round.

## Execution and limits

[Registration](campaign.md) · [User approval](approval.md) · [Wave amendment](amendment.md) · [Timeout extension](timeout-approval.md) · [Schedule](schedule.json) · [Review receipts](delivery.json)

Eight operators ran one arm each in three waves after the first request. The registered interleaving was superseded. Time, concurrent load and late supplements can confound arm comparisons. Draw labels pair case and repetition only. Qwen3.6-27B used the frozen Beijing endpoint and an 8,192 max_tokens request setting. Sampling seed and backend revision were unavailable. The two D substitutions each shorten the input by 63 words, so the effects of length, proof and voting edits cannot be separated. Each pass moves a case rate by 33.3 points. Neither this screen nor any blind result selects a release.

The 48 primary attempts produced 45 HTTP 200 returns. Two 503s and one pre-header read timeout without a game each received one authorised supplement after all waves. All three succeeded. Of 48 returned texts, 45 games stopped normally, two reached length (c20 and c22, scored as delivered), and [c31](c31/no-game.md) supplied no game and received zero with a critical flag. The 48 returned requests reported 140,850 input and 520,832 completion tokens, totaling 661,682. Provider accounting can exceed the request setting. Cache counts and actual costs including failed requests are unknown.

Independent packet-only roles used the registered Astra profile. The archive contains 47 grades, 24 first-seat findings and 24 comparisons. No grade was invented for c31. The [incident log](incidents.md) explains separate JSON transcriptions including the grader's c41 B2.3 correction. Blind findings never changed grades. No older scores were pooled.

Run from the repository root for offline verification.

```sh
p=evaluation/runs/ablation01
python3 -B evaluation/module_audit.py
python3 -B "$p/verify.py" --complete
python3 -B "$p/analyse.py" --no-game c31 | cmp - "$p/results.md"
python3 -B "$p/analyse.py" --csv --no-game c31 | cmp - "$p/results.csv"
python3 -B "$p/evidence.py" | cmp - "$p/evidence.md"
```
