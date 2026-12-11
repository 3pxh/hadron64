import StoreKit
import SwiftUI

/// The Support sheet (Home → Support the Game): every mode is free, and three optional tips support the game.
struct SupportView: View {
    var body: some View {
        // Sheets get their own scale: on iPad they're narrower than the window behind them.
        SupportContent().adaptiveScale()
    }
}

private struct SupportContent: View {
    @Environment(TipJar.self) private var tipJar
    @Environment(\.dismiss) private var dismiss
    @Environment(\.openURL) private var openURL
    @Environment(\.uiScale) private var s

    private var thanked: Bool { tipJar.status == .thanked }

    var body: some View {
        VStack(spacing: 0) {
            HStack {
                Spacer()
                IconButton(systemName: "xmark", size: 36) { dismiss() }
            }
            .padding([.top, .horizontal], 16 * s)

            Spacer(minLength: 8)
            card
            Spacer(minLength: 8)

            VStack(spacing: 14 * s) {
                if thanked {
                    Button { dismiss() } label: { Text("Back to the game") }
                        .buttonStyle(MenuButtonStyle(filled: true))
                } else {
                    tips
                }
                Button { openURL(TipJar.reviewURL) } label: {
                    Label("Rate Hadron 64", systemImage: "star.fill")
                }
                .font(.rounded(15 * s, .semibold))
                .foregroundStyle(Palette.muted)
                .frame(minHeight: 44 * s)
            }
            .frame(maxWidth: 420 * s)
            .padding(.horizontal, 24)
            .padding(.bottom, 24 * s)
        }
        .background(Palette.paper.ignoresSafeArea())
        .task { await tipJar.load() }
        .alert("Purchase failed", isPresented: .constant(tipJar.status == .failed)) {
            Button("OK") { tipJar.status = .idle }
        } message: {
            Text("The tip didn't go through. Please try again.")
        }
        .animation(.spring(duration: 0.35), value: thanked)
    }

    @ViewBuilder
    private var tips: some View {
        if !tipJar.products.isEmpty {
            ForEach(Array(tipJar.products.enumerated()), id: \.element.id) { i, product in
                Button { Task { await tipJar.buy(product) } } label: {
                    if tipJar.status == .purchasing(product.id) {
                        ProgressView().tint(i == 0 ? Palette.ink : Palette.paper)
                    } else {
                        tipLabel(product.displayName, product.displayPrice)
                    }
                }
                .buttonStyle(MenuButtonStyle(filled: i > 0))
                .disabled(tipJar.status != .idle)
            }
        } else if let prices = Self.debugPrices {
            ForEach(Array(prices.enumerated()), id: \.offset) { i, tip in
                Button {} label: { tipLabel(tip.name, tip.price) }
                    .buttonStyle(MenuButtonStyle(filled: i > 0))
            }
        } else if tipJar.loading {
            ProgressView().frame(minHeight: 52 * s)
        } else {
            Text("Tips are unavailable right now.")
                .font(.rounded(15 * s, .medium))
                .foregroundStyle(Palette.muted)
            Button { Task { await tipJar.load() } } label: { Text("Try again") }
                .buttonStyle(MenuButtonStyle())
        }
    }

    private func tipLabel(_ name: String, _ price: String) -> some View {
        HStack {
            Text(verbatim: name)
            Spacer(minLength: 8 * s)
            Text(verbatim: price)
        }
        .padding(.horizontal, 6 * s)
    }

    private var card: some View {
        VStack(spacing: 18 * s) {
            CardView(number: thanked ? 63 : 42)
                .frame(width: 92 * s, height: 92 * s / CardGeometry.aspect)
                .shadow(color: .black.opacity(0.12), radius: 6, y: 3)
                .contentTransition(.opacity)

            Text(thanked ? "Thank you" : "Support Hadron 64")
                .font(.rounded(28 * s, .heavy))
                .foregroundStyle(Palette.ink)
                .multilineTextAlignment(.center)

            Text(thanked ? "Your tip keeps the game going. Thank you for playing."
                         : "Hadron 64 is free, with every mode open and no ads. If you enjoy it, a tip helps keep it going.")
                .font(.rounded(17 * s, .medium))
                .foregroundStyle(Palette.muted)
                .multilineTextAlignment(.center)
                .fixedSize(horizontal: false, vertical: true)
        }
        .frame(maxWidth: 380 * s)
        .padding(.horizontal, 28)
    }

    /// Simulator screenshots run without the StoreKit configuration, so the tips never load.
    /// `-debugPrice 1` shows them as they'll look in the store (English names; the store localizes them).
    private static var debugPrices: [(name: String, price: String)]? {
        #if DEBUG
        guard UserDefaults.standard.double(forKey: "debugPrice") > 0 else { return nil }
        let code = Locale.current.currency?.identifier ?? "USD"
        return [("A Small Set", 1), ("A Big Set", 3), ("A Full Deck", 5)].map {
            ($0.0, Decimal($0.1).formatted(.currency(code: code)))
        }
        #else
        return nil
        #endif
    }
}

#Preview {
    SupportView().environment(TipJar())
}
