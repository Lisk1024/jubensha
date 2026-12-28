# S7 design review · 2026-12-28

**S1 remains selected.** S7 is an untested candidate from [S1](../iteration-01/S1.sha256) at 0cc3e8a. Repository starting point f3013a4. The [four manual controls](worksheet.md) preceded drafting. No new samples, blind scores, submission or selection.

[Entry](S7/jubensha/SKILL.md) · [Bundle](bundle.md) · [Changes from S1](changes.diff) · [Manifest](S7.sha256) · [Evaluation plan](../../../docs/S7_PLAN.md)

## What changed

One record feeds the five sections. Test whether the actor could perform each event, whether the public observations distinguish the action and whether the private account reflects what the actor knows. The seven-file English package preserves the input rules, output contract and narrative guide. The labelled bundle shrank from 13,423 to 12,407 UTF-8 bytes and from 2,068 to 1,915 whitespace-delimited words. The total length of a generated game remains unknown.

| Factor | Replaced files and numbered clauses | Expected signal and risk |
|---|---|---|
| E · Event continuity | Timeline template, build 2, audit 2 | Four to six events, reachable locations and custody. Overcompression could hide necessary transfers. Watch B3.3 and B3.4. |
| D · Deduction and decision | Clue guide, evidence matrix, build 4–5, audit 5–6 | Guaranteed cards, counterexample removal and restoration, separate ballots. Watch B4.1–4, B3.7 and loss of agency. Changes to voting travel with this factor. |
| M · Character memory | Character template, build 3, audit 3 | Own acts, sources and permitted cover stories stay distinct. Check B3.6 and B5.1 for unsupported knowledge and opening leaks. |

The event limit governs the central incident. Keep earlier knowledge sources and travel in the relevant rows. If a necessary leg will not fit, simplify the incident rather than dropping the leg. The two-step vote must leave meaningful consequences even when the group identifies the truth.

## Offline reproduction

Run from this directory using Python 3.10+ with LF files and assertions enabled.

```sh
sha256sum -c S7.sha256
python3 -B verify.py
python3 -B variants.py S7 | cmp - bundle.md
```

[variants.py](variants.py) assembles one named arm to stdout using S1 clauses wherever a change is disabled. No tools belong inside the Skill. The verifier checks both manifests, the unchanged contract, exact bundle reconstruction, distinct variants and the V3/V4 wrappers. It also checks literal source passages and limited synthetic alternatives. These checks cannot measure model compliance. The E-only diagnostic exceeds S1 by 210 bytes. The length target applies to full S7. Record all arm lengths to avoid attributing differences to brevity alone.
