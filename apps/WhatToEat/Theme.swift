import SwiftUI

// VOICE: a quick, cheerful kitchen tool — one decision, one tap.
// IDEA: the order ticket (点菜小票) a waiter tears off the pad.
// COLOUR: chili red field, white paper, mustard button. Light and dark.

extension Color {
    init(hex: UInt32, opacity: Double = 1) {
        self.init(.sRGB,
                  red: Double((hex >> 16) & 0xff) / 255,
                  green: Double((hex >> 8) & 0xff) / 255,
                  blue: Double(hex & 0xff) / 255,
                  opacity: opacity)
    }
}

struct Theme {
    let dark: Bool
    init(_ scheme: ColorScheme) { dark = scheme == .dark }

    var bg: Color { dark ? Color(hex: 0x2a0e0b) : Color(hex: 0xc62a1f) }
    var bg2: Color { dark ? Color(hex: 0x1c0907) : Color(hex: 0xa92018) }
    var dim: Color { dark ? Color(hex: 0xd9b3ad) : Color(hex: 0xffd9d3) }
    var paper: Color { dark ? Color(hex: 0xf1ebe2) : Color(hex: 0xfffdf8) }
    var line: Color { Color.white.opacity(dark ? 0.28 : 0.45) }

    static let on = Color.white
    static let ink = Color(hex: 0x1f1813)
    static let mute = Color(hex: 0x7a6d62)
    static let mus = Color(hex: 0xffc93c)
    static let mus2 = Color(hex: 0xf2b400)
    static let rule = Color(hex: 0xd8cfc4)
    static let tagBg = Color(hex: 0xf3ece2)
    static let hotBg = Color(hex: 0xffe1dc)
    static let hotInk = Color(hex: 0xb3241b)
}

/// Paper ticket with scalloped top and bottom edges.
struct TicketShape: Shape {
    var radius: CGFloat = 6
    var step: CGFloat = 16

    func path(in rect: CGRect) -> Path {
        var p = Path()
        let n = max(1, Int(rect.width / step))
        let s = rect.width / CGFloat(n)
        p.move(to: CGPoint(x: rect.minX, y: rect.minY))
        for i in 0..<n {
            let cx = rect.minX + s * (CGFloat(i) + 0.5)
            p.addLine(to: CGPoint(x: cx - radius, y: rect.minY))
            p.addRelativeArc(center: CGPoint(x: cx, y: rect.minY), radius: radius,
                             startAngle: .degrees(180), delta: .degrees(-180))
        }
        p.addLine(to: CGPoint(x: rect.maxX, y: rect.minY))
        p.addLine(to: CGPoint(x: rect.maxX, y: rect.maxY))
        for i in (0..<n).reversed() {
            let cx = rect.minX + s * (CGFloat(i) + 0.5)
            p.addLine(to: CGPoint(x: cx + radius, y: rect.maxY))
            p.addRelativeArc(center: CGPoint(x: cx, y: rect.maxY), radius: radius,
                             startAngle: .degrees(0), delta: .degrees(-180))
        }
        p.addLine(to: CGPoint(x: rect.minX, y: rect.maxY))
        p.closeSubpath()
        return p
    }
}

struct DashedRule: View {
    var color: Color = Theme.rule
    var body: some View {
        GeometryReader { g in
            Path { p in
                p.move(to: CGPoint(x: 0, y: 1))
                p.addLine(to: CGPoint(x: g.size.width, y: 1))
            }
            .stroke(color, style: StrokeStyle(lineWidth: 2, dash: [5, 4]))
        }
        .frame(height: 2)
    }
}

/// Wraps children onto new lines, like CSS flex-wrap.
struct FlowLayout: Layout {
    var spacing: CGFloat = 7

    func sizeThatFits(proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) -> CGSize {
        let maxW = proposal.width ?? .infinity
        var x: CGFloat = 0, y: CGFloat = 0, rowH: CGFloat = 0, widest: CGFloat = 0
        for v in subviews {
            let sz = v.sizeThatFits(.unspecified)
            if x > 0 && x + sz.width > maxW { y += rowH + spacing; x = 0; rowH = 0 }
            x += sz.width
            widest = max(widest, x)
            x += spacing
            rowH = max(rowH, sz.height)
        }
        return CGSize(width: proposal.width ?? widest, height: y + rowH)
    }

