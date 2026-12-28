# TemPad · Reading gaps in a temperature chart

When a user moves the cursor over a gap, should the chart show the next
available reading? In the TemPad web prototype, a recorded loss of contact
clears the cursor immediately. The next value stays hidden until its timestamp.

[history.mjs](history.mjs) extracts the history logic from version 9 of the
web simulation. The original prototype generated its readings in
JavaScript. This extract separates the data functions from the browser UI
and adds [tests](history.test.mjs) with small simulated inputs.

| Input | What the chart does |
| --- | --- |
| Contact ends, or either reading is missing | Retain the event, break the line and show a gap until a valid reading arrives. |
| More than 75 seconds pass between samples | Start a new line segment. A cursor lookup requires a preceding valid reading within 75 seconds. |
| Sampling frequency changes | Average each minute separately, then give every observed minute equal weight. |

For example, two values of 36 and 37 in the first minute average to 36.5.
A single value of 37.5 in the next minute brings the two-minute mean to 37.
Minutes with no usable data carry no weight.

## Run the tests

From the repository root, use Node.js 18 or newer. No packages are required.

```sh
node --test tempad/history.test.mjs
```

The functions take time-ordered records with millisecond timestamps in
`date`, a `contact` flag, and numeric `head` and `torso` values. Pass a
preselected time window to `minuteMean` and choose either region.
