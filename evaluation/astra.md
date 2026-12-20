# R1-Astra · Shared experiment settings

Effective 2026-12-20 for new project experiments. This amendment replaces the inherited model, default effort and inline delivery in [R1](protocol.md) for new runs. Keep the contract, scoring, user approval scope, ordering, trial count, failure handling and blind rules. The [profile](astra.json) and [preparation helper](dispatch.py) are coordinator resources. The submitted Skill remains independent of Codex and this repository.

## Before dispatch

1. From the repository root run `sha256sum -c evaluation/astra.sha256` and `python3 -B evaluation/dispatch.py`. With no arguments the helper checks pins and prints the profile offline. Verify the R1 resources and the selected Skill against their own frozen revisions as described in the [runbook](../docs/RUNBOOK.md).
2. Check the available Cloud agent models for the exact ID `gpt-6.3-astra` and effort `low`. Always send both fields and `fork_turns="none"`. Use the default tier by omitting the service tier override. The coordinator's model is irrelevant to dispatch. No inheriting, alias substitution, automatic backend changes or silent retries.
3. For a new environment, a minimal connectivity check may send only “A connectivity check only. Use no tools, files, other agents or external context. Reply with only ASTRA_READY.” to a fresh child with the profile's spawn fields. Log the receipt separately. It checks that the platform accepts the request. It cannot attest the provider's backend revision, parameter count or portability. Never count this probe as a trial.
4. Before an approved run, record the revision, Git SHA, digest of `evaluation/astra.sha256`, profile, available client version, treatment digests, model availability and user scope at F0. Repeat the settings check at F1 and on resumption. Pause on drift or unavailability. Preserve any failed attempt. A deliberate model, effort, tier, transport or backend change requires a separate configuration and campaign before sampling.

## One fresh Cloud child per response

Use this procedure for all arms and all roles, including the generator, graders, solver, comparison, designer, operator and originality reviewer. Each child receives only its allowed text. Use the same profile for P4 generation when authorised. Do not include the CLI, relay or profile inside the Skill or in its runtime instructions.

1. Assemble the [common instruction and one role](roles.md), then its authorised attachments in [runbook order](../docs/RUNBOOK.md). Separate parts with two LF bytes. Keep the complete UTF-8 message outside the checkout. Exclude labels, coordinator notes and other trials. Check blind eligibility manually. Do not pass the whole role file.
2. For an approved role, replace the example token and packet path below. The helper creates a private temporary directory and emits the exact JSON arguments for `collaboration.spawn_agent` on stdout. It prints the packet hash on stderr. Supply the JSON unchanged to the tool once. The helper itself cannot launch a child.

```sh
python3 -B evaluation/dispatch.py ab12 < /path/to/approved-packet.txt
```

3. Use the [R1-T exception](runs/iteration-01/campaign.md) solely for transport. One read and one exclusive write are allowed. Keep the original packet and raw answer byte-for-byte. The shared filesystem provides no role-specific access control. Report suspected contamination or truncation, retain the evidence and exclude compromised blind claims.
4. Save dispatch JSON, actual child ID, UTC time, packet and answer hashes, status, any observed settings, exposure and usage with the [trial records](records.md). Use `gpt-6.3-astra` and `low` in the requested model and effort columns of runs.csv, with `R1-Astra` in notes. Distinguish reported values from requested values. Mark unavailable backend IDs and counters unknown. If a reported setting conflicts, preserve the response and stop the comparison. Verify all dispatch records against the same profile before aggregating.

## Comparison boundary

Only compare matched trials from one pinned setup. Keep [Iteration 01](runs/iteration-01/report.md) under its inherited Cloud settings. The exact backend and effort are unknown. [dev01](runs/dev01/campaign.md) had no generated responses. [dev02](runs/dev02/report.md) requested Astra via CLI with default low effort. Keep it separate even when the requested model string matches. For a controlled comparison, run every intended arm on the same inputs under the new profile after approval. Historical scores and the S1 selection stand. No previous game is relabelled.
