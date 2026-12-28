struct Markdown: Equatable {
    let percent: Int
    let priceYen: Int

    static func suggest(priceYen: Int, quantity: Int, minutesLeft: Int) -> Markdown? {
        guard priceYen > 0, priceYen <= Int.max / 100, quantity > 0, minutesLeft >= 0
        else { return nil }

        let percent: Int
        switch minutesLeft {
        case ...60:  percent = quantity >= 5 ? 60 : 50
        case ...150: percent = quantity >= 5 ? 45 : 35
        default:     percent = quantity >= 5 ? 30 : 20
        }

        // Truncate fractional yen only after multiplying by the retained percentage.
        return Markdown(percent: percent, priceYen: priceYen * (100 - percent) / 100)
    }
}

let cases: [(minutes: Int, units: Int, percent: Int, price: Int)] = [
    (151, 4, 20, 480), (151, 5, 30, 420),
    (150, 4, 35, 390), (150, 5, 45, 330),
    (61,  4, 35, 390), (61,  5, 45, 330),
    (60,  4, 50, 300), (60,  5, 60, 240)
]

for row in cases {
    let offer = Markdown.suggest(priceYen: 600, quantity: row.units, minutesLeft: row.minutes)
    precondition(offer == Markdown(percent: row.percent, priceYen: row.price))
    print("\(row.minutes) min | \(row.units) left | \(row.percent)% off | ¥\(row.price)")
}

precondition(Markdown.suggest(priceYen: 350, quantity: 5, minutesLeft: 151)?.priceYen == 245)
precondition(Markdown.suggest(priceYen: 599, quantity: 3, minutesLeft: 0)?.priceYen == 299)
precondition(Markdown.suggest(priceYen: 600, quantity: 0, minutesLeft: 60) == nil)
precondition(Markdown.suggest(priceYen: 600, quantity: 5, minutesLeft: -1) == nil)
precondition(Markdown.suggest(priceYen: 0, quantity: 5, minutesLeft: 60) == nil)
print("13 checks passed")
