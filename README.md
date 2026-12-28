# Seungwoo Cheon

Media Data Science · Pusan National University · Expected graduation February 2027

In Busan, I studied how steep streets affect access to services. In Japan, I designed a tool for grocers setting prices before closing. In both projects, I wanted people to see what would change a recommendation.

## [Sanmandi Maps](sanmandi/README.md) · What does a road name hide?

Two districts in Busan shared a road name. Pooling their records gave both the same estimate for the share of addresses without a residential keyword. A new check showed how much that average concealed.

| Grouped by road name | District A | District B |
| ---: | ---: | ---: |
| 50.0% | 3.7% | 96.3% |

As lead author, I prepared the road data and evaluated mobility barriers. This Python extract reproduces the original building-use indicator across 8,352 road rows. The new audit identifies which matches need a second look.

[See the two-district comparison](sanmandi/README.md) · [Python](sanmandi/building_use.py) · [Audit](sanmandi/audit.py)

## [Nebishiru · ネビシル](nebishiru/README.md) · What price goes on the shelf?

A grocer has five meals left at ¥600 each. The store prototype drops the suggested price from **¥330 to ¥240** as the clock moves from 61 to 60 minutes before closing. Would that change justify relabeling the food?

I led the project and designed the price review flow. The Swift excerpt shows how the app uses time and stock levels to suggest a discount and a final price. It also fixes a one-yen rounding error.

[Inspect the pricing rules](nebishiru/README.md) · [Swift](nebishiru/Markdown.swift)

## TemPad and KBO-BAT

| Project | What the code checks | Source |
| --- | --- | --- |
| [TemPad](tempad/README.md) | When contact is lost, how should a chart show the gap? | [JavaScript](tempad/history.mjs) |
| [KBO-BAT](kbo-bat/README.md) | When should repeated motion readings count as one shake? | [Swift](kbo-bat/ShakeReplay.swift) |

I led product planning and data analysis for both projects. Each folder includes a short replay or test using simulated inputs.

## Run a case

Each case runs independently. Use Python 3.9+, Swift or Node.js 18+ for the corresponding example. No additional packages are required.

```sh
python3 sanmandi/building_use.py
python3 -m unittest discover -s sanmandi
swift nebishiru/Markdown.swift
node --test tempad/history.test.mjs
swift kbo-bat/ShakeReplay.swift
```

These are edited excerpts from existing projects. The Sanmandi example uses anonymized counts. AI assisted with the code cleanup, follow-up analysis, documentation and tests.
