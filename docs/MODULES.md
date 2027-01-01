# Jubensha modules and final ablation options

2027-01-01 · Offline review of 4b87917. No model calls, registration or release change. S8 is the submitted-package design, S1 the historical comparison baseline. [S7-R](S7_PLAN.md) remains a separate proposal. [Rubric](../evaluation/rubric.md) · [Offline assembler](../evaluation/module_audit.py)

## What the versions actually share

S0 already required fact IDs, rival accounts, public fallback, multiple endings and an audit. S1 distributed these duties across seven files and made handoffs explicit. S2, S3, S4, S5, S7 and S8 each branch from S1. S6 continues S5. Similar ideas in later candidates do not imply inheritance.

| File key | Component | Produces and passes on | Failure to inspect |
|---|---|---|---|
| W | SKILL.md | Input validation, build order, A–E output and host instructions | A rule prescribed in a guide is never invoked |
| N | references/narrative-design.md | Setting-specific conflict, use of themes, stakes and consequential decision | Same trick survives a change of occupation |
| T | assets/timeline-template.md | Fact IDs, locations, times, possession, access and observers | Two scenes require an impossible journey |
| C | assets/character-template.md | Source of knowledge, allowed deception, bargaining and success tests | A participant forgets their own act or starts with every answer |
| G | references/clue-design.md | Rival hypotheses and distinguishing observations | Evidence of access is treated as proof of action |
| X | assets/evidence-matrix.md | Claim, actual card text, audience, release, limits and DM key | The decisive detail exists only in the key |
| A | references/consistency-checklist.md | Replay, evidence audit and rulings, followed by repair at source | A corrected timeline leaves the script or a booklet stale |

Read W first. N sets the problem, T constrains C and G, X ties clues to legal play, and A checks the result against W. The build order varies. In S4 the evidence test precedes the role expansion. Replacing a template without its build and audit steps can leave conflicting instructions.

## Version inventory

Changed files are byte comparisons to the listed reference. Word counts include each archive's own labels. S0 is a single source file from commit a7bc6c3. S2 uses different assembly labels. Scores below come from separate campaigns with different settings and cannot form a leaderboard.

| Version | Reference · changed files | Words | Distinctive design | Observed limit |
|---|---|---:|---|---|
| S0 | Single file | 1,504 | Conflict, theme removal, fixed truth, agency, backwards clues and decisions in one prompt | [Validation](../evaluation/runs/iteration-01/report.md) averaged 28/30. A comparison with S1 changes wording and structure together. |
| S1 | S0 · all seven | 2,068 | Reusable registers, explicit SAY blocks, sealed key and six audit passes | [Repeat01](../evaluation/runs/repeat01/report.md) on 27B had five critical games out of six. Only one excluded the strongest rival. |
| [S2](../evaluation/runs/iteration-02/report.md) | S1 · W T G X A | 2,376 | Check staff travel and handling, lock the exact field being compared, test remote help and forced observations | [Validation](../evaluation/runs/validation-02/report.md) 59/60 vs S1 60/60. Opening knowledge cost one point. |
| [S3](../evaluation/runs/iteration-03/report.md) | S1 · W T C G X A | 2,323 | Explicit before/after states, lock side, evidence for each scored claim on every binding route | [Pilot03](../evaluation/runs/pilot03/report.md) B4 was 0/5 in all four S3 games. One S1 comparator truncated. |
| [S4](../evaluation/runs/iteration-04/report.md) | S1 · all seven | 1,955 | Fix scored claims first. Classify observations as compatible, contradictory or unknown. Group surviving accounts by answer and remove the decisive clue. | [Pilot04](../evaluation/runs/pilot04/report.md) lost all four pairs. A private reasoning exercise can leave the player-facing proof incomplete. |
| [S5](../evaluation/runs/iteration-05/report.md) | S1 · W G X A | 2,269 | Write handouts before the key, quote decisive words, trace custody to use and separate each finding from the action vote | [Pilot05](../evaluation/runs/pilot05/report.md) one win, three ties. Every game had a critical deduction. |
| [S6](../evaluation/runs/iteration-06/report.md) | S5 · W C G X A | 2,399 | Compulsory public round before branching, two observations per finding and a discovery for each seat | [Pilot06](../evaluation/runs/pilot06/report.md) three losses, one tie. No S6 game passed B4.3. Public access alone cannot exclude a helper. |
| [S7](../evaluation/runs/iteration-07/report.md) | S1 · W T C G X A | 1,915 | Four to six central events, explicit rival removal and restoration, separate memory from excuses | [Pilot07](../evaluation/runs/pilot07/report.md) one win, three losses. Both arms failed B4.3 in all four pairs. |
| [S8](../evaluation/runs/iteration-08/report.md) | S1 · W N A | 2,342 | Derive the incident from local work, limit optical repetition, solve from each opening booklet, replay individual positions | [Release02](../evaluation/runs/release02/review.md) H2 distinct, 28 twice, with a timing conflict. No paired 27B estimate. |

S8 retains S1's T, C, G and X verbatim. Its knowledge intervention is in the audit, not the character template. S8 changes three things together. The narrative intervention couples build step 1 to the new N section. The audit adds a scored-question check and a separate sentence on individual positions. Comparing S8 and S1 cannot isolate those three effects. The historical [S1 originality failure](../evaluation/runs/release01/review.md) remains evidence of a risk, not a matched S8 control.

## Factors that can be restored to S1

