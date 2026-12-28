struct PhoneShakeDetector {
    private var armed = true
    private var lastSampleNs: Int64 = -1
    private var lastShakeNs: Int64?

    mutating func consume(magnitude: Double, timestamp: Double) -> Bool {
        // Round each timestamp once. Subtracting 1.0 from 1.45 in seconds
        // can otherwise put a shake just below the 450 ms threshold.
        guard magnitude.isFinite, magnitude >= 0, timestamp >= 0,
              let nowNs = Int64(exactly: (timestamp * 1_000_000_000).rounded()),
              nowNs > lastSampleNs else { return false }
        lastSampleNs = nowNs

        if magnitude < 0.30 { armed = true }
        guard armed, magnitude >= 1.15 else { return false }
        if let previous = lastShakeNs, nowNs - previous < 450_000_000 { return false }
        armed = false
        lastShakeNs = nowNs
        return true
    }
}

// Standalone replay of the prototype's motion events.
typealias Sample = (seconds: Double, magnitude: Double)

func acceptedTimes(_ samples: [Sample]) -> [Double] {
    var detector = PhoneShakeDetector()
    return samples.compactMap { sample in
        let accepted = detector.consume(magnitude: sample.magnitude, timestamp: sample.seconds)
        return accepted ? sample.seconds : nil
    }
}

let trace: [Sample] = [
    (0, 0.1), (1, 1.4), (2, 1.8), (2.1, 0.1),
    (2.2, 1.4), (2.3, 0.1), (2.4, 1.4), (3, .nan)
]
let events = acceptedTimes(trace)
print("Samples: \(trace.count) | Shakes: \(events.count) | Accepted times (s): \(events)")

precondition(events == [1, 2.2], "Original app test trace")
precondition(acceptedTimes([(0, 1.14), (1, 1.15)]) == [1], "Inclusive trigger threshold")
precondition(acceptedTimes([(0, 2), (1, 0.30), (2, 2)]) == [0], "Strict settling threshold")
precondition(acceptedTimes([(0, 2), (0.1, 0.29), (0.44, 2), (0.45, 2)]) == [0, 0.45],
             "Rearmed detector must still wait 450 ms")
precondition(acceptedTimes([(0, 2), (.nan, 0), (1, 2), (2, 0), (3, .infinity)]) == [0],
             "Invalid samples must neither rearm nor trigger the detector")
precondition(acceptedTimes([(1, 2), (1.1, 0), (1.449999, 2), (1.45, 2)]) == [1, 1.45],
             "Count exactly 450 ms after a nonzero start, but not a microsecond earlier")
precondition(acceptedTimes([(1, 2), (1.1, -1), (2, 2)]) == [1],
             "A negative magnitude cannot rearm the detector")
precondition(acceptedTimes([(1, 2), (1.3, 2), (1.2, 0), (2, 2)]) == [1],
             "A late reading cannot rearm the detector")
precondition(acceptedTimes([(1, 2), (1, 0), (2, 2)]) == [1],
             "A duplicate timestamp cannot rearm the detector")
print("9 checks passed")
