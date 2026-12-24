"""Effective potential of the pairing field in a weakly attractive electron system.

Left: free energy density f(Delta), minus its value at Delta = 0, in units of N0 (k_B Tc)^2, from
f = Delta^2 / V0 - 4 N0 k_B T * int_0^wD ln[cosh(E / 2 k_B T) / cosh(xi / 2 k_B T)] d(xi),
E = sqrt(xi^2 + Delta^2), at three temperatures. Right: the position of its minimum against
temperature (solid) and the result of keeping only the Delta^2 and Delta^4 terms near Tc (dashed).
Cutoff wD / k_B Tc = 428 / 1.20, the values of aluminium.
Used by content/quantum-field-theory/finite-temperature-and-statistical-qft/qft-in-condensed-matter.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/finite-temperature-and-statistical-qft/pairing-effective-action.py
"""
from math import cosh, exp, log, pi, sqrt, tanh
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 310
WD = 428 / 1.20
ZETA3 = 1.2020569031595942
LX, LY, LSX, LSY = 62, 175, 88, 62       # left: origin, pixels per unit of Delta, of f
RX, RY, RSX, RSY = 420, 255, 215, 62     # right: origin, pixels per unit of T/Tc, of Delta

# Grid in xi: x = a sinh(u) puts many points near zero.
N = 1200
UM = log(WD + sqrt(WD * WD + 1))
GRID = []
for i in range(N):
    u = (i + 0.5) * UM / N
    GRID.append(((exp(u) - exp(-u)) / 2, cosh(u) * UM / N))


def lncosh(x):
    return x + log((1 + exp(-2 * x)) / 2)


INV_G = sum(w * tanh(x / 2) / x for x, w in GRID)      # 1 / (N0 V0), fixed by Tc = 1


def f(d, t):
    s = sum(w * (lncosh(sqrt(x * x + d * d) / 2 / t) - lncosh(x / 2 / t)) for x, w in GRID)
    return d * d * INV_G - 4 * t * s


def gap(t):
    def h(d):
        return sum(w * tanh(sqrt(x * x + d * d) / 2 / t) / sqrt(x * x + d * d) for x, w in GRID) - INV_G
    a, b = 1e-6, 3.0
    if h(a) < 0:
        return 0.0
    for _ in range(40):
        c = (a + b) / 2
        a, b = (c, b) if h(c) > 0 else (a, c)
    return a


C = sqrt(8 * pi ** 2 / (7 * ZETA3))
assert abs(gap(0.02) - 1.764) < 2e-3 and abs(C - 3.063) < 1e-3
assert abs(gap(0.99) / (C * 0.1) - 1) < 0.01


def it(s):
    """Symbols stay upright: some renderers misplace tspans in centred text."""
    return s


SUB = '<tspan font-size="9" dy="3">c</tspan><tspan dy="-3"> </tspan>'
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<g fill="none" stroke="{INK}"><path d="M{LX} 25V255H{LX + 2.8 * LSX:.0f}M{LX} {LY}H{LX + 2.8 * LSX:.0f}"/>',
     '<path d="' + "".join(f"M{LX + d * LSX} 255v4" for d in (0, 1, 2)) +
     "".join(f"M{LX} {LY - v * LSY}h-4" for v in (-1, 0, 1, 2)) + '"/>',
     f'<path d="M{RX} 25V{RY}H{RX + 1.12 * RSX:.0f}' + "".join(f"M{RX + t * RSX:.0f} {RY}v4" for t in (0, .5, 1)) +
     "".join(f"M{RX} {RY - d * RSY}h-4" for d in (0, 1, 2, 3)) + '"/></g>']
for t, col, dash in ((1.3, RED, "7 4"), (1.0, INK, ""), (0.5, BLUE, "2 3")):
    pts = []
    for i in range(57):
        d = i * 0.05
        y = LY - f(d, t) * LSY
        if y < 28:
            break
        pts.append(f"{LX + d * LSX:.1f},{y:.1f}")
    o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="2.5"'
             + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
d0 = gap(0.5)
o.append(f'<circle cx="{LX + d0 * LSX:.1f}" cy="{LY - f(d0, .5) * LSY:.1f}" r="4.5" fill="{BLUE}"/>')
ts = [0.02 + 0.03 * i for i in range(30)] + [0.92, 0.94, 0.96, 0.98, 0.99, 0.996, 1.0]
o.append('<polyline points="' + " ".join(f"{RX + t * RSX:.1f},{RY - gap(t) * RSY:.1f}" for t in ts) +
         f'" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
o.append('<polyline points="' + " ".join(f"{RX + t * RSX:.1f},{RY - C * sqrt(max(0, 1 - t)) * RSY:.1f}" for t in ts) +
         f'" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"/>')
o.append(f'<circle cx="{RX + .5 * RSX:.1f}" cy="{RY - d0 * RSY:.1f}" r="4.5" fill="{BLUE}"/>')
o.append('<g text-anchor="middle">')
for d in (0, 1, 2):
    o.append(f'<text x="{LX + d * LSX}" y="272">{d}</text>')
for t in (0, 0.5, 1):
    o.append(f'<text x="{RX + t * RSX:.0f}" y="272">{t:g}</text>')
KTC = f'{it("k")}<tspan font-size="9" dy="3">B</tspan><tspan dy="-3">{it("T")}</tspan>{SUB}'
o.append(f'<text x="112" y="295" text-anchor="start">pairing field Δ / {KTC}</text>')
o.append(f'<text x="482" y="295" text-anchor="start">temperature {it("T")} / {it("T")}{SUB}</text>')
o.append(f'<text transform="translate(20 200) rotate(-90)" text-anchor="start">{it("f")}(Δ) / {it("N")}<tspan font-size="9" dy="3">0</tspan><tspan dy="-3">(</tspan>{KTC})²</text>')
o.append(f'<text transform="translate(386 225) rotate(-90)" text-anchor="start">Δ at the minimum / {KTC}</text></g>')
o.append('<g text-anchor="end">')
for v in (-1, 0, 1, 2):
    o.append(f'<text x="{LX - 7}" y="{LY - v * LSY + 4}">{str(v).replace("-", "−")}</text>')
for d in (0, 1, 2, 3):
    o.append(f'<text x="{RX - 7}" y="{RY - d * RSY + 4}">{d}</text>')
o.append("</g>")
o.append(f'<text x="82" y="60" fill="{RED}">{it("T")} = 1.3 {it("T")}{SUB}</text>')
o.append(f'<text x="264" y="142">{it("T")} = {it("T")}{SUB}</text>')
o.append(f'<text x="230" y="235" fill="{BLUE}">{it("T")} = 0.5 {it("T")}{SUB}</text>')
o.append(f'<text x="{RX + 10}" y="{RY - 1.42 * RSY:.0f}" fill="{BLUE}">full minimum</text>')
o.append(f'<text x="{RX + 78}" y="70" fill="{RED}">Δ² and Δ⁴ terms only</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