| Factor | Exact intervention from S7 | Primary checks | Guard against |
|---|---|---|---|
| E · events | T, W build 2, A pass 2 | B3.3 chronology and B3.4 routes | Dropping a transfer to fit six events |
| M · memory | C, W build 3, A pass 3 | B3.6 knowledge sources and B5.1 starting information | Removing a witness's own memory |
| D · deduction and decision | G, X, W build 4–5, A passes 5–6 | B4.3 strongest rival | An easier question or better ballot inflating the score |
| S8 revision | W build 1, N addition, A appendix | B5.1, mechanism reuse and B3.3 separately | Attributing a package difference to originality alone |

Example of the D check. A key receipt establishes possession. It does not prove the holder opened the door. Name a rival who could have borrowed the key. Trace exactly which compulsory observation contradicts the handoff during the entire feasible interval. Remove it and ask whether the rival returns. Restore it and retest. If another proof remains, identify it. A missing witness or weaker motive is insufficient. This is a reviewer example and must stay out of generator packets.

## Proposed final diagnostic on Qwen3.6-27B

Primary question: does D improve exclusion of the strongest rival on the S8 submission background? Use the same substitution on S1 to check background dependence. Reuse the [S7 assembler](../evaluation/runs/iteration-07/variants.py). A zero below restores S1 wording. The S8 column switches the complete release revision. This is a limited factorial design, not the full S7 factorial.

| Arm | E | D | M | S8 | Words | Contrast |
|---|---:|---:|---:|---:|---:|---|
| S1 | 0 | 0 | 0 | 0 | 2,068 | Fresh historical control |
| D | 0 | 1 | 0 | 0 | 2,005 | D minus S1 |
| S8 | 0 | 0 | 0 | 1 | 2,342 | Fresh release control |
| S8+D | 0 | 1 | 0 | 1 | 2,279 | S8+D minus S8 |
| S7 | 1 | 1 | 1 | 0 | 1,915 | All S7 changes together |
| without-E | 0 | 1 | 1 | 0 | 1,875 | S7 minus without-E |
| without-D | 1 | 0 | 1 | 0 | 1,978 | S7 minus without-D |
| without-M | 1 | 1 | 0 | 0 | 2,045 | S7 minus without-M |

**Recommended scope for a final component review:** all eight arms. If the sole priority is D in the current release, use the first four. Choose once before registration. Both D substitutions shorten the input by 63 words. This balances the length change across backgrounds, but does not separate length from D. D includes voting rules. Track B2.4 separately. A pure proof-versus-voting experiment would require another split.

| Alternative scope | Games | Anonymous grades | V4 blind solves | V4 comparisons | Total calls |
|---|---:|---:|---:|---:|---:|
| First four arms | 24 | 24 | 12 | 12 | 72 |
| Original S7-R five arms only | 30 | 30 | 15 | 15 | 90 |
| All eight above | 48 | 48 | 24 | 24 | 144 |

Each arm has three draws each on seen V3 and V4. No historical draws substituted. No 35B, extra originality judges or incident retries included. Costs unknown. V3/V4 can reveal repeated mechanisms but cannot certify unseen originality. Keep release scores outside this analysis.

### Execution and interpretation

1. Before calls register a separate diagnostic campaign. Follow [S7-R safeguards](S7_PLAN.md), [runbook](RUNBOOK.md) and [delivery](DELIVERY.md). Freeze arm names, hashes, exact V3/V4 requests, wrapper, provider revision where available, model parameters, cost ceiling, quota check, seed and reviewer assignment. Prior quota exceptions have expired.
2. Use six blocks in order V3, V4, V4, V3, V3, V4. Randomise arms once and rotate by one per block. Log actual order and duplicates. Shuffle grading separately. Never pass arm names, comparison files or old ratings to graders. A block controls run order, not the model's hidden randomness.
3. Keep R1 intact. For each finding record the rival, required condition, guaranteed words, recipient, deadline, counterexample after deletion and survivors after restoration. Record jointly available evidence (B4.1), inferential sufficiency (B4.2), discrimination (B4.3) and explanation (B4.4) separately. B3.7 checks actual delivery. A correct first-seat choice alone does not establish uniqueness. Lock V4 routes and findings before comparison.
4. Within each case report B4.3 passes out of three per arm. Compute the primary difference S8+D minus S8, then D minus S1. Subtract the second difference from the first to describe background dependence. For the other four arms use the leave-one-out comparisons above. E and M use equally weighted target pass fractions, with each item also reported. No estimate of every two-way interaction is available.
5. Report raw scores, mean, sample SD, range, paired wins/ties/losses, critical-game rate, missing and truncated outputs, duplicates, words, question depth and B5 by case. Score truncations as earned and no-game responses as zero with a critical flag. Keep unresolved infrastructure failures missing and block conclusions. Include completed pairs separately. No best-of selection.
6. Call a factor promising only if the target improves on both cases with no increase in critical-game rate or loss of question depth in either. Inspect contrary examples. With three draws, a single pass shifts the rate by 33 percentage points. Mixed results remain inconclusive. No automatic release change.

### Offline checks

From the repository root run `python3 -B evaluation/module_audit.py` to check S0 and all eight modular manifests, print changed paths and compute the eight bundle hashes. Use `python3 -B evaluation/module_audit.py --arm S8+D` for one unlabelled experimental condition with the seven normal resource labels. The tool writes only to stdout. It checks S1, S7 and S8 byte for byte and rejects conflicting edits. F0 must still freeze the actual wrapper and input bytes. No files in submission or either release archive need changing.
