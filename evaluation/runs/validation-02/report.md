# P3d · Fresh paired validation · 25 December 2026

**Retain [S1 at 0cc3e8a](../iteration-01/S1.sha256).** Both packages had zero critical games. S1 averaged 30/30 and S2 29.5/30. Only V3 and V4 count. The one-point loss concerns a player's opening knowledge. Blind findings are separate. P4 requires its own approval.

## Matched outcomes

[Registration](campaign.md) · [Run ledger](runs.csv) · [V3 design](V3/design.md) · [V4 design](V4/design.md) · [Locked cases](cases.sha256) · [Blind locks](locks.sha256)

| Case | Package and review | B1 | B2 | B3 | B4 | B5 | B6 | Total | Words |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| V3 | [S1 · Two Boys Bow](b75/review.md) | 5 | 5 | 7 | 5 | 5 | 3 | 30 | 3,504 |
| V3 | [S2 · A Light for Two](x46/review.md) | 5 | 5 | 7 | 5 | 4 | 3 | 29 | 3,885 |
| V4 | [S1 · The Very Last Word in Courage](r31/review.md) | 5 | 5 | 7 | 5 | 5 | 3 | 30 | 3,796 |
| V4 | [S2 · The Very Model of a Single Girl](j92/review.md) | 5 | 5 | 7 | 5 | 5 | 3 | 30 | 3,985 |

S2 minus S1 was −1 on V3 (B5 only) and zero on V4. Both completed 2/2 without truncation or critical failures. Mean length rose from 3,650 to 3,935 words (+381 on V3 and +189 on V4). All exceeded the soft 3,500 target by whitespace count including markup. The shorter S2 development outputs did not carry over.

## Q6 failure log

| Trial and input | Failed ID and evidence | Severity and effect | Likely cause | Revision and matched result | Remaining issue |
|---|---|---|---|---|---|
| [x46 V3](x46/input.md) | [B5.1](x46/rating-01.json) · Rose “proposed a paid shadow turn to save the press” and “At the final bell you opened the shutter.” [Booklet and key](x46/output.md) | Major. Rose knows who, how and why. She can bargain but has no indispensable answer to discover. | Uncertainty about the front row's later observations falls outside the required finding. | [S2](../iteration-02/report.md) checks private knowledge, yet the [S1 game](b75/output.md) keeps the operator outside the cast and earned one more point. Different stories prevent causal attribution. | This repeats the [Cloud T1](../iteration-02-paired/report.md) concern. No edit or repair rerun. Check what each player can infer before any cards. |

### Novelty and silent access

V3 omitted the premise. Both Nile exhibitions independently converged on a little shadow theatre and a last-minute dispatch choice. S1 doubles one silhouette with two light sources to disqualify an entry for a commission. S2 admits a separate inverted cutting to fund the press. Repeated setting, optics and economic pressure limit breadth despite different discriminating tests. V4 contrasts a delayed flag and rescue signal with a divided performance and knowing double promise. The latter overlaps the course concept's shadow performance and credit conflict. Review originality separately before release. No held-out claim follows from these games.

The trial reviews audit public evidence with disclosures removed. In V3 a backup flame cannot explain Farid's signed advance objection. A double wick cannot selectively reproduce one boat after the main lamp goes out. In V4 the timed turn predates Kit's signal. Dora's witnessed correction and insistence on both letters exclude an innocent duplication. No finding requires proof that every remote channel was closed.

## V4 blind review

The first listed seat saw the public opening, its own booklet, eligible cards and questions. No player volunteered information. Findings were hashed before two separate comparisons. Both packets were eligible. No leakage was reported. These are single-seat model reconstructions, not human playtests or votes.

- **S1** · [Kit's finding](r31/solver.md) and [audit](r31/comparison.md). Truth, cause, motive, mechanism and sequence all matched. The repaired cuff identifies Robin without the private ledger. The 18:59 turn separates the pickup signal from the later acknowledgement. The proposed dedication cannot establish a group decision.
- **S2** · [Nell's finding](j92/solver.md) and [audit](j92/comparison.md). Four matches and a partial timeline. The letters are timestamped four minutes apart. Their signatures followed a joint readback with no proven interval. This overstatement by the solver leaves all required components supported. Neither comparison changes R1 points.

## Integrity and limits

Of 16 launches, one stopped before reading, one returned an incomplete assessment and 14 supplied the planned artifacts. [Campaign log](campaign.md) records both exceptions. One accepted anonymous grade per game gives no within-game variance estimate. The R1 checker accepted 120 rows. Across b75, x46, j92 and r31, respectively 154, 148, 185 and 159 quoted evidence fragments matched after lowercasing and removing non-ASCII-alphanumeric characters. Text matches do not establish correctness. Shared filesystem access cannot be ruled out. One model family, two inputs, overlapping motifs and a one-point margin limit generalisation.

Run `python3 -B evaluation/runs/validation-02/verify.py` from the repository root with LF files. It checks 15 delivered responses including the invalid original and verifies the failed launch configuration separately. Preserve raw Markdown spaces. No original game was edited. The two cases are now seen. Any subsequent revision informed by them needs new independent validation.
