# Evaluation protocol R1

**Preparation only.** No formal run has been authorised. The coordinator must obtain user confirmation before dispatching any generator, grader or solver. The [existing walkthrough](p2/review.md) is excluded. The [case register](../docs/WORKFLOW.md), [rubric](rubric.md) and [role prompts](roles.md) contain all test inputs, scoring rules and task text. Development resources stay outside the Skill directory.

## Readiness and scope

The original single-file Skill and [contract v1.1](../design/contract.md) agree on five fields, defaults, validation, English output and Set 11. The author checked one missing field and one four-player walkthrough. The instructions cover generation, private information, consequences and a final audit. They are ready for development runs once approved. No independent evidence yet establishes robustness, solvability, portability or generalisation. The old workflow lacked a plain control, validation cases, item scores, isolation rules, a run manifest and a frozen unseen-test procedure.

### Conditions

| ID | Instructions after the common generator wrapper |
|---|---|
| P | Only the plain prompt in roles.md. This is the experimental baseline. |
| S0 | Exact standalone Skill from Git tag `baseline-v1.0`, commit `4c17cd9ce5463728bb3ea7d1a5b900979bdfb881`. This is the current proposed method. |
| S1 | A documented revision based only on development findings, if justified. Preserve S0. |

### Run configuration

- Use fresh Codex child sessions with `fork_turns="none"`, the same available model, default effort and service tier, one request and one answer per generation. No tools during generation, no continuation, manual patching or best-of selection. Both arms receive the same word target, instructions wrapper and byte-identical JSON for each pair. Instruction lengths inherently differ. Record model ID as exposed, or unknown. Do not claim known parameter count, seed, sampling temperature, exact token limit or determinism if unavailable.
- Choose one model for the campaign before starting and record the actual session configuration. Use the same grader configuration across arms. Do not pool across a model change without flagging it. A shared model family can introduce common biases. Multiple sessions are correlated LLM judgements. The brief's approximate 70B portability target remains unverified without an identified suitable model.
- At most one sample per condition and case, except the declared paired repair rerun. Preserve incomplete and refused attempts. An infrastructure outage with no model response may be retried once under the same settings, linked to the failed attempt. Unresolved outages are missing data. Never replace poor outputs with retries.

## Order and freeze points

1. **F0 before the first generation.** R1 is pinned in [freeze.sha256](freeze.sha256). Verify it from the repo root with `sha256sum -c evaluation/freeze.sha256` and run `python3 evaluation/check.py`. Record approval scope, actual model/configuration and freeze digest in the campaign log. Resolve changes before the first response by naming a new protocol revision. Keep R1 fixed for all compared arms.
2. **Development.** Generate S0 on T1, T2 and T3, each in a fresh context. Score all. Review input fidelity, score profile and severe failures across 4/5/6 players. This is variation across cases, not a repeatability estimate at a fixed input. Negative-input diagnostics are optional and excluded from game totals.
3. **Q6 repair.** Preserve all failures. Prioritise the highest-severity material issue, breaking ties by case order then rubric ID. Document input, exact symptom, suspected cause, change and same-input result. If needed, freeze S1 and run it once on the selected failing case. Report persistence and new regressions as well as improvement. If no noticeable problem appears, leave Q6 open and propose an additional valid stress case before spending more. Never manufacture a failure.
4. **Validation.** Pin all variants before reading validation outcomes. V1 order P, S0, S1. V2 order S1, S0, P. Omit S1 if absent. Run all scheduled arms before opening ratings. Compare P vs S0 and, where available, S1 vs S0 on identical inputs. For V2 perform the blind procedure on every arm. Only S0 and S1 can be selected. P is a comparator. Require complete matched records, including documented no-game attempts, before selection. If S0 is the only Skill, review its readiness directly. Otherwise prefer fewer validation games with critical failures, then higher mean total, then S0 on a tie. Review severe risks before release. If results drive further edits, label these cases exploratory and prepare fresh validation inputs for a new comparison.
5. **F1 before held-out design.** Record the selected Skill's complete file list with SHA-256 and commit or preserved snapshot, unchanged contract, rubric, prompts, protocol, actual model and settings. After P4 and P5, add the exact P4 request, raw game and Q7 hashes for the originality comparison and P6 handoff. Verify against F1 before and after the test. If S1 exists, keep it separately identifiable. Never overwrite S0 or its tag. Run P4 separately for submission.
6. **Held-out H1 (formerly T4).** After F1 and any planned operator check, a fresh Test Designer supplies one valid unseen request. Check the exact JSON against the field types, Set 11, defaults, non-conflicting premise, purpose, constraints and difference from P4 and earlier cases before generation. Use the helper for syntax and field types and a manual review for meaning. Archive rejected inputs with reasons. Run only the frozen Skill once, blind solve, obtain two separate ratings and compare originality against P4 after scores are locked. For P6 reuse, first give the independent operator only Q7 and the frozen Skill, using the operator template. Save its usage plan and check that it can reproduce the fixed generation instructions and defaults before any H1 design. Record unresolved discrepancies and stop for correction and a new F1 if necessary. The coordinator then dispatches the approved procedure to the fresh generator, keeping Q7 examples out of its context. This is an internal rehearsal of §11 C. A single item cannot estimate population performance. No changes to a frozen Skill during the test. If H1 informs edits, reclassify it as validation, retain its results, refreeze and commission a fresh H2.

