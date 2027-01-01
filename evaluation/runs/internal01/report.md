# Internal01 · S8 component study on Qwen3.6-27B

**Closed with four missing outcomes. Keep S8 unchanged.** S8 returned six assessable games. S1 returned four substantial games, one public overview and one premise. The difference in delivery matters for a single-call Skill. Excluding both affected pairs reverses the apparent total-score advantage. No revision decision or generalisation claim follows from these data.

[Design](campaign.md) · [Frozen assignments](schedule.json) · [Thirty rows](results.csv) · [Scores, SD, range, W/T/L and item counts](results.md) · [Mechanisms, source files and paired sensitivity](evidence.md) · [Blind review](blind.md) · [Incidents](incidents.md)

## Outcomes

Means are out of 30 and use available responses. A missing response has no score. The no-game response counts as zero. The fragment earns the points its contents support. Draw order appears within each cell.

| Arm | V3 scores | V4 scores | Responses | Mean | Difference from S1 on matched substantial games, V3 / V4 |
|---|---|---|---:|---:|---|
| S1 | 19, 0, 20 | 22, 6, 20 | 6/6 | 14.50 | Reference |
| S1 + O, activity and originality | 18, 18, 18 | 21, 18, 18 | 6/6 | 18.50 | −1.50 (2) / −1.50 (2) |
| S1 + K, opening knowledge | missing, 13, 19 | 20, missing, 18 | 4/6 | 17.50 | −1.00 (1) / −2.00 (2) |
| S1 + T, timeline replay | 17, missing, 18 | 22, 20, missing | 4/6 | 19.25 | −2.00 (2) / 0.00 (1) |
| S8, all three | 15, 18, 19 | 18, 20, 19 | 6/6 | 18.17 | −2.50 (2) / −2.50 (2) |

Parentheses show matched pair counts. All 26 responses ended with provider status stop. In particular, [c19](c19/output.md) only fills the input schema, while [c15](c15/output.md) contains a public opening but no playable remainder. Both are second draws for S1. Its four remaining games average 20.25 versus 17.75 for the same S8 draws. The all-response difference is +3.67 for S8. The reduced view conditions on what the model delivered, so neither comparison isolates a causal effect. The automatic stop filter in [results](results.md) retains c15. The additional sensitivity table in [evidence](evidence.md) explicitly removes it.

The [c28 grader](c28/rating.json) reported editing quotation marks and one failure type after the required single write. No score change was reported, but the initial bytes are unavailable. Excluding that pair alone leaves S8 minus S1 at +5.00 on V4 (two pairs). Also excluding c15 leaves −4.00 on V4 (one pair). This issue does not affect the individual O, K or T comparisons.

## What each change did

**O · 177 additional words.** The coordinator judged that a necessary inference depended on local activity in 3/3 O games versus 0/3 S1 on V3 and 3/3 versus 2/3 on V4. Removing the two weak S1 pairs leaves 2/2 versus 0/2 and 2/2 versus 2/2. For example, [c17](c17/output.md) connects the ship's list to the slant of seal wax. [c09](c09/output.md) requires school key profiles to bypass the obstructed tumbler. Recognition still recurs in c17, c13 and c30. The task-specific criterion is subjective and the coordinator knew the arms. B1.5 in the automatic table is a secondary theme measure. The apparent V4 gain disappears in the sensitivity view. This does not demonstrate unseen originality.

**K · 80 additional words.** The matched average of B5.1 and B3.6 changed by zero on both prompts. K earned B5.1 on 0/2 V3 and 1/2 V4. No graded game passed B3.6. In [c16](c16/rating.json), Layla's own candle lighting and sleeve drip are marked unknown despite her participation. The solution still contains conflicting draft alternatives. A stronger opening-knowledge instruction did not consistently reconcile facts with the booklets.

**T · 17 additional words.** In V4 both available T games passed both chronology and routes, versus neither T game on V3. The equal-weight paired target differences were −25 and +75 percentage points on V3 and V4. With c15 removed, the V4 gain falls to +50 points on one pair. [c14](c14/transcription.json) aligns the key log with retrieval and departure, but [c01](c01/transcription.json) treats the interval from 19:10 to 19:12 as two seconds. [c10](c10/rating.json) uses coarse day labels. Its question asks what happened with one award ballot, which does not test minute-level reconstruction as deeply as c14. The high T mean is especially sensitive to missing draws and question depth.

**Proof and play.** All 25 graded responses received at least one critical flag. None passed B4.1–B4.4, covering reliable joint access, inferential sufficiency, strongest-rival exclusion and explanation of major clues. The remaining B4.5 can still earn credit. In [c13](c13/comparison.md) an ordinary walking time cannot exclude a run. In [c14](c14/comparison.md) the solver identified the pair but lacked proof that both were indispensable. In [c28](c28/comparison.md) elapsed burn time and swap duration differ. These examples support checking necessity and delivery separately from a correct first-seat choice. All three additions leave the core clue and evidence templates unchanged.

## Scope and audit

The user [approved](approval.md) this round while quota was invisible. Five arms used fresh controls, three draws per familiar case and six rotated blocks. O, K and T were added separately to S1. This design cannot isolate interactions or added length. Prompt sampling seeds and backend revision were unavailable. No previous scores entered the tables.

Thirty primary requests produced 25 responses and five pre-header timeouts. After all primaries, [one supplement per missing cell](supplement-approval.md) recovered c10. c04 and c26 timed out again. c12 and c18 returned HTTP 503. No further attempts are authorised. The 26 returns reported 365,296 total tokens. Billing for failed calls and actual cost are unknown. No byte-identical returns were observed.

The preregistered full design remains incomplete. The [closure audit](audit_closed.py) checks all available records including 25 anonymous grades, 13 findings and 13 comparisons. c15 has no solution to verify. Seven planned review slots lacked source material, and c19 has no grade. The original full check must not be reported as passed. The derived scripts skip only c19 and the exhausted failures in grade order. c01 and c14 use separate JSON transcriptions. Reviewers share a model family and the observations are correlated.

From the repository root, verify the closed archive without network access.

```sh
p=evaluation/runs/internal01
python3 -B "$p/audit_closed.py"
python3 -B "$p/analyse.py" --no-game c19 | cmp - "$p/results.md"
python3 -B "$p/analyse.py" --csv --no-game c19 | cmp - "$p/results.csv"
python3 -B "$p/summary.py" | cmp - "$p/evidence.md"
(cd "$p" && sha256sum --quiet -c SHA256SUMS)
```
