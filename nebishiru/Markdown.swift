struct Markdown {
    let minutesLeft: Int
    let quantity: Int
    let percent: Int
    let priceYen: Int

    var review: String {
        "\(minutesLeft) min to close | \(quantity) left | \(percent)% off | ¥\(priceYen)"
    }

    init?(priceYen: Int, quantity: Int, minutesLeft: Int) {
        guard priceYen > 0, priceYen <= Int.max / 100, quantity > 0, minutesLeft >= 0
        else { return nil }

        let rate: Int
        switch minutesLeft {
        case ...60:  rate = quantity >= 5 ? 60 : 50
        case ...150: rate = quantity >= 5 ? 45 : 35
        default:     rate = quantity >= 5 ? 30 : 20
        }

        // Round down once, in whole yen. A free item needs manual review.
        let ticket = priceYen * (100 - rate) / 100
        guard ticket > 0 else { return nil }
        self.minutesLeft = minutesLeft
        self.quantity = quantity
        self.percent = rate
        self.priceYen = ticket
    }
}

let cases: [(minutes: Int, units: Int, percent: Int, price: Int)] = [
    (151, 4, 20, 480), (151, 5, 30, 420),
    (150, 4, 35, 390), (150, 5, 45, 330),
    (61,  4, 35, 390), (61,  5, 45, 330),
    (60,  4, 50, 300), (60,  5, 60, 240)
]

for row in cases {
    guard let offer = Markdown(priceYen: 600, quantity: row.units, minutesLeft: row.minutes)
    else { fatalError("Expected a valid offer at \(row.minutes) minutes") }
    precondition(offer.percent == row.percent && offer.priceYen == row.price)
    let inputs = "\(row.minutes) min to close | \(row.units) left"
    precondition(offer.review == "\(inputs) | \(row.percent)% off | ¥\(row.price)")
    if row.units == 5 && row.minutes <= 61 { print(offer.review) }
}

let originalPrice = Int(Double(350) * (1.0 - Double(30) / 100.0))
precondition(originalPrice == 244)
precondition(Markdown(priceYen: 350, quantity: 5, minutesLeft: 151)?.priceYen == 245)
precondition(Markdown(priceYen: 599, quantity: 3, minutesLeft: 0)?.priceYen == 299)
precondition(Markdown(priceYen: 600, quantity: 0, minutesLeft: 60) == nil)
precondition(Markdown(priceYen: 600, quantity: 5, minutesLeft: -1) == nil)
for price in [0, 1, 2, Int.max] {
    precondition(Markdown(priceYen: price, quantity: 5, minutesLeft: 60) == nil)
}
print("All pricing checks passed")