    func placeSubviews(in bounds: CGRect, proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) {
        var x = bounds.minX, y = bounds.minY, rowH: CGFloat = 0
        for v in subviews {
            let sz = v.sizeThatFits(.unspecified)
            if x > bounds.minX && x + sz.width > bounds.maxX { y += rowH + spacing; x = bounds.minX; rowH = 0 }
            v.place(at: CGPoint(x: x, y: y), proposal: ProposedViewSize(sz))
            x += sz.width + spacing
            rowH = max(rowH, sz.height)
        }
    }
}

struct Opt: Identifiable, Hashable {
    let id: String
    let label: String
}

/// Pill-shaped segmented control (language, dine-in/delivery).
struct Seg: View {
    @Environment(\.colorScheme) private var scheme
    let options: [Opt]
    let selected: String
    let onSelect: (String) -> Void

    var body: some View {
        HStack(spacing: 2) {
            ForEach(options) { o in
                let on = o.id == selected
                Button { onSelect(o.id) } label: {
                    Text(o.label)
                        .font(.system(size: 14, weight: .bold))
                        .padding(.horizontal, 12)
                        .frame(minHeight: 34)
                        .foregroundStyle(on ? Theme.ink : Theme.on)
                        .background(Capsule().fill(on ? Theme.mus : Color.clear))
                        .contentShape(Capsule())
                }
                .buttonStyle(.plain)
                .accessibilityAddTraits(on ? .isSelected : [])
            }
        }
        .padding(3)
        .overlay(Capsule().stroke(Theme(scheme).line, lineWidth: 1.5))
    }
}

struct Chip: View {
    @Environment(\.colorScheme) private var scheme
    let label: String
    let on: Bool
    let action: () -> Void

    var body: some View {
        Button(action: action) {
            Text(label)
                .font(.system(size: 15, weight: .bold))
                .lineLimit(1)
                .padding(.horizontal, 13)
                .frame(minHeight: 40)
                .foregroundStyle(on ? Theme.ink : Theme.on)
                .background(Capsule().fill(on ? Theme.mus : Color.clear))
                .overlay(Capsule().stroke(on ? Theme.mus : Theme(scheme).line, lineWidth: 1.5))
                .contentShape(Capsule())
        }
        .buttonStyle(.plain)
        .accessibilityAddTraits(on ? .isSelected : [])
    }
}

/// Outlined button on the red field.
struct LineButton: View {
    @Environment(\.colorScheme) private var scheme
    @Environment(\.isEnabled) private var enabled
    let label: String
    var size: CGFloat = 14
    var minHeight: CGFloat = 40
    var radius: CGFloat = 10
    let action: () -> Void

    var body: some View {
        Button(action: action) {
            Text(label)
                .font(.system(size: size, weight: .bold))
                .padding(.horizontal, 12)
                .frame(minHeight: minHeight)
                .frame(maxWidth: size > 16 ? .infinity : nil)
                .foregroundStyle(Theme.on)
                .overlay(RoundedRectangle(cornerRadius: radius).stroke(Theme(scheme).line, lineWidth: size > 16 ? 2 : 1.5))
                .contentShape(RoundedRectangle(cornerRadius: radius))
                .opacity(enabled ? 1 : 0.45)
        }
        .buttonStyle(.plain)
    }
}

/// The mustard "Pick" button, pressed down like a real key.
struct MustardButtonStyle: ButtonStyle {
    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .font(.system(size: 19, weight: .black))
            .foregroundStyle(Theme.ink)
            .frame(maxWidth: .infinity, minHeight: 58)
            .offset(y: configuration.isPressed ? 3 : 0)
            .background(
                ZStack {
                    RoundedRectangle(cornerRadius: 14).fill(Theme.mus2)
                        .offset(y: configuration.isPressed ? 1 : 4)
                    RoundedRectangle(cornerRadius: 14).fill(Theme.mus)
                        .offset(y: configuration.isPressed ? 3 : 0)
                }
            )
            .contentShape(RoundedRectangle(cornerRadius: 14))
    }
}
