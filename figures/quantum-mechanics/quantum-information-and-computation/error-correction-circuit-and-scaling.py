"""Left: circuit of the three-qubit code: encoding, one bit flip, and measurement of the two
parities with two extra qubits. Right: logical error per cycle of the surface-code memories of
distance 3, 5 and 7 reported in arXiv:2408.13687 (neural-network decoder), and the exponential
law with suppression factor 2.14 fixed to the distance-7 point and extended.
Used by content/quantum-mechanics/quantum-information-and-computation/quantum-error-correction.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/quantum-information-and-computation/error-correction-circuit-and-scaling.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 700, 300
DATA = [(3, 6.50e-3), (5, 3.03e-3), (7, 1.43e-3)]
LAMBDA = 2.14

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" {extra}>{s}</text>')


def cnot(x, yc, yt, color=INK):
    """Controlled NOT: dot on the control wire yc, circled cross on the target wire yt."""
    end = yt + 8 if yt > yc else yt - 8
    out.append(f'<path d="M{x} {yc}V{end}M{x - 8} {yt}h16" stroke="{color}" fill="none"/>'
               f'<circle cx="{x}" cy="{yc}" r="4" fill="{color}"/>'
               f'<circle cx="{x}" cy="{yt}" r="8" stroke="{color}" fill="none"/>')


# --- Left: circuit ---
ROWS = [62, 102, 142, 196, 236]
for y, name in zip(ROWS, ["|ψ&gt;", "|0&gt;", "|0&gt;", "|0&gt;", "|0&gt;"]):
    text(38, y + 4, name, 'text-anchor="end"')
    out.append(f'<path d="M44 {y}H{352 if y < 190 else 316}" stroke="{INK}"/>')
cnot(72, ROWS[0], ROWS[1])
cnot(96, ROWS[0], ROWS[2])
out.append(f'<rect x="133" y="{ROWS[1] - 13}" width="26" height="26" fill="white" stroke="{RED}" '
           f'stroke-width="2"/>')
text(146, ROWS[1] + 5, "X", f'text-anchor="middle" fill="{RED}" font-weight="bold"')
cnot(196, ROWS[0], ROWS[3], BLUE)
cnot(220, ROWS[1], ROWS[3], BLUE)
cnot(256, ROWS[1], ROWS[4], GREEN)
cnot(280, ROWS[2], ROWS[4], GREEN)
for y, name, color in ((ROWS[3], "−1", BLUE), (ROWS[4], "−1", GREEN)):
    out.append(f'<rect x="304" y="{y - 12}" width="30" height="24" fill="white" stroke="{INK}"/>'
               f'<path d="M310 {y + 6}a9 9 0 0 1 18 0M319 {y + 6}l6 -13" stroke="{INK}" fill="none"/>')
    text(341, y + 5, name, f'fill="{color}" font-weight="bold"')
for x, s in ((84, "encode"), (146, "error"), (238, "measure parities")):
    text(x, 30, s, 'text-anchor="middle" font-weight="bold"')
out.append(f'<path d="M116 38V250M176 38V250" stroke="{INK}" stroke-dasharray="3 4"/>')

# --- Right: logical error against distance ---
X0, X1, YB, YT = 436, 684, 250, 30


def px(d):
    return X0 + (d - 2) / 27 * (X1 - X0)


def py(e):
    return YB - (log10(e) + 6.4) / 4.6 * (YB - YT)


ticks = "".join(f"M{px(d):.1f} {YB}v4" for d in range(3, 29, 4))
ticks += "".join(f"M{X0} {py(10.0 ** -k):.1f}h-4" for k in range(2, 7))
out.append(f'<path d="M{X0} {YT}V{YB}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
for d in range(3, 29, 4):
    text(px(d), YB + 17, d, 'text-anchor="middle"')
for k in range(2, 7):
    text(X0 - 7, py(10.0 ** -k) + 4,
         '10⁻' + "⁰¹²³⁴⁵⁶"[k], 'text-anchor="end"')
text((X0 + X1) / 2, YB + 38, "code distance d", 'text-anchor="middle"')
text(0, 0, "logical error per cycle", f'transform="translate(388 {(YB + YT) / 2:.0f}) rotate(-90)" text-anchor="middle"')


def law(d):
    return 1.43e-3 / LAMBDA ** ((d - 7) / 2)


out.append(f'<path d="M{px(7):.1f} {py(law(7)):.1f}L{px(28):.1f} {py(law(28)):.1f}" stroke="{RED}" '
           f'stroke-width="2" stroke-dasharray="6 4"/>')
for d, e in DATA:
    out.append(f'<circle cx="{px(d):.1f}" cy="{py(e):.1f}" r="4.5" fill="{BLUE}"/>')
text(px(8), py(4e-3), "measured, 2024", f'fill="{BLUE}"')
text(px(15), py(2.2e-4), "extrapolation,", f'fill="{RED}"')
text(px(15), py(2.2e-4) + 15, "÷ 2.14 when d → d + 2", f'fill="{RED}"')
out.append(f'<path d="M{X0} {py(1e-6):.1f}H{px(27):.1f}V{YB}" stroke="{INK}" stroke-dasharray="2 3" fill="none"/>')
out.append(f'<rect x="{px(27) - 4:.1f}" y="{py(law(27)) - 4:.1f}" width="8" height="8" fill="white" stroke="{RED}" stroke-width="2"/>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
