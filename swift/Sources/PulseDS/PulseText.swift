import SwiftUI

/// Minimal Code Connect routing fixture, not a complete PULSE typography port.
/// Inherits typography and foreground style from the containing SwiftUI view.
public struct PulseText: View {
    public let text: String

    public init(_ text: String) {
        self.text = text
    }

    public var body: some View {
        Text(verbatim: text)
    }
}
