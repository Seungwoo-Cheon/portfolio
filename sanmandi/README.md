# Sanmandi Maps · One road name, two districts

Two districts in Busan each had 27 address records under the same road
name. Grouping by name gave both districts the same building-use indicator.
Separating the records revealed a difference worth checking before comparing
neighborhoods.

| Group | Records without a residential keyword | Share |
| --- | ---: | ---: |
| Both districts combined | 27 of 54 | 50.00% |
| District A | 1 of 27 | 3.70% |
| District B | 26 of 27 | 96.30% |

[These counts](example.csv) come from the archived study inputs. Road and
district names are withheld. This is one deliberately selected example.

## Original analysis

As lead author, I prepared road data for a study of hillside mobility.
The original Python script assigned 0 to use labels containing a Korean
residential keyword and 1 to any other nonempty label. It averaged those
flags by road name and joined the results to the road table.

The [refactored script](building_use.py) keeps that rule, removes a redundant
keyword list and uses the Python standard library. A school or an unfamiliar
nonempty label also receives a 1. The indicator cannot tell us how much
commercial floor space a road has.

## New check on the archived inputs

A rerun on **382,826 address records** matched
the saved indicator across all **8,352 road rows**, including 284 missing
values. These counts describe this preprocessing step. The map and the
route analysis use different units.

The [audit](audit.py) then added district to the matching key. Across the
8,352 road rows, the results were as follows.

| Change from the original join | Road rows |
| --- | ---: |
| Same value to four decimal places | 7,701 |
| Different value to four decimal places | 339 |
| Lost a match | 28 |
| Unmatched in both versions | 284 |

I would prioritize the 28 lost matches for a check against the road
register. A road can cross a district boundary, so a difference alone
cannot establish which assignment is correct.

## Run the case

From the repository root, use Python 3.9 or later. The first command
replays the two-district example and the second runs the tests.

```sh
python3 sanmandi/building_use.py
python3 -m unittest discover -s sanmandi
```

The full audit requires the original UTF-8 inputs, which are excluded here.
For a compatible local extract, run
`python3 sanmandi/audit.py addresses.csv roads.csv`. The address columns
are `시군구`, `도로명` and `건축물용도`. The road columns are `시군구명`,
`도로명` and `건물용도비`. The audit only prints counts.
