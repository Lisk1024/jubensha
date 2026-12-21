# Generalisation handoff for the next coordinator

**Preserve all three versions. S1 remains the selected candidate.** The next research question is whether the Skill can produce a distinct, fair and playable mystery when supported inputs change. The one-point aggregate difference on three familiar requests does not establish that S2 generalises better.

## What to keep

| Record | Role | Recovery point |
|---|---|---|
| S0 | Original single-file baseline | Git tag `baseline-v1.0` at `4c17cd9` and [R1 pins](../evaluation/freeze.sha256) |
| S1 | Selected seven-file package and comparator | [Frozen S1](../evaluation/runs/iteration-01/S1.sha256) and [selection evidence](../evaluation/runs/iteration-01/report.md) |
| S2 | Seven-file challenger | [Frozen S2](../evaluation/runs/iteration-02/S2.sha256) and [design rationale](../evaluation/runs/iteration-02/report.md) |
| Round 2 | Development evidence only | [Report](../evaluation/runs/paired-02/report.md), [ledger](../evaluation/runs/paired-02/runs.csv) and both exact labelled bundles |
| Specification | Course constraints and field semantics | [Requirements](REQUIREMENTS.md), [contract v1.1](../design/contract.md) and [R1 rubric](../evaluation/rubric.md) |

Keep original prompts, requests, outputs, failures, grades and configuration records intact. Put any revision in its own versioned directory with a new manifest, rationale and diff. Record which version it derives from. Keep the selected submission path unchanged until an approved release step. Do not copy evaluation scripts, old stories or answers into the runtime Skill.

## First decisions after approval

1. **Scope.** For the course, retain English, Theme Set 11, four to six players plus a separate DM and the five-field JSON contract. Vary player count, setting, tone, premise and omitted optional fields. A broader theme or schema change needs an explicitly scoped separate track. Model portability is also a separate question.
2. **Separate development from validation.** T1–T3, V1–V2 and any cases consulted during revision are seen. Keep them for regression checks. Select fresh validation requests independently of the proposed fixes and keep them out of authoring contexts. Preserve H1 for the [P6 procedure](../evaluation/protocol.md) after P4, P5, F1 and the independent operator check.
3. **Freeze before sampling.** Record versions, exact assembled bytes, input hashes, role separation, model, effort, transport, order, sample count, stopping rules and decision criteria. Follow the [runbook](RUNBOOK.md) and [Astra profile](../evaluation/astra.md). Compare S1 and S2 on byte-identical paired requests under the same settings. If a new variant is authorised, identify it separately. Do not pool historical campaigns or silently switch transport.
4. **Measure transfer.** Report each pair, all six subscores, completion, critical failures, length and differences in required answers. Check for substantial repetition of incidents, deduction mechanisms and player conflicts even when names change. A shorter answer key can inflate apparent fairness. Inspect the evidence available before commitment and whether each role still has a discovery to make.
5. **Decide with fresh evidence.** Apply the agreed selection rule only after complete matched records. Report regressions alongside improvements. Once results inform edits, move those cases to development and use fresh validation for any later selection. Keep S1 selected until a documented decision changes it.

## Regression checks from this round

- [p7k](../evaluation/runs/paired-02/p7k/review.md) and [c8j](../evaluation/runs/paired-02/c8j/review.md) lost B5.1. Compare each opening booklet alone with every required answer. Even a responsible character should have something consequential left to discover.
- [w2a](../evaluation/runs/paired-02/w2a/review.md) lost B3.3 and B3.4. Account for every leg between observed positions, including staff, props and short transitions. The earlier j08 office route was not directly retested.
- [c8j](../evaluation/runs/paired-02/c8j/review.md) also lost B1.2. Move the room away from the corridor end while keeping its furnishings. Identify the event or inference that would break.
- Both versions earned 15/15 on B4. Continue to test silence, remote communication, and whether observed behaviour distinguishes intent from error. No gain on this dimension was demonstrated.

This document records a possible next phase. Publication approval covers the completed evidence and handoff only.
