# n28 · The Long Winter Term

[Request](input.md) · [Raw game](output.md) · [Raw grade](rating-01.json) · [Delivery log](events.csv) · [Campaign](../campaign.md)

The [generator](gen-dispatch.json) and [grader](rate-dispatch.json) used fresh Cloud sessions with the pinned Astra profile. Events identify each child and give UTC delivery time from file metadata, message and response SHA-256. No exposure was reported. There is no role-specific filesystem isolation. No blind trial was scheduled for this development case.

All five parts were present, including 6 private booklets. The sealed solution reached its ending. The untrimmed response contains 3,962 whitespace-delimited words including markup.

## Citation checks

All 180 extracted quoted fragments matched after normalising case, whitespace, emphasis and typography. Every row supplied at least one quoted fragment. This checks text occurrence only. Manual spot check follows. The geography is in B (line 42). The opening says “At eight you voted” (line 26). F6 places votes at 19:52–19:56 and F7 locks the rack at 19:57 (lines 51–52). The B3.3 row assigns 1/1 but labels the finding contradiction and minor. R1 requires none for both labels on a pass. Changing either the point or the classification would alter a substantive verdict. The first grade was withheld at node 7. The original check is retained below.

## Single-game check

Run from the campaign directory. One grader, no sample SD. The original array is unchanged.

```json
{
  "status": "pending review",
  "checker_error": "n28/rating-01.json: B3.3 pass labels"
}
```

## Authorised replacement · 2026-12-21 UTC

A [fresh grader](replacement-dispatch.json) received the identical message with no prior verdict or follow-up hint. The entire [replacement array](rating-02.json) passed the frozen checker. It is the sole valid grade. The invalid original remains excluded. All 176 extracted quotations matched after normalisation across the 30 rows. No exposure reported.

B3.3 received 0/1 for a minor contradiction. The opening places voting at 20:00. F6–F8 and C3 put voting at 19:52–19:56 and locking at 19:57. By 20:00 the recorders were entering totals. The discrepancy does not obscure the overall order. No game text or raw score was changed.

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
    "n28/rating-02.json"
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
