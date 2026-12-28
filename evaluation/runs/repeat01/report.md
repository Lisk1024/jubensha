# Repeat01 | S1 on Qwen3.6-27B

**Scores varied little across these draws. Evidence quality remained weak.** Five of six games had critical deductions. Only one passed B4.3. None passed B3.3 (chronology), B3.6 (knowledge sources), B3.7 (evidence delivery), B4.4 (explanation) or B5.1 (role information). All failed the composite B2.4 check for runnable procedures. Three first-seat choices matched the intended outcomes. Those choices did not establish unique public solutions.

[Registration](campaign.md) · [Infrastructure exception](events.md) · [Role delivery and hashes](delivery.json) · [Offline verifier](verify.py)

## Results

R1 internal scores out of 30, one fresh grader per game. V3 and V4 are familiar cases. Each mean and sample SD uses three new draws. Critical counts are games with at least one critical row.

| Case | Mean | Sample SD | Range | B3 /7 | B4 /5 | B5 /5 | Critical | Exact duplicate outputs |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| V3 | 17.67 | 0.58 | 17–18 | 2.33 | 0.33 | 3.67 | 3/3 | 0 |
| V4 | 18.67 | 1.15 | 18–20 | 2.67 | 2.00 | 3.67 | 2/3 | 0 |

| Draw | Game | B1 | B2 | B3 | B4 | B5 | B6 | Total | Words | Critical rows |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | [V3](13/output.md) | 5 | 4 | 3 | 0 | 3 | 3 | [18](13/rating.json) | 2295 | B4.1–3 |
| 2 | [V3](23/output.md) | 5 | 3 | 3 | 1 | 4 | 2 | [18](23/transcription.json) | 4107 | B4.1–3 |
| 3 | [V3](33/output.md) | 5 | 4 | 1 | 0 | 4 | 3 | [17](33/rating.json) | 4347 | B3.4, B4.1–3 |
| 1 recovery | [V4](14/output.md) | 5 | 3 | 3 | 3 | 4 | 2 | [20](14/rating.json) | 3561 | None |
| 2 recovery | [V4](24/output.md) | 5 | 4 | 2 | 2 | 3 | 2 | [18](24/rating.json) | 2963 | B4.1, B4.3 |
| 3 | [V4](34/output.md) | 4 | 4 | 3 | 1 | 4 | 2 | [18](34/rating.json) | 3946 | B4.3 |

Pass counts out of three, in [rubric](../../rubric.md) item order within each dimension.

| Case | B1 | B2 | B3 | B4 | B5 | B6 |
|---|---|---|---|---|---|---|
| V3 | 3 3 3 3 3 | 3 2 3 0 3 | 3 2 0 1 1 0 0 | 0 0 0 0 1 | 0 2 3 3 3 | 2 3 3 |
| V4 | 3 2 3 3 3 | 3 3 2 0 3 | 1 3 0 3 1 0 0 | 1 1 1 0 3 | 0 2 3 3 3 | 0 3 3 |

## What recurred

- V3 draw 1 asks for impostor and attacker. A starting booklet supplies both. The pin and portrait allow a different attacker and the departure precedes the stated exit restriction.
- V3 draw 2 asks for culprit and verdict. A note and access fit Julian assisting Elara as well as doing the casting. The heating premise lacks a room temperature and the absence windows differ.
- V3 draw 3 asks for culprit and disposition. Samir could retain the key and stage its loss. The lock moves from inside to outside without an escape route. More words did not prevent this contradiction.
- The V4 scripts all reduce the binding decision to one choice. The first couples an account with an award consequence. The others select a recipient. None independently measures complete reconstruction. Across cases, bargaining and later discovery consistently earn points even when starting knowledge compromises deduction.

## First-seat blind findings

| Route | Finding | Independent comparison |
|---|---|---|
| [Julian](14/route.md) | [Double Act](14/finding.md) | [Two operators supported](14/comparison.md). C2 and C3 constrain solo operation. The specific pair is less certain. The register requires sharing but leaves the audience unclear. This reading gives Julian all three shared cards. |
| [Bun](24/route.md) | [Bun](24/finding.md) | [Correct rescue](24/comparison.md). His private account supplies the clip swap and stomping. Anonymous shoe samples leave reversed roles plausible to outsiders. Praise and reprimand change order. |
| [Elara](34/route.md) | [Joint award](34/finding.md) | [Reasonable suspicion](34/comparison.md). C4 timing differs across sections. A dual-wick candle can have one operator. Meeting and planning do not require joint execution. The recollections disagree about heating and opening. |

The clearest design lead is the contrast between a simultaneous physical requirement and merely counting traces. Test the number of required actors separately from their identities. Check each fact against guaranteed disclosures after removing the most informed speaker. This is a hypothesis for a future controlled test.

## Audit and limits

Eight HTTP attempts for six scheduled cells. Original completion V3 3/3 and V4 1/3. [14](14/failed.json) and [24](24/failed.json) returned HTTP 503 without games. Each approved recovery used its original request hash after the six primary attempts. Both succeeded. Excluding recoveries leaves only V4 draw 3 at 18, with a critical issue and no estimable SD. Final completion 6/6, all A–E, normal stop, no partials, empty responses or unresolved errors. Only 24 was within the 2,500–3,500 word target. The records supply no cache hit counts, seed or explicit revision. Distinct bytes do not imply independent samples.

The profile describes the parent protocol. The registered three draws override its one-draw default here. One [raw grade](23/rating.json) needed JSON escaping around the quoted players key in B2.1 only. The separate transcription preserves all wording and scores. Blind checks do not alter grades. No paired differences apply to a single arm. Results mix generation and grader variation. Keep S1 selected and use fresh concurrent controls for any future comparisons.

Run `python3 -B evaluation/runs/repeat01/verify.py` at repository root and `sha256sum -c SHA256SUMS` in this folder. These checks need no provider access.
