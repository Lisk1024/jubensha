# Experiment records

Create records only after approval. Use English throughout. These are storage templates, not results. Keep all runs under `evaluation/runs/<campaign>/` and use unique opaque trial IDs. Never overwrite a record. All hashes are SHA-256 of saved bytes. Keep immutable copies of instructions or use a recoverable Git revision. A digest alone cannot recover a changed prompt.

## Coordinator files

- `campaign.md` — approval date and scope, F0 manifest digest, model selection, actual available settings and unknowns, dispatch order, F1 snapshots and digests when selected. Record the version of each control or candidate, deviations and dates. Verify actual settings at each dispatch.
- `runs.csv` — one row per generation attempt, including failures. The trial ID maps to its directory. Do not pass this file to agents.

```csv
trial,case,split,condition,revision,instructions_sha256,input_sha256,output_sha256,model,effort,budget,utc,status,retry_of,notes
```

- `report.md` — question, frozen versions and methods, all cases and attempt statuses, six subscores and totals, paired differences, completion, blind findings and novelty checks. Include resource use, uncertainty, risks and links to every failure. Use the Q6 table below. Keep P4 submission files separate.

## Each trial

- `input.md` contains only the exact JSON, without code fences. Store purpose and expected constraints in the case register or a separate H1 design record. Hash the exact generation instructions, including the common instruction, wrapper and condition text. Record any budget override. Archive the raw response verbatim in `output.md`. Preserve partial text and provider errors. Label complete, partial, no-game or infrastructure-error. Check all five functional components before declaring complete.
- `rating-01.json` and, when scheduled, `rating-02.json` contain the evaluators' raw arrays per [R1](rubric.md). Preserve malformed replies unchanged. If needed, save a separately identified format-only transcription and document the difference. Missing substantive rows require a recorded replacement review without sharing the previous rating. Never pick a preferred score.
- `review.md` records each role's opaque ID, model, time, settings, raw artifact paths and hashes, exposure or failures, packet eligibility, verification of cited text, summary output and follow-up. Flag mismatched quotations. A structural check cannot validate the evidence. Keep the release trace and any redaction decisions here, away from the solver.
- For a blind trial save `packet.md`, `solver.md` and `comparison.md` separately. Sign off the packet against the actual recipient and round. Record the packet and finding hashes before disclosing the solution to the comparison reviewer. Store originality review separately for H1.

### Q6 failure log in the report

| Trial and input | Failed IDs and quoted evidence | Severity and effect | Cause hypothesis | Revision and specific change | Matched rerun and score change | Remaining issues |
|---|---|---|---|---|---|---|

Include every material failure, even if unrepaired. Keep alternative explanations such as sampling variation. Link old and new outputs and address criteria beyond the targeted fix.

## Summaries

From the repository root run `python3 evaluation/check.py` for preparation checks, or append rating file paths **for one game only**. Save its JSON summary in that trial's review. Use `python3 evaluation/check.py --input FILE` to check one new JSON object for structure, followed by a manual check for conflicts. The helper uses the Python standard library and never runs inside the Skill. It sums individual binary items and reports mean, sample SD when there are at least two ratings, and disputed IDs. Review all disputed rows against the raw quotes. Preserve original ratings and report the arithmetic mean even if a later note resolves the dispute.

| Trial | Case | Arm | Status | B1 /5 | B2 /5 | B3 /7 | B4 /5 | B5 /5 | B6 /3 | Total /30 | n raters | SD | Critical failures | Blind result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

- Aggregate raters within a game first. Record both raw ratings, absolute differences, disputed IDs and SD across same-model sessions. SD at n=1 is undefined. Count a game with any critical finding once for the selection rule, including no-game responses.
- Show planned attempts, completed games, partial responses, no-game returns and unresolved errors separately. Count partial games at their earned points. Report completion over scheduled trials. Show the mean including zeros for no-game returns and the completed-only mean. Label missing infrastructure data and missing ratings explicitly. Do not select a winner from unmatched results.
- Report validation deltas per case (S0 minus P, S1 minus S0 when available) and their simple paired mean. Keep development, validation and H1 separate. Never combine the author walkthrough with formal games. Describe case-level variation without significance claims.
