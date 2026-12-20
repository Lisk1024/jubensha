# L7C • T1

[Configuration](../campaign.md) • gpt-6.3-astra requested, default low, default tier. No observed tool calls or reported exposure. No blind packet scheduled. All five sections present. Approximate whitespace word count including Markdown 5057.

| Role | Session | Start UTC | Reported usage |
|---|---|---|---|
| gen | 01a2945e-134b-7712-99e8-af49169d8d70 | 2026-12-20T16:52:02.686845+00:00 | {'input_tokens': 13816, 'cached_input_tokens': 9216, 'cache_write_input_tokens': 0, 'output_tokens': 6565, 'reasoning_output_tokens': 100} |
| rate | 01a29462-d417-77f1-9c34-2f82fd567174 | 2026-12-20T16:57:14.313488+00:00 | {'input_tokens': 20082, 'cached_input_tokens': 0, 'cache_write_input_tokens': 0, 'output_tokens': 6033, 'reasoning_output_tokens': 60} |

[input.md](input.md) SHA-256 04fc67df323a4d32f291452067c9c33cdee9ffad51abd43ee7e28ebc90a5fff6

[output.md](output.md) SHA-256 754362910fd5aa0e1181573c6308ff1759bbc75c936565be68cc016b1c87ec75

[rating-01.json](rating-01.json) SHA-256 c02c5c58ae82d43be993a4c6b709e1692f61cfd43c435983172306a7b7e7d7f1

## Evidence audit

Matched 161 quoted spans after normalising spacing, typography and emphasis. Unmatched spans (check for excerpts or paraphrase) []. Rows without detected double-quoted spans []. Matching words alone does not establish the inference. See [coordinator findings](../report.md). Raw scores retained.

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
    "evaluation\\runs\\dev02\\L7C\\rating-01.json"
  ],
  "dimensions": {
    "B1": [
      5
    ],
    "B2": [
      5
    ],
    "B3": [
      4
    ],
    "B4": [
      1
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
    "B3": 4,
    "B4": 1,
    "B5": 5,
    "B6": 3
  },
  "totals": [
    23
  ],
  "mean": 23,
  "sample_sd": null,
  "disputed": []
}
```
