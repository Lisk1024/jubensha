# B3Y • T2

[Configuration](../campaign.md) • gpt-6.3-astra requested, default low, default tier. No observed tool calls or reported exposure. No blind packet scheduled. All five sections present. Approximate whitespace word count including Markdown 5489.

| Role | Session | Start UTC | Reported usage |
|---|---|---|---|
| gen | 01a2945e-1859-7683-a9db-4e2518048192 | 2026-12-20T16:52:03.991004+00:00 | {'input_tokens': 13868, 'cached_input_tokens': 0, 'cache_write_input_tokens': 0, 'output_tokens': 7419, 'reasoning_output_tokens': 196} |
| rate | 01a29462-cafd-7083-9f46-9e5051b0b130 | 2026-12-20T16:57:11.960090+00:00 | {'input_tokens': 20892, 'cached_input_tokens': 0, 'cache_write_input_tokens': 0, 'output_tokens': 6202, 'reasoning_output_tokens': 27} |

[input.md](input.md) SHA-256 cb316d004cfe265999f9e19bd112988c868a4ad550fe65c23666e4ea443f4f62

[output.md](output.md) SHA-256 eaa75d6d749cfd57af4b0bedaf22956a799ecefe372c8eeffe9f2706025da3ab

[rating-01.json](rating-01.json) SHA-256 10f1e591de67b06534f812089e5831210036bbe72258ca79b10db1286bb1a397

## Evidence audit

Matched 168 quoted spans after normalising spacing, typography and emphasis. Unmatched spans (check for excerpts or paraphrase) [('B4.5', 'A challenge permits the challenged player to answer, produce evidence or say ‘I decline to answer.’')]. Rows without detected double-quoted spans []. Matching words alone does not establish the inference. See [coordinator findings](../report.md). Raw scores retained.

## Offline check

```json
{
  "valid_input_structures": 5,
  "rubric_maxima": {
    "B1": 5,
    "B2": 5,
    "B3": 7,
    "B4": 5,
    "B5": 5,
    "B6": 3
  },
  "ratings": [
    "evaluation\\runs\\dev02\\B3Y\\rating-01.json"
  ],
  "dimensions": {
    "B1": [
      5
    ],
    "B2": [
      5
    ],
    "B3": [
      6
    ],
    "B4": [
      5
    ],
    "B5": [
      5
    ],
    "B6": [
      3
    ]
  },
  "mean_dimensions": {
    "B1": 5,
    "B2": 5,
    "B3": 6,
    "B4": 5,
    "B5": 5,
    "B6": 3
  },
  "totals": [
    29
  ],
  "mean": 29,
  "sample_sd": null,
  "disputed": []
}
```