## Information boundaries

The coordinator alone holds the condition map and dispatches role-specific packets using [roles.md](roles.md). In a preparation check, fresh children reported no substantive parent conversation. A child confirmed both the Skill and prior game paths existed with a file existence check. Codex agents share workspace and tool state. The available child interface provides fresh conversation context but no per-role file ACL or tool allowlist. Inline packets and no-tool instructions reduce exposure without enforcing confidentiality. Avoid filenames, run histories, scores and shared scratch state. Log observed tool calls or leaks. Preserve a contaminated run as compromised and exclude it from blind claims. Report any repeat separately.

- Give each generator one instruction treatment and one input. Save its complete response verbatim. Assign opaque IDs unrelated to case, order or condition. Shuffle evaluation dispatch and record the mapping separately. Give graders R1, the original request and the full game only. Do not rewrite distinctive formatting to manufacture blindness. The writing may suggest the arm.
- For each blind trial the coordinator locks one route **before solving**. Use the first listed player, passive legal actions and no voluntary disclosures. Where a choice is mandatory, take the first listed legal option. Stop immediately before the first final finding. Record route, actual release conditions, audience and source locations separately. Use public opening, that player's own booklet and only public or that player's released handout text, in order. Include the public question. Preserve actual in-world evidence with neutral packet IDs. Never send the full input, another booklet, DM prose, evidence key, unreleased or mutually exclusive cards, internal records, solution, hidden labels or metadata. If provenance or a delivery is unclear, withhold it and record the limitation. If no clean packet can be built, mark untestable.
- Independently recheck each passage against release rules before dispatch. The solver receives only the solver prompt and player packet in a fresh session. Hash the response before a different fresh comparison reviewer sees the answer. Keep the game evaluator blind to both. A one-seat silent path is a stress test. A miss may reflect absent social exchange. Report comparison verdicts separately, never as a bonus or automatic B4 deduction. Independently audit the full group's legal access and withholding alternatives under R1.

## Reporting and budget

Use [records.md](records.md). Give case-level results first. Do not describe scores as teacher marks, causal estimates or human ratings. The technical and provenance rules are separate from the 30 items. Compare each unseen game with P4. Under §§9–11 missing final input or prohibited manual content changes risk zero for B. Substantial reproduction risks zero for C. Report these flags and any rule-adjusted result alongside the unchanged item totals.

| Stage | Game generations | Ratings | Blind solves + comparisons |
|---|---:|---:|---:|
| Development | 3 | 3 | 0 |
| Repair if S1 | 1 | 1 | 0 |
| Validation | 4 or 6 | 4 or 6 | 2+2 or 3+3 |
| H1 | 1 | 2 | 1+1 |
| Total without / with S1 | 8 / 11 | 9 / 12 | 3+3 / 4+4 |

Allow three more calls for the P6 operator check, H1 design and originality review. Thus 26 or 34 role calls across these stages, excluding P4 submission, optional diagnostics, extra stress tests and operational retries. Start with six calls for development only.

For planning, the P2 example is about 2,450 words. Allow roughly 3,300–6,000 visible output tokens per new game, 2,000–4,000 per 30-row rating and 500–1,200 per other call. That is roughly 16k–30k for development and 49k–128k across the two total-budget scenarios. These are estimates, excluding inputs, hidden reasoning and system overhead. Record actual usage if exposed. No reliable price, elapsed time or quota is assumed. Defer ablations, additional models and a simulated table until justified.
