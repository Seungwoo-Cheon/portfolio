# KBO-BAT · Counting shakes during a game

A single wave of a phone can produce several high acceleration readings.
Which ones should add a point to the fan’s on-screen cheer counter?

I worked on KBO-BAT as project manager and data analyst. The iOS
prototype used phone motion for fan engagement. I kept that signal out of
the proposed inspection criteria for rental light sticks.

[ShakeReplay.swift](ShakeReplay.swift) preserves the prototype’s
`PhoneShakeDetector` and adds a standalone replay. The app requested
30 motion updates per second and calculated the magnitude of the phone’s
acceleration with gravity removed. This replay feeds the detector synthetic
magnitudes from the app’s test suite, without a phone or a connected light stick.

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

The waiting period limits double counting but can miss rapid, distinct
shakes. These checks verify the rule on simulated inputs. Measuring accuracy
would require recordings with independently labeled gestures.

## Replay and test

From the repository root, run with the Swift toolchain. No packages are required.

```sh
swift kbo-bat/ShakeReplay.swift
```

```text
Samples: 8 | Shakes: 2 | Accepted times (s): [1.0, 2.2]
5 checks passed
```
