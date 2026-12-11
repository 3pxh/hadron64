import Foundation
import Observation
import StoreKit

/// Tips: three consumable in-app purchases ($1, $3, $5) that unlock nothing and support the game.
/// Every mode is free; the tips live on the Support sheet (Home → Support the Game).
@Observable @MainActor
final class TipJar {
    static let productIDs = ["com.hoqqanen.hadron64.tip1",
                             "com.hoqqanen.hadron64.tip3",
                             "com.hoqqanen.hadron64.tip5"]
    static let reviewURL = URL(string: "https://apps.apple.com/app/id6825687801?action=write-review")!

    enum Status: Equatable { case idle, purchasing(String), thanked, failed }

    /// The tips, cheapest first, with the App Store's localized names and prices.
    private(set) var products: [Product] = []
    /// When loading is done and `products` is empty, the store is unreachable: the sheet says so
    /// (no made-up prices) and offers Try again.
    private(set) var loading = false
    var status: Status = .idle
    /// Set by the first tip, ever.
    private(set) var hasTipped: Bool {
        didSet { defaults.set(hasTipped, forKey: "hasTipped") }
    }
    @ObservationIgnored private let defaults: UserDefaults
    @ObservationIgnored private var updates: Task<Void, Never>?

    init(defaults: UserDefaults = .standard) {
        self.defaults = defaults
        hasTipped = defaults.bool(forKey: "hasTipped")
    }

    /// Call once at launch: finishes any tip that completed while the app wasn't looking.
    func start() {
        guard updates == nil else { return }
        updates = Task { [weak self] in
            for await result in StoreKit.Transaction.updates { await self?.handle(result) }
        }
        Task { await load() }
    }

    func load() async {
        guard products.isEmpty, !loading else { return }
        loading = true
        let loaded = (try? await Product.products(for: Self.productIDs)) ?? []
        products = loaded.sorted { $0.price < $1.price }
        loading = false
    }

    func buy(_ product: Product) async {
        status = .purchasing(product.id)
        do {
            switch try await product.purchase() {
            case .success(let result): await handle(result)
            case .pending, .userCancelled: status = .idle   // Ask to Buy arrives later through `updates`.
            @unknown default: status = .idle
            }
        } catch {
            status = .failed
        }
    }

    private func handle(_ result: VerificationResult<StoreKit.Transaction>) async {
        guard case .verified(let t) = result else { status = .failed; return }
        await t.finish()
        hasTipped = true
        status = .thanked
    }
}
