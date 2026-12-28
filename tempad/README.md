# LG TemPad · Reading gaps in a temperature chart

With readings at 0 and 100 seconds, the original chart broke the line
between them. At 51 seconds the cursor could already show the value from
second 100. The [revised lookup](history.mjs) keeps the earlier reading
through second 75, then leaves the cursor blank until the next reading.

I designed the caregiver view to distinguish changes in readings from
connection problems. This extract comes from version 9 of the web
simulation. The [tests](history.test.mjs) use simulated readings to check
the chart logic. Alert detection is a separate part of the project.

| Input | What the chart does |
| --- | --- |
| Contact ends, or either reading is missing | Retain the event, break the line and show a gap until a valid reading arrives. |
| Consecutive valid readings are at most 75 seconds apart | Show the closer reading. On a tie, keep the earlier one. |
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
`date`, a `contact` flag, and `head` and `torso` values. Both values must
be finite for a reading to count. The revised `minuteMean` accepts only
`head` or `torso` so a timestamp cannot be averaged by mistake.
