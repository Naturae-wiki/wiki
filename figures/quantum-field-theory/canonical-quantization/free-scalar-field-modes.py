"""Modes of the free Klein-Gordon field, in natural units and in units of the mass m.

Left: the frequency of each plane-wave mode, omega = sqrt(p^2 + m^2), against its momentum along
one direction, with the massless case omega = |p| for comparison. Right: each mode is a quantum
harmonic oscillator, so its energies above the vacuum are n * omega (n = 0, 1, 2, ...), shown
for the three modes marked on the left.
Used by content/quantum-field-theory/canonical-quantization/free-scalar-field.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/canonical-quantization/free-scalar-field-modes.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 300
Y0, Y1 = 250, 28            # pixel rows of the bottom and the top of both plots
P_MAX, W_MAX = 3.0, 3.6     # left plot: momentum from -P_MAX to P_MAX, frequency up to W_MAX
E_MAX = 6.4                 # right plot: energies up to E_MAX
X_LADDER = (458, 535, 612)  # right plot: pixel column of each ladder
# Three modes: momentum, colour, marker and dash pattern (colour is never the only cue).
MODES = [(0.0, RED, "circle", ""), (1.5, BLUE, "square", "7 4"), (2.5, GREEN, "triangle", "2 4")]


def omega(p, m=1.0):
    """Frequency of the mode with momentum p for a field of mass m."""
    return sqrt(p * p + m * m)


def px(p):
    """Left plot: momentum -> pixel column."""
    return 52 + (p + P_MAX) / (2 * P_MAX) * 268


def py(w):
    """Left plot: frequency -> pixel row."""
    return Y0 - w / W_MAX * (Y0 - Y1)


def ey(e):
    """Right plot: energy -> pixel row."""
    return Y0 - e / E_MAX * (Y0 - Y1)


def levels(p):
    """Number of quanta n for which n * omega(p) fits in the right plot."""
    return range(int(E_MAX / omega(p)) + 1)


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def marker(kind, x, y, color):
    if kind == "circle":
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{color}"/>'
    if kind == "square":
        return f'<rect x="{x - 4.5:.1f}" y="{y - 4.5:.1f}" width="9" height="9" fill="{color}"/>'
    pts = f"{x:.1f},{y - 6:.1f} {x - 5.5:.1f},{y + 4:.1f} {x + 5.5:.1f},{y + 4:.1f}"
    return f'<polygon points="{pts}" fill="{color}"/>'


def span(x, ya, yb, color):
    """Vertical line with an arrowhead at each end, from pixel row ya down to yb."""
    return (f'<path d="M{x:.1f} {ya:.1f}V{yb:.1f}M{x - 3:.1f} {ya + 6:.1f}L{x:.1f} {ya:.1f}'
            f'l3 6M{x - 3:.1f} {yb - 6:.1f}L{x:.1f} {yb:.1f}l3 -6" stroke="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">',
       f'<g fill="none" stroke="{INK}">']

# --- Left plot: dispersion relation ---
out.append(f'<path d="M{px(-P_MAX):.1f} {Y1}V{Y0}H{px(P_MAX):.1f}"/>')
ticks = "".join(f"M{px(p):.1f} {Y0}v4" for p in range(-3, 4))
ticks += "".join(f"M{px(-P_MAX):.1f} {py(w):.1f}h-4" for w in range(4))
out.append(f'<path d="{ticks}"/>')
dash = f"M{px(-3):.1f} {py(3):.1f}L{px(0):.1f} {py(0):.1f}L{px(3):.1f} {py(3):.1f}"
out.append(f'<path d="{dash}M120 46h26" stroke-dasharray="5 3"/>')
curve = " ".join(f"{px(p):.1f},{py(omega(p)):.1f}" for p in (i / 10 - 3 for i in range(61)))
out.append(f'<polyline points="{curve}" stroke-width="2"/>')
out.append('<path d="M120 66h26" stroke-width="2"/>')
out.append(span(px(0), py(1) + 6, py(0), RED))

# --- Right plot: ladders of the three modes ---
out.append(f'<path d="M400 {Y1}V{Y0}' + "".join(f"M400 {ey(e):.1f}h-4" for e in range(7)) + '"/>')
for xc, (p, color, kind, dashes) in zip(X_LADDER, MODES):
    rungs = "".join(f"M{xc - 20} {ey(n * omega(p)):.1f}h40" for n in levels(p))
    style = f' stroke-dasharray="{dashes}"' if dashes else ""
    out.append(f'<path d="{rungs}" stroke="{color}" stroke-width="2"{style}/>')
    out.append(span(xc - 28, ey(omega(p)), ey(0), color))
out.append("</g>")

# The same marker on the curve and on top of the ladder of that mode.
for xc, (p, color, kind, _) in zip(X_LADDER, MODES):
    out.append(marker(kind, px(p), py(omega(p)), color))
    out.append(marker(kind, xc, ey(levels(p)[-1] * omega(p)) - 13, color))

# --- Text ---
out.append('<g text-anchor="middle">')
for p in range(-3, 4):
    out.append(f'<text x="{px(p):.1f}" y="{Y0 + 17}">{str(p).replace("-", "−")}</text>')
out.append(f'<text x="{px(0):.1f}" y="{Y0 + 38}">momentum {it("p")} / {it("m")}</text>')
out.append(f'<text transform="translate(14 {(Y0 + Y1) / 2:.0f}) rotate(-90)">'
           f'mode frequency {it("ω")} / {it("m")}</text>')
out.append(f'<text transform="translate(366 {(Y0 + Y1) / 2:.0f}) rotate(-90)">'
           f'energy above the vacuum, {it("E")} / {it("m")}</text>')
for xc, (p, *_) in zip(X_LADDER, MODES):
    label = f'{it("p")} = 0' if p == 0 else f'{it("p")} = {p:g} {it("m")}'
    out.append(f'<text x="{xc}" y="{Y0 + 17}">{label}</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
out.append(f'<text x="{W - 8}" y="12">number of quanta {it("n")} beside each level</text>')
for w in range(4):
    out.append(f'<text x="{px(-P_MAX) - 7:.1f}" y="{py(w) + 4:.1f}">{w}</text>')
for e in range(7):
    out.append(f'<text x="389" y="{ey(e) + 4:.1f}">{e}</text>')
out.append("</g>")
out.append(f'<text x="152" y="50">massless: {it("ω")} = |{it("p")}|</text>')
out.append(f'<text x="152" y="70">{it("ω")} = √({it("p")}² + {it("m")}²)</text>')
out.append(f'<text x="{px(0) + 7:.1f}" y="{py(0.45):.1f}" fill="{RED}">{it("m")}</text>')
out.append(f'<text x="{X_LADDER[0] - 34}" y="{ey(0.5) + 4:.1f}" fill="{RED}" text-anchor="end">'
           f'{it("ω")}</text>')
out.append('<g font-size="10">')
for xc, (p, *_) in zip(X_LADDER, MODES):
    for n in levels(p):
        out.append(f'<text x="{xc + 25}" y="{ey(n * omega(p)) + 3.5:.1f}">{n}</text>')
out.append("</g>")
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
