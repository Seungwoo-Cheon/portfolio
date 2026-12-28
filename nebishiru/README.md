# Nebishiru · A price a grocer can check

A manager has five prepared meals left at ¥600 each. In two separate reviews, the iOS prototype showed **1.0 hour to closing**. One review suggested ¥330 per meal, the other ¥240. How could the manager tell which price to approve?

## Reproduce the decision

The dashboard read the time when the screen opened and rounded hours to one decimal place for display. Its pricing rule used the full minute count. The rainy-day demo also gave staff a fixed explanation recommending 50% off, even when the offer differed.

The [Swift replay](Markdown.swift) generates the explanation and ticket price from one calculation. Run it from the repository root.

```sh
swift nebishiru/Markdown.swift
```

```text
61 min to close | 5 left | 45% off | ¥330
60 min to close | 5 left | 60% off | ¥240
All pricing checks passed
```

| Minutes to closing | 1–4 units | 5 or more units |
| --- | ---: | ---: |
| Over 150 | 20% off | 30% off |
| 61–150 | 35% off | 45% off |
| 0–60 | 50% off | 60% off |

The replay keeps all six rates. It rounds down once in whole yen, correcting a case where 30% off ¥350 produced ¥244 instead of ¥245. It withholds an offer for a zero-yen ticket, invalid price, empty stock or negative time.

## Is the lower price worth it?

Suppose the manager could sell four meals at ¥330. That brings in ¥1,320. Selling all five at ¥240 brings in ¥1,200. With the same inventory cost, avoiding one disposal would have to save **more than ¥120 plus relabeling labor** for the deeper discount to pay off. This example assumes no other costs change.

I led the separate sales analysis using point-of-sale data from three supermarkets. I used LightGBM to estimate sale probability and compared expected profit against a flat 30% discount in simulation. The code here covers the prototype’s review screen only.

## What I would test in a store

I would ask the closing manager to recount stock and refresh the time before approving a price. I would record whether staff accepted, edited or rejected each offer and why. Repeated overrides near 60 minutes would be a reason to revisit the cutoff with staff.

For a pilot, I would compare similar shifts by store, weekday and product. I would report how often staff reviewed eligible items alongside margin after waste and labor costs.
