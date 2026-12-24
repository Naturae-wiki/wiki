"""How much an embolus cuts flow, in the Poiseuille model of laminar flow in a rigid tube.

Left: flow through one vessel at a fixed pressure difference, as a fraction of normal, against the
radius left open by the embolus (as a fraction of the normal radius). Two cases: the embolus
narrows a short stretch, one tenth of the segment's length, or the whole segment. Resistances in
series add, and each stretch has resistance proportional to length / radius^4.
Right: resistance of a bed of identical parallel vessels when a fraction f of them is blocked
completely: it rises as 1 / (1 - f) (idealised; real lungs recruit and widen open vessels).
Used by content/pathology/haemodynamic-disorders/embolism.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/pathology/haemodynamic-disorders/embolus-flow-resistance.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 350
Y0, Y1 = 290, 70           # pixel rows of the bottom and top of both plots
LX0, LX1 = 70, 310         # left plot columns
RX0, RX1 = 420, 660        # right plot columns
R_MAX = 5.0                # right plot: resistance ratio up to R_MAX
F_MAX = 0.8                # right plot: blocked fraction up to F_MAX


def flow_fraction(s, phi):
    """Q / Q0 when a fraction phi of the length is narrowed to radius s * r0."""
    return 1.0 / ((1.0 - phi) + phi * s ** -4)


def lx(s):
    return round(LX0 + s * (LX1 - LX0))


def ly(q):
    return round(Y0 - q * (Y0 - Y1))


def rx(f):
    return round(RX0 + f / F_MAX * (RX1 - RX0))


def ry(r):
    return round(Y0 - (r - 1.0) / (R_MAX - 1.0) * (Y0 - Y1))


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


CASES = [(0.1, RED, "", "circle", "short embolus, 1/10 of length"),
         (1.0, BLUE, "7 4", "square", "whole length narrowed")]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']

# axes and ticks
out.append(f'<path d="M{LX0} {Y1}V{Y0}H{LX1}M{RX0} {Y1}V{Y0}H{RX1}"/>')
ticks = "".join(f"M{lx(i / 5)} {Y0}v4" for i in range(6))
ticks += "".join(f"M{LX0} {ly(i / 5)}h-4" for i in range(6))
ticks += "".join(f"M{rx(i / 5)} {Y0}v4" for i in range(5))
ticks += "".join(f"M{RX0} {ry(r)}h-4" for r in range(1, 6))
out.append(f'<path d="{ticks}"/>')

# left curves
for phi, col, dash, _, _ in CASES:
    pts = " ".join(f"{lx(s)},{ly(flow_fraction(s, phi))}"
                   for s in (0.05 + i * 0.95 / 95 for i in range(96)))
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" stroke="{col}" stroke-width="2"{style}/>')
# guide at s = 0.5
out.append(f'<path d="M{lx(0.5)} {Y0}V{ly(0.45)}" stroke-dasharray="2 3"/>')

# right curve
pts = " ".join(f"{rx(f)},{ry(1 / (1 - f))}" for f in (i * F_MAX / 80 for i in range(81)))
out.append(f'<polyline points="{pts}" stroke="{GREEN}" stroke-width="2"/>')
out.append("</g>")

# markers
for phi, col, _, kind, _ in CASES:
    x, y = lx(0.5), ly(flow_fraction(0.5, phi))
    if kind == "circle":
        out.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{col}"/>')
    else:
        out.append(f'<rect x="{x - 4}" y="{y - 4}" width="9" height="9" fill="{col}"/>')
for f in (0.5, 0.75):
    out.append(f'<polygon points="{rx(f)},{ry(1 / (1 - f)) - 6} {rx(f) - 6},{ry(1 / (1 - f)) + 4} '
               f'{rx(f) + 6},{ry(1 / (1 - f)) + 4}" fill="{GREEN}"/>')

# text
out.append('<g text-anchor="middle">')
for i in range(6):
    out.append(f'<text x="{lx(i / 5)}" y="{Y0 + 17}">{i / 5:.1f}</text>')
for i in range(5):
    out.append(f'<text x="{rx(i / 5)}" y="{Y0 + 17}">{i / 5:.1f}</text>')
out.append(f'<text x="{(LX0 + LX1) // 2}" y="{Y0 + 40}">open radius / normal radius, '
           'r / r₀</text>')
out.append(f'<text x="{(RX0 + RX1) // 2}" y="{Y0 + 40}">fraction of parallel vessels blocked, '
           'f</text>')
out.append(f'<text transform="translate(22 {(Y0 + Y1) // 2}) rotate(-90)">'
           'flow / normal flow, Q / Q₀</text>')
out.append(f'<text transform="translate(376 {(Y0 + Y1) // 2}) rotate(-90)">'
           'bed resistance / normal, R / R₀</text>')
out.append('</g><g text-anchor="end">')
for i in range(6):
    out.append(f'<text x="{LX0 - 7}" y="{ly(i / 5) + 4}">{i / 5:.1f}</text>')
for r in range(1, 6):
    out.append(f'<text x="{RX0 - 7}" y="{ry(r) + 4}">{r}</text>')
out.append('</g>')
# legends and labels
for k, (phi, col, dash, kind, label) in enumerate(CASES):
    y = 16 + 20 * k
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M86 {y}h26" stroke="{col}" stroke-width="2"{style}/>')
    out.append(f'<text x="118" y="{y + 4}">{label}</text>')
q1 = flow_fraction(0.5, 0.1)
out.append(f'<text x="{lx(0.5) + 10}" y="{ly(q1) + 4}" fill="{RED}">{q1:.2f}</text>')
q2 = flow_fraction(0.5, 1.0)
out.append(f'<text x="{lx(0.5) - 10}" y="{ly(q2) - 4}" text-anchor="end" fill="{BLUE}">{q2:.4f}</text>')
for f in (0.5, 0.75):
    out.append(f'<text x="{rx(f) - 10}" y="{ry(1 / (1 - f)) + 2}" text-anchor="end" '
               f'fill="{GREEN}">×{1 / (1 - f):g}</text>')
out.append(f'<text x="{RX0 + 12}" y="84">{it("R")} / {it("R")}₀ = 1 / (1 − {it("f")})</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
