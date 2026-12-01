// url=https://www.figma.com/design/KvZojcUkOfHSSBIixVHjbg?node-id=7-890
// source=https://github.com/mnoritake-figma/mnoritake-ds/blob/codex/swift-code-connect-verification/swift/Sources/PulseDS/PulseText.swift
// component=PulseText
import figma from "figma"

const text = figma.selectedInstance.getString("Text")
// Escape backslashes first: this also prevents accidental Swift interpolation.
const literal = '"' + text
  .replace(/\\/g, "\\\\")
  .replace(/"/g, '\\"')
  .replace(/[\u0000-\u001f\u007f]/g, c => "\\u{" + c.charCodeAt(0).toString(16) + "}") + '"'

export default {
  id: "PulseText",
  imports: ["import PulseDS"],
  example: figma.code`PulseText(${literal})`,
  metadata: { nestable: true },
}
