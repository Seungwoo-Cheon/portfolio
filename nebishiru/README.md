# Nebishiru · A price a grocer can check

A prepared meal normally costs ¥600. With 61 minutes to closing and five
units left, the store dashboard suggests **45% off, or ¥330**. One minute
later the same stock triggers **60% off, or ¥240**. Staff can see the
size of the price change before applying it.

As project lead and data analyst, I designed the price review flow.
This [Swift extract](Markdown.swift) isolates the time and inventory rules
in the iOS prototype. The separate sales model and profit simulation are
outside this code sample.

| Minutes to closing | 1–4 units | 5 or more units |
| --- | ---: | ---: |
| Over 150 | 20% off | 30% off |
| 61–150 | 35% off | 45% off |
| 0–60 | 50% off | 60% off |

## What changed in the extract

The original screen combined pricing, promotion copy and UI state. This
version takes three explicit inputs and returns the rate and ticket price
together. It skips sold-out items, invalid prices and negative time.

The original floating-point formula could display ¥244 after a 30% discount
on ¥350. Multiplying by 70 before dividing by 100 gives **¥245** and still
rounds fractional yen down. The six discount rates are unchanged.

## Run the checks

From the repository root, use Swift to replay the same meal at both time
boundaries. The checks also cover the one-yen discrepancy and invalid inputs.

```sh
swift nebishiru/Markdown.swift
```

Before a store pilot, I would ask a closing manager whether the ¥90 price
step is worth relabeling. I would track overrides around the cutoff and
compare waste and realized margin on comparable shifts.
