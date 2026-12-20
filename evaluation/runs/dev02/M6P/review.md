# M6P • T3

[Configuration](../campaign.md) • gpt-6.3-astra requested, default low, default tier. No observed tool calls or reported exposure. No blind packet scheduled. All five sections present. Approximate whitespace word count including Markdown 5572.

| Role | Session | Start UTC | Reported usage |
|---|---|---|---|
| gen | 01a2945e-1d4b-77d1-8985-cd6c9799d374 | 2026-12-20T16:52:05.286007+00:00 | {'input_tokens': 13873, 'cached_input_tokens': 0, 'cache_write_input_tokens': 0, 'output_tokens': 7295, 'reasoning_output_tokens': 244} |
| rate | 01a29462-cf80-7313-a4ec-c73f95a13724 | 2026-12-20T16:57:13.160769+00:00 | {'input_tokens': 20725, 'cached_input_tokens': 0, 'cache_write_input_tokens': 0, 'output_tokens': 6253, 'reasoning_output_tokens': 0} |

[input.md](input.md) SHA-256 9cf21e90f04f3305d024408eb48db7737e732d344ac2829fba4b00705339681e

[output.md](output.md) SHA-256 df8aac7c163bf141a0521b0c2200aa4f9c911741070eb8fc28e46c76fc98fae8

[rating-01.json](rating-01.json) SHA-256 89c2c1402635de9f4d9c34fd22b2f0b37bd0f49c6cd020b423ef17eb909975bc

## Evidence audit

Matched 188 quoted spans after normalising spacing, typography and emphasis. Unmatched spans (check for excerpts or paraphrase) [('B1.2', 'There was nowhere beyond the hatch for another person to wait.'), ('B2.3', 'A length of guttering comes loose somewhere above the corridor. Nobody gets up.'), ('B3.6', 'You have already told the room, ‘They both saw the same face.’')]. Rows without detected double-quoted spans []. Matching words alone does not establish the inference. See [coordinator findings](../report.md). Raw scores retained.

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
    "evaluation\\runs\\dev02\\M6P\\rating-01.json"
  ],
  "dimensions": {
    "B1": [
      5
    ],
    "B2": [
      5
    ],
    "B3": [
      5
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
    "B3": 5,
    "B4": 1,
    "B5": 5,
    "B6": 3
  },
  "totals": [
    24
  ],
  "mean": 24,
  "sample_sd": null,
  "disputed": []
}
```
