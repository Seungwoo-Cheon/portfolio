# Sanmandi Maps · Checking road names before comparing neighborhoods

I led data preparation and statistical analysis for a study of hillside mobility in Busan. I compared 14,820 street segments, shortlisted ten routes and proposed lifts or monorails at five sites. This example checks one input to the road table.

## What I would flag for a planner

**Four road rows in the study area lose their match when district is required.** In each case, the name appears in the address data only outside that district. I would check the official road segment register and the location of each road before using the indicator. A street can cross a district boundary.

For the 90 rows with different estimates, I would compare the two estimates side by side. If a site comparison depends on which one I use, I would hold that recommendation for review.

## What the Python audit measures

The [Python calculation](building_use.py) measures the share of nonblank building-use labels that contain **no residential keyword**. A school and an unknown nonempty label both count toward that share. It cannot measure commercial floor space. A zero means every observed label contained a residential keyword. A missing value means there was no usable match.

I reran the calculation on 382,826 Busan road-name address records. Grouping by road name reproduced all 8,352 saved road-table values, including missing entries. The [follow-up audit](audit.py) adds district to the key and compares values at four decimal places.

| Result | All Busan | Three study districts |
| --- | ---: | ---: |
| Unchanged | 7,701 | 1,778 |
| Changed | 339 | 90 |
| Lost a match | 28 | 4 |
| Missing in both | 284 | 25 |
| **Road rows** | **8,352** | **1,897** |

The right column is a subset of the left. It covers Busanjin-gu, Dong-gu and Seo-gu. Both columns use the same citywide address pool. The 14,820 segments belong to the separate analysis of travel conditions.

## Try one shared name

I selected a clear example from outside the three study districts. The [anonymized counts](example.csv) show why a single citywide average can hide local differences.

| Group | Labels without a residential keyword | Share |
| --- | ---: | ---: |
| District A | 1 of 27 | 3.70% |
| District B | 26 of 27 | 96.30% |
| Both together | 27 of 54 | 50.00% |

Run the example and [tests](test_building_use.py) from the repository root with Python 3.9+.

```sh
python3 sanmandi/building_use.py
python3 -m unittest discover -s sanmandi
```

The public example uses only these two sets of counts. The full audit requires two local UTF-8 CSV files. The address file needs `시군구`, `도로명` and `건축물용도`. The road file needs `시군구명`, `도로명` and `건물용도비`. Both commands print counts only.

```sh
python3 sanmandi/audit.py addresses.csv roads.csv
python3 sanmandi/audit.py addresses.csv roads.csv --study-area
```
