# Contributor runbook

Start at the repository root. A new coordinator can use this guide without chat history, the original PDF or a running service. See [course requirements](REQUIREMENTS.md) for acceptance criteria and [the handoff](HANDOFF.md) for the current boundary.

For new experimental calls follow [R1-Astra](../evaluation/astra.md). It supersedes the original R1 launch settings. Use the Cloud backend with explicit `gpt-6.3-astra`, low reasoning effort, default tier and fresh context for every role. CLI results belong to a different campaign. A model change does not authorise new experiments.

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

Generators and evaluators alone are scheduled for P3b. For V2 and H1 use the precise seat and route rules in the protocol. Verify every excerpt before sending. Exclude the DM guide, sealed answer, other players' secrets, unreleased clues and metadata from the solver packet. Never reuse a role's conversation for another trial. Same-model ratings are correlated.

## 5. Resume or advance

- **Configuration change.** Check the saved campaign settings before resuming. Preserve the existing protocol for archived runs. Stop if any required setting is unavailable or mismatched. Start a separate approved campaign for any change. Never pool Cloud and CLI scores.
- **Interrupted trial.** Reconcile the attempt ID, saved files, hashes and agent status. If the generator already returned a response, preserve it and resume at the next missing check. If still running, collect its response first. If the outcome is unknown, record that and investigate. Only a confirmed infrastructure failure with no response qualifies for the protocol's one retry. Keep all attempts.
- **P3c.** Follow the failure selection and paired comparisons in the protocol. Keep validation separate from development. Document an actual failure and the same-input rerun. Preserve the selected candidate for P4.
- **P4–P5.** Use R1-Astra for the project generation call. Keep this experimental setting outside the standalone Skill. Generate and retain the genuine final package. Write the report using [Q1–Q7](REQUIREMENTS.md). Keep evaluation evidence outside the submitted Skill.
- **P6.** Pin F1 including the Astra manifest and exact dispatch settings, check Q7 with an independent operator, then commission a fresh H1. Follow the blind, dual-rating and originality procedures. If H1 informs edits, demote it to validation and freeze again before requesting H2.

### Packaging S1 for P3c

Preserve the S0 snapshot. For S1, list all files in `SKILL.md` with relative paths, purposes and reading order. Supply the entry file followed by the complete text of all listed guides and templates in that order, with clear path labels, before the single input. Do not assume that a text-only model can open links or retrieve files. Verify that the list matches the package, every resource is used and all instructions work without repository access.

Save the file hashes, assembly order and exact assembled instruction digest outside the Skill. Use the same bundle for each S1 trial, keeping the wrapper, model and output budget matched across arms. Record the difference in input size. If S1 is selected, reproduce the assembly instructions in Q7 and pin the full directory at F1.

## 6. Close and publish

Update the plan, handoff, change log and index as needed. Include the campaign path, last verified trial, next missing artifact and remaining user scope. Check new files as well as `git diff --check`. When committing for this project, verify both effective Git names. If necessary, set `git config --local user.name liissk` in this repository only. Preserve the email and global settings. This does not change GitHub login.

When the user requests a push, verify origin is Lisk1024/jubensha, inspect remote main, stage the intended paths explicitly and run `git diff --cached --check`. Push the reviewed commit to the agreed branch using a normal fast-forward. Compare the resulting remote SHA with local HEAD. If the remote advanced, reconcile changes without force. Preserve the baseline tag.

[Index](../README.md)
