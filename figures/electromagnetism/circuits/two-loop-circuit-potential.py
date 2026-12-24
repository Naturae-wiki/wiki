"""Two batteries feeding one resistor: the circuit, and the potential along each of its two loops.

Left: the circuit with its node equation and the two loops. Right: the electric potential met
walking round each loop from the earthed node B, computed from the solved circuit; it returns to
zero, which is Kirchhoff's voltage law.
Used by content/electromagnetism/circuits/kirchhoffs-laws.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/circuits/two-loop-circuit-potential.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 700, 330
E1, E2, R1, R2, R3 = 12.0, 6.0, 2.0, 3.0, 6.0
VA = (E1 / R1 + E2 / R2) / (1 / R1 + 1 / R2 + 1 / R3)
I1, I2, I3 = (E1 - VA) / R1, (E2 - VA) / R2, VA / R3
assert abs(I1 + I2 - I3) < 1e-12

TOP, BOT = 80, 270               # rows of the upper and the lower wire
X1, XA, X2 = 60, 190, 320        # columns of the three branches
XL, XR, Y0, Y1 = 425, 685, 270, 40  # plot


def resistor(x, y, horizontal):
    w, h = (46, 18) if horizontal else (18, 46)
    return f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" fill="#fff"/>'


def battery(x, y):
    """Cell on a vertical wire, long (positive) plate on top."""
    return (f'<path d="M{x} {y - 5}V{y + 5}" stroke="#fff" stroke-width="4"/>'
            f'<path d="M{x - 15} {y - 5}h30"/><path d="M{x - 8} {y + 5}h16" stroke-width="4"/>')


def head(x, y, dx, dy, color=INK):
    """Arrowhead with its tip at (x, y), pointing along the unit vector (dx, dy)."""
    a = (x - 10 * dx + 4.5 * dy, y - 10 * dy - 4.5 * dx)
    b = (x - 10 * dx - 4.5 * dy, y - 10 * dy + 4.5 * dx)
    return f'<polygon points="{x},{y} {a[0]},{a[1]} {b[0]},{b[1]}" fill="{color}" stroke="none"/>'


def py(v):
    return Y0 - v / 14 * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<g fill="none" stroke="{INK}" stroke-width="1.8">',
       f'<path d="M{X1} {TOP}H{X2}V{BOT}H{X1}ZM{XA} {TOP}V{BOT}"/>']
mid = (TOP + BOT) / 2
out += [battery(X1, mid), battery(X2, mid), resistor(118, TOP, True), resistor(262, TOP, True),
        resistor(XA, mid, False)]
out.append(head(170, TOP, 1, 0) + head(210, TOP, -1, 0) + head(XA, 128, 0, 1))
# loops as walked: up through the battery, down through R3
out.append(f'<path d="M100 215V135H150V205" stroke="{RED}" stroke-dasharray="7 4"/>')
out.append(head(150, 215, 0, 1, RED))
out.append(f'<path d="M280 215V135H230V205" stroke="{BLUE}"/>' + head(230, 215, 0, 1, BLUE))
out.append("</g>")
out.append(f'<circle cx="{XA}" cy="{TOP}" r="4.5"/><circle cx="{XA}" cy="{BOT}" r="4.5"/>')

out.append('<g text-anchor="middle">')
for x, y, s in [(118, 62, "R₁ = 2 Ω"), (262, 62, "R₂ = 3 Ω"), (170, 104, "I₁"), (212, 104, "I₂"),
                (XA, 52, "A"), (XA, BOT + 20, "B (0 V)"), (125, 172, "loop 1"), (255, 172, "loop 2"),
                (XA, 26, "node A: I₁ + I₂ = I₃")]:
    out.append(f'<text x="{x}" y="{y}">{s}</text>')
out.append(f'<text x="{XA + 16}" y="132" >I₃</text>')
out.append(f'<text x="{X1 - 4}" y="{mid + 30}" text-anchor="end">12 V</text>')
out.append(f'<text x="{X2 + 6}" y="{mid + 30}" text-anchor="start">6 V</text>')
out.append(f'<text x="{XA + 8}" y="{mid + 73}" text-anchor="start">'
           'R₃ = 6 Ω</text>')

# --- Right: potential along each loop ---
steps = ["battery", "R₁ or R₂", "R₃"]
cols = [XL + i * (XR - XL) / 6 for i in range(7)]   # flat wire, then element, three times
out.append("</g>")
out.append(f'<g fill="none" stroke="{INK}"><path d="M{XL} {Y1}V{Y0}H{XR}"/><path d="'
           + "".join(f"M{XL} {py(v):.1f}h-5" for v in range(0, 13, 4)) + '"/>')
out.append(f'<path d="M{XL} {py(VA):.1f}H{XR}" stroke-opacity=".3"/>')
for emf, style in ((E1, f'stroke="{RED}" stroke-dasharray="7 4"'), (E2, f'stroke="{BLUE}"')):
    d = (f"M{cols[0]:.1f} {py(0):.1f}L{cols[0] + 22:.1f} {py(0):.1f}L{cols[2] - 22:.1f} {py(emf):.1f}"
         f"L{cols[2] + 22:.1f} {py(emf):.1f}L{cols[4] - 22:.1f} {py(VA):.1f}"
         f"L{cols[4] + 22:.1f} {py(VA):.1f}L{cols[6] - 22:.1f} {py(0):.1f}L{cols[6]:.1f} {py(0):.1f}")
    out.append(f'<path d="{d}" stroke-width="2.5" {style}/>')
out.append('</g><g text-anchor="middle">')
for i, s in enumerate(steps):
    out.append(f'<text x="{(cols[2 * i] + cols[2 * i + 2]) / 2:.1f}" y="{Y0 + 20}">{s}</text>')
out.append(f'<text x="{(XL + XR) / 2}" y="{Y0 + 44}">elements along the loop, from B</text>')
out.append(f'<text transform="translate({XL - 34} {(Y0 + Y1) / 2}) rotate(-90)">potential (V)</text>')
out.append(f'<text x="{cols[2]:.1f}" y="{py(E1) - 9:.1f}" fill="{RED}">loop 1</text>')
out.append(f'<text x="{cols[2]:.1f}" y="{py(E2) + 20:.1f}" fill="{BLUE}">loop 2</text>')
out.append(f'<text x="{cols[4] + 32:.1f}" y="{py(VA) - 9:.1f}">A: 8 V</text>')
out.append('</g><g text-anchor="end">')
for v in range(0, 13, 4):
    out.append(f'<text x="{XL - 9}" y="{py(v) + 4.5:.1f}">{v}</text>')
out.append("</g>\n</svg>")

if __name__ == "__main__":
    print(f"VA = {VA:g} V, I1 = {I1:g} A, I2 = {I2:g} A, I3 = {I3:g} A")
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
