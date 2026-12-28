# KBO-BAT · Counting shakes during a game

A single wave of a phone can produce several high acceleration readings.
Which ones should add a point to the fan’s on-screen cheer counter?

I worked on KBO-BAT as project manager and data analyst. The iOS
prototype used phone motion for fan engagement. I kept that signal out of
the proposed inspection criteria for rental light sticks.

The app requested 30 motion updates per second and measured acceleration
with gravity removed. [ShakeReplay.swift](ShakeReplay.swift) replays eight
synthetic readings from the original iOS tests. Only **two shakes** count.

| Time (s) | Magnitude (g) | Counter decision |
| --- | --- | --- |
| 0.0 | 0.1 | Stay ready for the first peak. |
| 1.0 | 1.4 | Count the first peak at or above 1.15 g. |
| 2.0 | 1.8 | Ignore it. The phone has yet to settle below 0.30 g. |
| 2.1 | 0.1 | Allow a new peak. |
| 2.2 | 1.4 | Count a second shake. |
| 2.3 | 0.1 | Allow a new peak. |
| 2.4 | 1.4 | Ignore it. Only 200 ms of the 450 ms waiting period have elapsed. |
| 3.0 | NaN | Skip the invalid reading. |

## What changed in the replay

The original detector could reject a peak at 1.45 seconds after counting
one at 1.00. Floating-point subtraction puts that interval just below
450 ms. The replay rounds each timestamp to the nearest nanosecond before
subtracting. It also skips negative magnitudes and duplicate or out-of-order
timestamps so they cannot reset the detector.

The waiting period limits double counting but can miss rapid, distinct
shakes. Measuring accuracy would require independently labeled gestures.

## Replay and test

From the repository root, run with the Swift toolchain. No packages are required.

```sh
swift kbo-bat/ShakeReplay.swift
```

```text
Samples: 8 | Shakes: 2 | Accepted times (s): [1.0, 2.2]
9 checks passed
```
