import assert from 'node:assert/strict';
import test from 'node:test';
import { minuteMean, readingAt, segmentedSamples, validSample } from './history.mjs';

// Small simulated fixtures, in seconds for readability.
const at = (seconds, change = {}) => ({
  date: seconds * 1000, contact: true, head: 36.6, torso: 36.8, ...change,
});

test('both readings must be finite and explicit loss of contact overrides numbers', () => {
  assert.equal(validSample(at(0)), true);
  assert.equal(validSample(at(NaN)), false);
  assert.equal(validSample(at(0, { contact: false })), false);
  assert.equal(validSample(at(0, { head: null })), false);
  assert.equal(validSample(at(0, { torso: NaN })), false);
});

for (const [cause, change] of [
  ['contact lost', { contact: false, head: null, torso: null }],
  ['signal missing while in contact', { contact: true, head: null, torso: null }],
]) {
  test(cause + ' breaks the line and clears the cursor until recovery', () => {
    const records = [at(0), at(5, change), at(10)];
    const points = segmentedSamples(records);
    assert.deepEqual(points.map(p => p.segment), [0, 1, 1]);
    assert.equal(points[1].contact, change.contact);
    assert.equal(readingAt(points, 4_999), points[0]);
    assert.equal(readingAt(points, 5_000), null);
    assert.equal(readingAt(points, 9_999), null);
    assert.equal(readingAt(points, 10_000), points[2]);
  });
}

test('without an explicit gap the previous sample expires after 75 seconds', () => {
  const records = [at(0), at(75), at(151)];
  assert.deepEqual(segmentedSamples(records).map(p => p.segment), [0, 0, 1]);
  assert.equal(readingAt(records, 150_001), null);
  assert.equal(readingAt([records[0]], 75_000), records[0]);
});

test('the cursor never jumps forward across a break in the plotted line', () => {
  const records = [at(0), at(100)];
  assert.equal(readingAt(records, 51_000), records[0]);
  assert.equal(readingAt(records, 75_000), records[0]);
  assert.equal(readingAt(records, 75_001), null);
  assert.equal(readingAt(records, 99_999), null);
  assert.equal(readingAt(records, 100_000), records[1]);
  // Exactly 75 seconds between samples still makes one continuous line.
  const continuous = [at(0), at(75)];
  assert.equal(readingAt(continuous, 51_000), continuous[1]);
});

test('the cursor picks the closer sample and breaks ties toward the earlier one', () => {
  const records = [at(0), at(10)];
  assert.equal(readingAt(records, -1), null);
  assert.equal(readingAt(records, 5_000), records[0]);
  assert.equal(readingAt(records, 5_001), records[1]);
});

test('two samples in one minute carry the same total weight as one in the next', () => {
  const records = [
    at(0, { torso: 36 }), at(5, { torso: 37 }), at(60, { torso: 37.5 }),
    at(120, { contact: false }),
  ];
  assert.equal(minuteMean(records), 37);
  assert.equal(minuteMean(records, 'head'), 36.6);
});

test('empty windows and windows without usable samples have no mean', () => {
  assert.ok(Number.isNaN(minuteMean([])));
  assert.ok(Number.isNaN(minuteMean([at(0, { head: null })])));
});

test('a timestamp or contact flag cannot be averaged as a temperature', () => {
  assert.throws(() => minuteMean([at(10)], 'date'), RangeError);
  assert.throws(() => minuteMean([at(10)], 'contact'), RangeError);
});
