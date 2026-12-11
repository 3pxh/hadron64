// App Store product page creative assets, one pair per language:
//   Header          21:9, 3840×1646, key art inside 1646×661 at (1097, 493)
//   Search Results   3:2, 3840×2560, key art inside 2168×1030 at (836, 765)
// The home screen's three fanned cards (21, 63, 42: a set) beside the screenshot headline "One rule."
// and its line, in the game's paper and ink. Everything that matters sits inside the safe area; the
// paper runs to the edges. Right-to-left languages put the words on the left.
//   swift scripts/appstore/make_teasers.swift OUT_DIR [lang ...]
// Writes OUT_DIR/<lang>/header-3840x1646.png and search-3840x2560.png (RGB, no alpha, as Apple requires).
import AppKit
import ImageIO

let root = URL(fileURLWithPath: #filePath).deletingLastPathComponent().appendingPathComponent("../..").standardized
let captions = try! JSONSerialization.jsonObject(with: Data(contentsOf: root.appendingPathComponent("scripts/screenshots/captions.json"))) as! [String: Any]
let args = Array(CommandLine.arguments.dropFirst())
guard let outDir = args.first else { print("usage: swift make_teasers.swift OUT_DIR [lang ...]"); exit(2) }
let langs = args.count > 1 ? Array(args.dropFirst()) : captions.keys.filter { $0 != "_order" }.sorted()
let rtl: Set<String> = ["ar"]

func rgb(_ hex: Int) -> NSColor {
    NSColor(srgbRed: CGFloat(hex >> 16 & 255) / 255, green: CGFloat(hex >> 8 & 255) / 255, blue: CGFloat(hex & 255) / 255, alpha: 1)
}
let paper = rgb(0xF3EFE6), ink = rgb(0x1C1C1E), muted = rgb(0x8A857A)
let dotColors = [rgb(0xDDAA33), rgb(0xBB5566), rgb(0x004488)]     // rows: yellow, red, blue

// Card in the app's units (CardGeometry: 788 × 1088). Bit i: column i/3, row i%3; solid when row+col is odd.
let cardW: CGFloat = 788, cardH: CGFloat = 1088
let dotX: [CGFloat] = [250, 538], dotY: [CGFloat] = [260, 544, 828], dotR: CGFloat = 92

func drawCard(_ n: Int, in ctx: CGContext) {   // card space, y down, origin top-left
    let body = CGPath(roundedRect: CGRect(x: 0, y: 0, width: cardW, height: cardH), cornerWidth: 64, cornerHeight: 64, transform: nil)
    ctx.saveGState()
    ctx.setShadow(offset: CGSize(width: 0, height: -18), blur: 60, color: NSColor.black.withAlphaComponent(0.16).cgColor)
    ctx.addPath(body); ctx.setFillColor(NSColor.white.cgColor); ctx.fillPath()
    ctx.restoreGState()
    for i in 0..<6 where n >> i & 1 == 1 {
        let col = i / 3, row = i % 3
        let c = CGPoint(x: dotX[col], y: dotY[row])
        let circle = CGRect(x: c.x - dotR, y: c.y - dotR, width: dotR * 2, height: dotR * 2)
        ctx.saveGState()
        ctx.addEllipse(in: circle); ctx.clip()
        if (row + col) % 2 == 1 {
            ctx.setFillColor(dotColors[row].cgColor); ctx.fill(circle)
        } else {
            ctx.setFillColor(NSColor.white.cgColor); ctx.fill(circle)
            ctx.setFillColor(dotColors[row].cgColor)
            var x = c.x - dotR
            while x < c.x + dotR { ctx.fill(CGRect(x: x, y: circle.minY, width: 23, height: circle.height)); x += 46 }
        }
        ctx.restoreGState()
        ctx.setStrokeColor(NSColor.black.cgColor); ctx.setLineWidth(16)
        ctx.strokeEllipse(in: circle)
    }
}

/// The fan, as on the home screen: ±12° about each card's bottom centre, 44/104 of a card width apart.
func drawFan(in ctx: CGContext, center: CGPoint, cardWidth w: CGFloat) {
    let k = w / cardW, h = cardH * k
    for i in [0, 2, 1] {   // middle card on top
        let n = [21, 63, 42][i], d = CGFloat(i - 1)
        ctx.saveGState()
        let bottom = CGPoint(x: center.x + d * w * 44 / 104, y: center.y + h / 2 - (i == 1 ? w * 8 / 104 : 0))
        ctx.translateBy(x: bottom.x, y: bottom.y)
        ctx.rotate(by: d * 12 * .pi / 180)
        ctx.translateBy(x: -w / 2, y: -h)
        ctx.scaleBy(x: k, y: k)
        drawCard(n, in: ctx)
        ctx.restoreGState()
    }
}

/// The fan's bounding box relative to its centre, for a card of width w (the outer cards lean out).
func fanSize(_ w: CGFloat) -> CGSize {
    let h = cardH * w / cardW, a = 12 * CGFloat.pi / 180
    let lean = w * 44 / 104 + w / 2 * cos(a) + h * sin(a)
    return CGSize(width: lean * 2, height: h * 1.02)
}

func rounded(_ size: CGFloat, _ weight: NSFont.Weight) -> NSFont {
    let base = NSFont.systemFont(ofSize: size, weight: weight)
    return NSFont(descriptor: base.fontDescriptor.withDesign(.rounded) ?? base.fontDescriptor, size: size) ?? base
}

func render(lang: String, width W: CGFloat, height H: CGFloat, safe: CGRect, to url: URL) {
    let lines = ((captions[lang] as! [String: [String]])["1-play"])!
    let isRTL = rtl.contains(lang)
    // No alpha channel: Apple rejects creative assets with one.
    let ctx = CGContext(data: nil, width: Int(W), height: Int(H), bitsPerComponent: 8, bytesPerRow: 0,
                        space: CGColorSpace(name: CGColorSpace.sRGB)!,
                        bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue)!
    NSGraphicsContext.saveGraphicsState()
    // Work top-down like the safe-area numbers.
    ctx.translateBy(x: 0, y: H); ctx.scaleBy(x: 1, y: -1)
    ctx.setFillColor(paper.cgColor); ctx.fill(CGRect(x: 0, y: 0, width: W, height: H))

    // Layout inside the safe area, with a margin: fan | gap | words (mirrored for RTL).
    let s = safe.insetBy(dx: safe.width * 0.03, dy: safe.height * 0.06)
    var cardW = s.height / fanSize(1).height
    var title = s.height * 0.27
    func texts() -> (NSAttributedString, NSAttributedString) {
        let p = NSMutableParagraphStyle(); p.alignment = isRTL ? .right : .left; p.lineBreakMode = .byWordWrapping
        p.baseWritingDirection = isRTL ? .rightToLeft : .leftToRight
        let head = NSAttributedString(string: lines[0], attributes: [.font: rounded(title, .heavy), .foregroundColor: ink, .paragraphStyle: p])
        let p2 = p.mutableCopy() as! NSMutableParagraphStyle; p2.lineHeightMultiple = 1.05
        let sub = NSAttributedString(string: lines[1], attributes: [.font: rounded(title * 0.34, .medium), .foregroundColor: muted, .paragraphStyle: p2])
        return (head, sub)
    }
    var gap: CGFloat = 0, textW: CGFloat = 0, headR = CGRect.zero, subR = CGRect.zero
    var (head, sub) = texts()
    for _ in 0..<40 {   // shrink until the words fit beside the fan in the safe area
        gap = title * 0.5
        textW = s.width - fanSize(cardW).width - gap
        (head, sub) = texts()
        headR = head.boundingRect(with: CGSize(width: textW, height: 9999), options: [.usesLineFragmentOrigin, .usesFontLeading])
        subR = sub.boundingRect(with: CGSize(width: textW * 0.92, height: 9999), options: [.usesLineFragmentOrigin, .usesFontLeading])
        let textH = headR.height + title * 0.12 + subR.height
        // The headline stays on one line (a wrapped "One rule." reads badly, and Japanese would orphan "つ。").
        let oneLine = head.boundingRect(with: CGSize(width: 99999, height: 9999), options: [.usesLineFragmentOrigin, .usesFontLeading])
        if textH <= s.height && oneLine.width <= textW && oneLine.height >= headR.height - 1 { break }
        cardW *= 0.96; title *= 0.95
    }
    let fan = fanSize(cardW)
    let textH = headR.height + title * 0.12 + subR.height
    let used = fan.width + gap + max(headR.width, subR.width)
    let x0 = s.midX - used / 2
    let fanCenter = CGPoint(x: isRTL ? x0 + used - fan.width / 2 : x0 + fan.width / 2, y: s.midY)
    drawFan(in: ctx, center: fanCenter, cardWidth: cardW)

    // Text: AppKit string drawing wants a flipped context.
    let tw = max(headR.width, subR.width)
    let tx = isRTL ? x0 : x0 + fan.width + gap
    let ty = s.midY - textH / 2
    let flipped = NSGraphicsContext(cgContext: ctx, flipped: true)
    NSGraphicsContext.current = flipped
    head.draw(with: CGRect(x: tx, y: ty, width: tw, height: headR.height), options: [.usesLineFragmentOrigin, .usesFontLeading])
    sub.draw(with: CGRect(x: tx, y: ty + headR.height + title * 0.12, width: tw, height: subR.height), options: [.usesLineFragmentOrigin, .usesFontLeading])
    NSGraphicsContext.restoreGraphicsState()

    try! FileManager.default.createDirectory(at: url.deletingLastPathComponent(), withIntermediateDirectories: true)
    let dest = CGImageDestinationCreateWithURL(url as CFURL, "public.png" as CFString, 1, nil)!
    CGImageDestinationAddImage(dest, ctx.makeImage()!, nil)
    precondition(CGImageDestinationFinalize(dest), "couldn't write \(url.path)")
}

for lang in langs {
    let dir = URL(fileURLWithPath: outDir).appendingPathComponent(lang)
    render(lang: lang, width: 3840, height: 1646, safe: CGRect(x: 1097, y: 493, width: 1646, height: 661),
           to: dir.appendingPathComponent("header-3840x1646.png"))
    render(lang: lang, width: 3840, height: 2560, safe: CGRect(x: 836, y: 765, width: 2168, height: 1030),
           to: dir.appendingPathComponent("search-3840x2560.png"))
    print("teasers \(lang)")
}
