# Iteration 01 · F0

User approval on 2026-12-20 UTC covers P3b and P3c through candidate selection. Local commits by liissk only. No publication, P4–P6 or H1. Base 71bd27d49640d92976282b7e49f1784fc8572e97. S0 is baseline-v1.0 at 4c17cd9ce5463728bb3ea7d1a5b900979bdfb881. R1 manifest SHA-256 cf5bd14dfdf0db9e513c98a0ed35278114ab1db774595a5b8ef25b88c7666a37. All eight files and five request structures checked before dispatch. Contract v1.1 and rubric R1 are unchanged.

## Settings and protocol revision R1-T

Use a new Codex child with no forked history for every response. Inherited model (Codex, GPT-6 per coordinator environment, no independent backend ID), default effort and tier for every role. Parameter count, decoding, seed, exact token cap, billing and underlying model portability unknown. One substantive answer per role. Generator target 2,500–3,500 English words. Never select among multiple attempts. Same-model judgements can share bias.

Transport amendment before any generation. The native child interface has no automatic export of long messages to raw files. To avoid coordinator retyping, use one opaque message file and one exclusive response file per child outside the repository. Replace inline delivery with one read of the entire assigned message and one literal answer write. This is the sole exception to the common no-tools instruction. No tool-assisted problem solving, repository browsing, other packets, extra inference calls or feedback. Return only a receipt to the coordinator. The Skill itself runs on text alone. Shared storage is not a security boundary. Record suspected exposure or deviations. Freeze the content and packet assembly in this commit. No change to the R1 scoring, experiment order, evidence rules or selection criteria.

## Order

- Development T1, T2, T3 on S0. Grade in order T3, T1, T2. Record each eligible failure. Repair the most severe, breaking ties by case then ID. Rerun its original input on frozen S1.
- S1 is a modular package guided by development only. Archive its exact instructions and files before the matched rerun. Validation V1 in P, S0, S1 order and V2 in S1, S0, P order. Dispatch all generations before releasing any for grading. Grading positions 5, 3, 1, 6, 2, 4. Blind V2 at the first listed seat. No solver feedback for graders. Follow the [protocol](../../protocol.md) for selection.
- [Run register](runs.csv) maps opaque IDs, conditions and hashes. The instructions digest excludes the separate JSON request. Reconstruct exact messages with the [assembly helper](relay.py). Read frozen resources at the campaign base commit. Record actual exceptions in the report.

### Relay receipt convention

Each new child was asked to read only its opaque token's .in with cat, treat the entire file as one message and write the raw answer to a new .out via a single no-clobber literal heredoc. The same transport envelope requested no other access, no trailing spaces and a receipt or exposure report. This wrapper is outside the experiment message hash. Responses were copied byte-for-byte. CSV times are delivery times from file metadata, not model runtime measurements. The event digest covers the complete role message including attachments. The generator instruction digest in runs.csv excludes the final blank line and input. Reconstruct messages by calling relay.packet with the trial ID, task (gen/rate/solve/match) and generation arm for gen. Use the archived package for S1. Output words use whitespace splitting including Markdown table syntax.

## S1 lock · 2026-12-20 UTC

[Package manifest](S1.sha256) and [assembled text](bundle.md) saved before the matched rerun. Use all files from [S1](S1/jubensha/SKILL.md) in entry-file order. Each segment is a line containing three dashes, a space, the relative path, a space and three dashes, then LF and the exact file bytes. Insert two LF between segments. The assembled SHA-256 is 3cbbe1a48f4be74ce4c2b04c0bdf4c32dde0bc8550f33a2e923c4601868a6d7b. S0 remains at its original path so R1 can be checked directly. Neither version depends on the relay or any project script.

The development case selected for rerun is T3, the only game with a lost point and the game with the independent host-script concern. No validation output was used in the revision. After this lock no further editing is permitted during comparison. Overlap wall time of independent jobs where capacity permits. Keep rating packets separate and release validation grading only after the six games have arrived.

## Close · 2026-12-20 UTC

P3b and P3c finished. All 26 responses were captured once. The lock preceded all S1 generations. Independent validation generation overlapped the matched rerun. The first two V2 solves and comparisons were dispatched as those games became available. All six games arrived before the shuffled validation grading. The final comparison followed a session pause. The [report](report.md) includes failure analysis, review limitations, measured volume and the selection.

**Selected candidate for P4** — commit `0cc3e8a`, directory [S1/jubensha](S1/jubensha/SKILL.md). SHA-256 of [S1.sha256](S1.sha256) is `4d43b41fb76e5df765de92250f16e72916d3844f6541a2879dfbf03d1896e6e4`. The manifest covers the seven Skill files and the separate transport copy. Only the seven Skill files belong inside the future Skill directory. Keep the original S0 at its R1 path in this checkout. No F1 or H1 was created.

### Verify from the repository root

```sh
sha256sum -c evaluation/freeze.sha256
python3 -B evaluation/runs/iteration-01/verify.py
```

The [offline verifier](verify.py) reconstructs the S1 bundle and the 26 messages from this checkout, checks the response and request digests, reconstructs each player packet from the release trace, checks all ten single-game summaries and recomputes selection. It requires no relay directory. It checks the saved evidence, without regenerating any game. Use this revision for verification if a later submission changes the S0 path.

The transport requested no trailing spaces. Two original responses retained Markdown hard breaks (11 lines in a61 and two in k33). The k33 player packet reproduces both of its source breaks. These 15 lines trigger Git's default trailing-whitespace check. They are preserved for exact response and packet hashes. All other staged paths passed the default check.
