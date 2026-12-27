# S1 portability check

This optional experiment reuses two **seen** requests from [P3d](../runs/validation-02/report.md). It tests portability across providers. Keep it separate from the selection decision and the unseen H1 test. Use Python 3.10+ with an LF checkout. No packages or API account are needed for preflight.

## Offline preflight

From the repository root run

```sh
python3 -B evaluation/runs/validation-02/verify.py
python3 -B evaluation/portability/test_replay.py
python3 -B evaluation/portability/replay.py
```

Inspect the two generation packets in `evaluation/portability/local/preview/`. Each contains the R1 common and generator instructions, the exact S1 bundle and one request. The runner checks their hashes against b75 and r31 at 197f005. The tests reproduce the archived evaluator packets too. Neither the original games nor the rubric go to the generator.

## Live generation after approval

Choose a trusted OpenAI-compatible HTTPS Chat Completions endpoint with Bearer authentication, one user message, non-streaming text and support for `max_tokens`. Confirm the exact model ID, published parameter count, context window, output limit, reasoning defaults, data policy and cost. Record these and any unknowns before generation. The historical Astra token cap is unknown. The proposed cap of 8192 output tokens is configurable. Provider chat templates and sampling may differ. Keep the 2,500–3,500 word target unchanged.

Set environment variables in a private shell. Use a secret manager or Bash hidden input for the key. The runner does not load dotenv files. Keep credentials out of chat, URLs, arguments and Git. Use a base URL ending before `/chat/completions`.

```bash
export JUBENSHA_BASE_URL='https://provider.example/v1'
export JUBENSHA_MODEL='provider-model-id'
export JUBENSHA_MAX_TOKENS=8192
read -rs -p 'API key: ' JUBENSHA_API_KEY
export JUBENSHA_API_KEY
```

Each command below sends one potentially billable request. Use a new batch name per planned comparison. Keep the same name and settings for both cases. Inspect the first request status before sending the second.

```bash
python3 -B evaluation/portability/replay.py --batch pilot01 --send V3
python3 -B evaluation/portability/replay.py --batch pilot01 --send V4
unset JUBENSHA_API_KEY
```

## Evidence and review

The ignored directory `local/runs/pilot01/` holds settings, the request body, raw HTTP 200 response, exact returned text, timestamps, hashes, finish reason and reported usage where available. Review private provider metadata before sharing. No redirects, automatic retries or overwrites. A timeout can still incur charges. Inspect incomplete records and retain failed and truncated attempts. Document any approved replacement under a different batch ID. A stop reason alone cannot establish completeness.

After both generations, send only each `evaluator.md` payload in shuffled order to a fresh anonymous Astra evaluator under the [runbook](../../docs/RUNBOOK.md). Keep raw grades and check them with [check.py](../check.py). For V4 independently prepare and verify a first-seat passive packet containing only legally released clues. Never send the solver the evaluator packet or full output. Lock the finding before separate comparison. Report each case against the historical S1 comparator, including all six dimensions, critical failures, length, truncation and blind findings. Two examples cannot establish general model equivalence. Archive reviewed evidence outside the Skill.

## Single V3 pilot

On 2026-12-27 the approved scope is one S1 V3 generation with qwen3.6-27b at cn-beijing.maas.qianwenaiapi.com, batch pilot01, 8192 maximum output tokens, provider sampling and reasoning defaults. Parameter count (27B by model name), context and output limits, reasoning behaviour, pricing and data retention are unverified. Keep V4 offline. The runner supports an inherited HTTP CONNECT proxy and validates TLS for the destination.

Pilot01 returned *The Corridor’s Reflection* in approximately 180 seconds (HTTP 200, stop). Sections A–E and five player booklets are present. The whitespace count of 3,570 exceeds the target by 70. The provider reported 2,908 prompt and 9,119 completion tokens (3,712 reasoning), 12,027 total. The reported completion count exceeds the requested max_tokens of 8,192. Billing and the provider's cap semantics are unverified. Output SHA-256 is `2eb4047f4cdf264e4baf69820b88febea38c109c1e5f7bd6b6204d1103b0a1ec`. No formal assessment was performed. Do not repeat this request.
