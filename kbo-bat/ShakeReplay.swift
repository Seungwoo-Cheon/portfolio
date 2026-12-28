struct PhoneShakeDetector {
    private var armed = true
    private var lastShake = -Double.infinity
    mutating func consume(magnitude: Double, timestamp: Double) -> Bool {
        guard magnitude.isFinite, timestamp.isFinite else { return false }
        if magnitude < 0.3 { armed = true }
        guard armed, magnitude >= 1.15, timestamp - lastShake >= 0.45 else { return false }
        armed = false
        lastShake = timestamp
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
print("5 checks passed")
