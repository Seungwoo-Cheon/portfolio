# Seungwoo Cheon

Media Data Science · Pusan National University · Expected graduation February 2027

I work on decisions that depend on how data reaches people, from planners comparing steep streets in Busan to grocers pricing meals before closing.

## [Sanmandi Maps](sanmandi/README.md) · Can planners trust a road name?

As lead author, I integrated road, terrain and transit data to compare access to services across **14,820 street segments** in three Busan districts.

I revisited one step in the analysis. Matching on both district and road name changed a building-use indicator for **90 of 1,897 road rows** in the study area. **Four more lost their match.** I would check those four against the official road register first. Treating missing values as zero would make those roads look entirely residential.

[See the district comparison](sanmandi/README.md) · [Python audit](sanmandi/audit.py) · [Tests](sanmandi/test_building_use.py)

## [Nebishiru · ネビシル](nebishiru/README.md) · Which price should a grocer approve?

I led sales modeling and designed the price review flow for Japanese supermarkets. The prototype showed **1.0 hour** to closing in two cases with different prices for the same ¥600 meal.

| Time to close | Stock | Suggested discount | Shelf price |
| --- | ---: | ---: | ---: |
| 61 minutes | 5 | 45% | ¥330 |
| 60 minutes | 5 | 60% | ¥240 |

The Swift example shows the exact time, discount and price together using the dashboard’s six rules. In a separate analysis, I used LightGBM to predict sale probability at different discounts.

[Review the pricing decision](nebishiru/README.md) · [Swift replay and checks](nebishiru/Markdown.swift)

## Two shorter examples

I led product planning and data analysis on both projects.

| Project | Decision | Code |
| --- | --- | --- |
| [LG TemPad](tempad/README.md) | What should a caregiver see when the signal drops? | [JavaScript](tempad/history.mjs) |
| [KBO-BAT](kbo-bat/README.md) | When do two acceleration peaks count as one gesture? | [Swift](kbo-bat/ShakeReplay.swift) |

## Run the examples

Run any example from the repository root with Python 3.9+, Swift or Node.js 18+. Each uses only its standard library.

```sh
python3 sanmandi/building_use.py
python3 -m unittest discover -s sanmandi
swift nebishiru/Markdown.swift
node --test tempad/history.test.mjs
swift kbo-bat/ShakeReplay.swift
```

These are edited excerpts from my projects. Each case describes the original work and the checks added here. AI assisted with refactoring, follow-up analysis, documentation and tests.
