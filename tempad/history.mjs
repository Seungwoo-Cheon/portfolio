// Input is in chronological order. Dates are milliseconds since the Unix epoch.
const MAX_AGE_MS = 75_000;

export function validSample(sample) {
  return Number.isFinite(sample?.date) &&
    sample.contact !== false &&
    Number.isFinite(sample?.head) &&
    Number.isFinite(sample?.torso);
}

// Keep invalid rows so the chart can distinguish a gap from a flat reading.
export function segmentedSamples(records) {
  let segment = 0;
  let previous = null;

  return records.map(sample => {
    if (!validSample(sample)) {
      segment++;
      previous = null;
    } else {
      if (previous && sample.date - previous.date > MAX_AGE_MS) segment++;
      previous = sample;
    }
    return { ...sample, segment };
  });
}

export function readingAt(records, date) {
  let before = null;
  let after = null;
  for (const sample of records) {
    if (sample.date <= date) {
      before = sample;
    } else {
      after = sample;
      break;
    }
  }

  // Explicit gaps take effect immediately, even beside a valid future reading.
  if (!validSample(before) || date - before.date > MAX_AGE_MS) return null;
  // Only snap forward when the two readings share a chart segment.
  if (!validSample(after) || after.date - before.date > MAX_AGE_MS) return before;
  return after.date - date < date - before.date ? after : before;
}

const average = values => values.length
  ? values.reduce((sum, value) => sum + value, 0) / values.length
  : NaN;

// Extracted from historyData for a preselected window and a single region.
export function minuteMean(records, region = 'torso') {
  if (region !== 'head' && region !== 'torso') {
    throw new RangeError('Choose head or torso');
  }
  const minutes = new Map();
  for (const sample of records) {
    if (!validSample(sample)) continue;
    const minute = Math.floor(sample.date / 60_000);
    if (!minutes.has(minute)) minutes.set(minute, []);
    minutes.get(minute).push(sample[region]);
  }
  return average([...minutes.values()].map(average));
}
