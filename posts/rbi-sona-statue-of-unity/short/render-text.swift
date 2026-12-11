import AppKit
import CoreText

struct Label: Decodable {
    let file: String
    let text: String
    let size: Double
    let foreground: String
    let background: String?
    let latin: Bool
}

func color(_ hex: String) -> CGColor {
    let value = UInt32(hex.dropFirst(), radix: 16)!
    return CGColor(
        red: CGFloat((value >> 16) & 255) / 255,
        green: CGFloat((value >> 8) & 255) / 255,
        blue: CGFloat(value & 255) / 255,
        alpha: 1
    )
}

func drawLabel(_ label: Label) throws {
    let fontName = label.latin ? "AvenirNext-DemiBold" : "KohinoorDevanagari-Bold"
    let font = CTFontCreateWithName(fontName as CFString, label.size, nil)
    let attributed = NSAttributedString(string: label.text, attributes: [
        NSAttributedString.Key(kCTFontAttributeName as String): font,
        NSAttributedString.Key(kCTForegroundColorAttributeName as String): color(label.foreground)
    ])
    let line = CTLineCreateWithAttributedString(attributed)
    var ascent: CGFloat = 0
    var descent: CGFloat = 0
    let inkWidth = CTLineGetTypographicBounds(line, &ascent, &descent, nil)
    let padX: CGFloat = label.background == nil ? 16 : 38
    let padY: CGFloat = label.background == nil ? 12 : 18
    let width = Int(ceil(inkWidth + 2 * padX))
    let height = Int(ceil(ascent + descent + 2 * padY))
    let context = CGContext(data: nil, width: width, height: height, bitsPerComponent: 8,
                            bytesPerRow: width * 4, space: CGColorSpaceCreateDeviceRGB(),
                            bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
    if let fill = label.background {
        context.setFillColor(color(fill))
        let box = CGRect(x: 1, y: 1, width: width - 2, height: height - 2)
        context.addPath(CGPath(roundedRect: box, cornerWidth: 18, cornerHeight: 18, transform: nil))
        context.fillPath()
    }
    context.textMatrix = .identity
    context.textPosition = CGPoint(x: padX, y: padY + descent)
    CTLineDraw(line, context)
    let data = NSBitmapImageRep(cgImage: context.makeImage()!).representation(using: .png, properties: [:])!
    try data.write(to: URL(fileURLWithPath: label.file))
}

let request = try Data(contentsOf: URL(fileURLWithPath: CommandLine.arguments[1]))
for label in try JSONDecoder().decode([Label].self, from: request) {
    try drawLabel(label)
}
