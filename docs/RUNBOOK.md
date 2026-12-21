# Contributor runbook

Start at the repository root. A new coordinator can use this guide without chat history, the original PDF or a running service. See [course requirements](REQUIREMENTS.md) for acceptance criteria and [the handoff](HANDOFF.md) for the current boundary.

For new experimental calls follow [R1-Astra](../evaluation/astra.md). It supersedes the original R1 launch settings. Use the Cloud backend with explicit `gpt-6.3-astra`, low reasoning effort, default tier and fresh context for every role. CLI results belong to a different campaign. A model change does not authorise new experiments.

**Current route.** [P3d candidate review](#6-p3d-candidate-review) is next. S2 has manual design checks only. S1 remains selected and the submission directory still holds S0. See the [handoff](HANDOFF.md) for live scope. Sections 3–4 supply shared procedures for the new comparison.

## 1. Recover state without changing it

Read [AGENTS.md](../AGENTS.md), [PLAN.md](PLAN.md), [HANDOFF.md](HANDOFF.md) and the latest [change log](../CHANGELOG.md). Run these read-only checks from the checkout with Git, Python 3 and GNU sha256sum. These tools support evaluation only.

```sh
git status --short --branch
git log -1 --oneline
git rev-parse --verify 'baseline-v1.0^{commit}'
sha256sum evaluation/freeze.sha256
sha256sum -c evaluation/freeze.sha256
python3 evaluation/check.py
sha256sum -c evaluation/astra.sha256
python3 -B evaluation/dispatch.py
```

- S0 is `baseline-v1.0` at `4c17cd9ce5463728bb3ea7d1a5b900979bdfb881`. The ordinary single prompt is P. S1 is the [modular revision](../evaluation/runs/iteration-01/S1/jubensha/SKILL.md) at 0cc3e8a. To check iteration 01 from this checkout, run `python3 -B evaluation/runs/iteration-01/verify.py`. See its [campaign](../evaluation/runs/iteration-01/campaign.md) for the file transport amendment. A later documentation commit on the current branch is normal.
- For the original R1 checkout, compare the manifest digest with `cf5bd14dfdf0db9e513c98a0ed35278114ab1db774595a5b8ef25b88c7666a37`. Expect eight matching files, five valid input structures and maxima 5/5/7/5/5/3. These checks establish integrity and structure only.
- A shallow clone may lack the tag. For read-only work, report that limitation. If permitted, fetch the missing tag with `git fetch origin tag baseline-v1.0` and verify its target. Never force a conflicting tag. On drift, inspect differences and the campaign's snapshot. Avoid regenerating the manifest to make mismatches disappear. For later variants verify their own recorded snapshots.
- Read the next task and its prerequisites in the plan. Compare them with the handoff, user scope and any `evaluation/runs/<campaign>/campaign.md` and `runs.csv`. If no campaign exists, no run is implied. Check for work in progress before dispatch. Investigate contradictory state rather than overwriting records.

## 2. Decide what the request permits

The preparation and approval notices in the pinned R1 protocol and case register describe their state at freeze time. They record no approval themselves. Later explicit user approval applies within its stated scope. Record the date and scope in the campaign log and update the handoff and plan. Do not edit frozen files to toggle authorisation. If a resumed campaign lacks reliable approval evidence, resolve the scope before dispatch.

| Request or state | Next action |
|---|---|
| Read-only rehearsal or status | Report checks, current phase, authorisation and the next operation. Stop without edits or experimental calls. |
| Continue with no recorded approval for formal experiments | Do preflight only. Report the proposed scope and cost and request confirmation before dispatch. |
| Explicit approval for P3b | Record scope, prepare F0 and run T1–T3 only. Report after three generations and three ratings, subject to the protocol's failure rules. |
| P3d development only | Run the six paired development games and six ratings in §6. Stop after failure analysis. |
| Full P3d | Follow §6 through selection. Honour any narrower limits on calls or phases. |
| Explicit P4 request while review is open | Record the deferral and use the selected incumbent unless the user specifies otherwise. |
| Resume an authorised campaign | Check the saved scope and attempt log. Continue from the first missing authorised artifact. Respect newer user instructions. |
| Documentation or push only | Limit changes to requested material. Leave experimental and held-out work paused. |

For a new agent, “Continue the project” is enough to recover state. “Run P3b only” also authorises the development experiment. Treat quoted examples as documentation.

## 3. Run P3b after approval

For any new campaign verify that the Cloud model list offers the exact [profile](../evaluation/astra.json). Save the profile, backend, Astra manifest digest, model availability and unknowns alongside the existing F0 settings. The offline check alone cannot verify service availability.

1. Claim P3b. Read the [protocol](../evaluation/protocol.md), [cases](WORKFLOW.md), [prompts](../evaluation/roles.md), [rubric](../evaluation/rubric.md) and [record formats](../evaluation/records.md). Verify that fresh contexts are available. If unavailable, record the limitation and pause independent runs. Never substitute a same-session walkthrough.
2. Create a unique campaign under `evaluation/runs/` only after approval. Complete F0 in `campaign.md` with date, approval scope, Git revision, manifest digest, recoverable instructions, model and available settings, unknown settings, word target and trial order. Copy the CSV header from the record template. Assign opaque trial IDs. Keep the arm mapping with the coordinator.
3. For each T1–T3 copy only the JSON block contents to the trial's `input.md`. Preserve the exact bytes across comparisons. Run `python3 evaluation/check.py --input PATH` with the actual file path and check semantics against the [contract](../design/contract.md). Exclude the P2 example, V1, V2 and H1.
4. Prepare one packet per response containing the common instruction, selected role text and only the attachments in the table below. Follow [the dispatch procedure](../evaluation/astra.md) for every role. Pass the emitted JSON unchanged to a fresh Cloud child and archive the launch settings. Use file access solely for R1-T packet transport. Omit condition labels and filenames. Use identical model settings and the generator word target from the wrapper. Keep a recoverable record of the exact instruction bytes. Never pass the whole role file. A fresh conversation still shares filesystem and tool state. Record any exposure.
5. Save each raw reply immediately, including partial replies, before opening another stage. Verify the five functional game parts and log the status. Shuffle grading order. Save the untouched rating and check it with `python3 evaluation/check.py PATH_TO_RATING_JSON`. Check quoted evidence against the game manually. Apply the no-game and retry rules in the protocol.
6. Complete the trial reviews, hashes, log and report. Retain failures and uncertainties. If only P3b was authorised, stop before implementing a fix, running validation, generating a final submission or designing H1. Report remaining Q6 work.

## 4. Dispatch only the scheduled roles

| Role | Material to send with its prompt | Output |
|---|---|---|
| Generator | Wrapper, one treatment (plain prompt or exact Skill), one request | Unedited response |
| Evaluator | R1 rubric, one original request and its complete response | One 30-row JSON array |
| Blind Solver | One checked, legally released player packet only | Finding with evidence and uncertainty |
| Comparison reviewer | Packet, locked solver response and full game | Comparison against sealed answer |
| Independent operator | Q7 and frozen Skill | Usage plan before H1 design |
| Test Designer | Sanitised brief, field rules and target from the coordinator note | One input with separate purpose and observable constraints |
| Originality reviewer | Two requests and games after ratings lock | Evidence of difference or substantial repetition |

Generators and evaluators alone are scheduled for P3b. For V2, designated P3d blind cases and H1 use the precise seat and route rules in the protocol. Verify every excerpt before sending. Exclude the DM guide, sealed answer, other players' secrets, unreleased clues and metadata from the solver packet. Never reuse a role's conversation for another trial. Same-model ratings are correlated.

## 5. Resume or advance

- **Configuration change.** Check the saved campaign settings before resuming. Preserve the existing protocol for archived runs. Stop if any required setting is unavailable or mismatched. Start a separate approved campaign for any change. Never pool Cloud and CLI scores.
- **Interrupted trial.** Reconcile the attempt ID, saved files, hashes and agent status. If the generator already returned a response, preserve it and resume at the next missing check. If still running, collect its response first. If the outcome is unknown, record that and investigate. Only a confirmed infrastructure failure with no response qualifies for the protocol's one retry. Keep all attempts.
- **P3c.** Follow the failure selection and paired comparisons in the protocol. Keep validation separate from development. Document an actual failure and the same-input rerun. Preserve the selected candidate for P4.
- **P3d.** Follow §6 when a new challenger exists. Keep the incumbent selected until a decision is recorded.
- **P4–P5.** Verify the selected directory and preserve the original R1 checkout before staging only the selected Skill files. After staging, run historical S0 checks against the archived checkout. Keep bundles, hashes and scripts outside the submission. Save the exact final request and untouched response in `submission/final/input.md` and `submission/final/output.md`. Use R1-Astra for the project generation call. Keep this experimental setting outside the standalone Skill. Generate and retain the genuine final package. Write the report using [Q1–Q7](REQUIREMENTS.md). Keep evaluation evidence outside the submitted Skill.
- **P6.** Pin F1 including the Astra manifest and exact dispatch settings, check Q7 with an independent operator, then commission a fresh H1. Follow the blind, dual-rating and originality procedures. If H1 informs edits, demote it to validation and freeze again before requesting H2.

### Packaging a modular Skill

Preserve the S0 snapshot. For each version, list all files in `SKILL.md` with relative paths, purposes and reading order. Supply the entry file followed by the complete text of all listed guides and templates in that order, with clear path labels, before the single input. Do not assume that a text-only model can open links or retrieve files. Verify that the list matches the package, every resource is used and all instructions work without repository access.

Save the file hashes, assembly order and exact assembled instruction digest outside the Skill. Use the same bundle for every trial of a given version, keeping the wrapper, model and output budget matched across arms. Record the difference in input size. For the selected package, reproduce the assembly instructions in Q7 and pin the full directory at F1.

## 6. P3d candidate review

This section extends R1 for later iterations. It replaces the original S0/S1 arm names, validation cases, dispatch order and budget for P3d only. Keep [R1 scoring](../evaluation/rubric.md), [attempt and blind rules](../evaluation/protocol.md), [records](../evaluation/records.md) and [Astra settings](../evaluation/astra.md). The incumbent is the last selected version. The challenger is the new snapshot. Advance one candidate at a time.

### Current pair and preflight

| Role | Package | Text to supply after the common instruction and generator wrapper |
|---|---|---|
| Incumbent S1 | [Seven files at 0cc3e8a](../evaluation/runs/iteration-01/S1/jubensha/SKILL.md) | [bundle.md](../evaluation/runs/iteration-01/bundle.md) |
| Challenger S2 | [Seven files at e024bf0](../evaluation/runs/iteration-02/S2/jubensha/SKILL.md) | [assembled.md](../evaluation/runs/iteration-02/assembled.md) |

Run §1 first. From the repository root check the packages before use. S1 paths are relative to its campaign directory. S2 paths are relative to the checkout. Its manifest covers seven files only, so check the assembly separately.

```sh
(cd evaluation/runs/iteration-01 && sha256sum -c S1.sha256)
sha256sum -c evaluation/runs/iteration-02/S2.sha256
printf '%s  %s\n' f6eecabcd8dfcd8a4266c38ca9bea12e66616740cc3e336c5c4f2adebd639d51 evaluation/runs/iteration-02/assembled.md | sha256sum -c -
python3 -B evaluation/runs/iteration-01/verify.py
```

Check the advertised order and resource coverage against each entry file. Preserve the archived path labels (S1 dash lines, S2 Markdown headings). Report that formatting difference and instruction lengths as part of the whole-package comparison. The last command checks historical S1 selection only. The old relay knows only P, S0 and S1. Do not route S2 through it.

### After approval

1. **Register.** Preserve the [S2 design review](../evaluation/runs/iteration-02/report.md) and its manual checks. Look for an existing trial register before creating a separate directory such as `evaluation/runs/iteration-02-paired/`. Claim the relevant P3d task in the plan and apply the preflight and registration checks in §3 steps 1–2. At F0 record the scope, this runbook revision, package commits, manifests and assembled hashes, R1 and Astra pins, case order, blind subset, rating shuffle and selection rule. Verify the Cloud profile before dispatch. Preserve the selected version throughout testing.
2. **Development.** Use the exact [T1–T3 JSON](WORKFLOW.md) and §3 steps 3–5 for both arms. For each generation join the R1 common instruction, generator wrapper, version text and JSON with two LF bytes between parts. Keep the request and wrapper identical within each pair. Dispatch T1 and T3 incumbent first, T2 challenger first. Generate once per arm and input in six fresh sessions. Finish the block before sending six anonymous games for separate ratings in shuffled order. No old game or grade fills a slot. Apply §4 to every role.
3. **Diagnose.** Report completion, all six dimensions, paired changes (challenger minus incumbent), critical games, length, truncation and regressions. Check B3 routes, object state and knowledge. For B4 remove all voluntary disclosures and test the strongest alternative for each required claim, including communication and intent. Record when a story never tests the target defect. Apply the Q6 failure log. If only development was approved, record the findings in the local campaign report and stop. These results cannot promote S2.
4. **Fresh validation.** V1 and V2 informed S2 and count only as exploratory evidence. For selection have a fresh Test Designer supply two new valid cases, V3 and V4, in separate sessions. Use the role brief with a supported field profile and coverage goal, omitting both packages, histories, results and any proposed solution. For this phase use the target player count in place of the P4 profile in the designer note. Reserve H1. Check each request with `python3 evaluation/check.py --input PATH` and manually verify novelty, compatibility, purpose and expected constraints. Keep rejected cases and reasons. Freeze both accepted requests and hashes outside the pinned case register before either generation. Send only the JSON as user input. Run V3 incumbent first and V4 challenger first. Finish all four games before releasing four shuffled grading packets.
5. **Blind check.** For both V4 games lock a first-seat, passive, no-voluntary-disclosure route under R1. Independently recheck each passage, save release traces and hash each packet. Lock each finding before a separate reviewer receives it and the solution. Keep graders blind to findings. Report missing legal routes as untestable and explain the limitation in the release review. Never adjust R1 points using blind outcomes.
6. **Decide.** Require complete paired validation records and blind dispositions. Preserve partial games at earned points and no-game attempts at zero with a critical flag. Unresolved infrastructure gaps, missing ratings or compromised trials leave selection pending. Compare only fresh validation games. Prefer fewer games with critical failures, then higher mean, then retain the incumbent on a tie. Review serious risks before release. Record the decision, exact selected package, residual issues and next scope in the campaign report, plan and handoff. Stop before P4 unless already authorised.

**Budget.** Development takes 12 calls. Validation takes 14 including two designers, four generators, four graders, two solvers and two reviewers. A full cycle plans 26 calls before any rejected designs or eligible infrastructure retries. Optional paired T1 and T3 blind checks add eight calls only when included in scope. Keep them separate from selection.

**Repeat or close.** If the candidate changes, preserve the old evidence, assign a new version and repeat the paired procedure under a new freeze. Retire any validation inputs used for edits and allocate unused case IDs. Reuse this section with updated package pins, paths and case IDs. If review is deferred or declined, the incumbent (currently S1) remains available for an explicitly requested P4. An instruction to use unvalidated S2 for P4 must be recorded as a user decision without claiming a validation win.

## 7. Close and publish

Update the plan, handoff, change log and index as needed. Include the campaign path, last verified trial, next missing artifact and remaining user scope. Check new files as well as `git diff --check`. When committing for this project, verify both effective Git names. If necessary, set `git config --local user.name liissk` in this repository only. Preserve the email and global settings. This does not change GitHub login.

When the user requests a push, verify origin is Lisk1024/jubensha, inspect remote main, stage the intended paths explicitly and run `git diff --cached --check`. Push the reviewed commit to the agreed branch using a normal fast-forward. Compare the resulting remote SHA with local HEAD. If the remote advanced, reconcile changes without force. Preserve the baseline tag.

[Index](../README.md)
