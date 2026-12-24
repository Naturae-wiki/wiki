"""Renormalization-group flow of the Ising model under decimation.

Left: exact recursion of the chain, K' = (1/2) ln cosh 2K, with the staircase that starts at K = 2.
It lies below the diagonal, so every coupling flows to K = 0.
Right: approximate recursion of the square lattice for the nearest-neighbour coupling K and the
diagonal coupling L, K' = 2 K^2 + L and L' = K^2 (small-coupling expansion to second order). Shown are
the critical line, found by bisection, and the successive points of four starting couplings.
Used by content/statistical-mechanics/critical-phenomena/renormalization-group-and-universality.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/critical-phenomena/renormalization-flow.py
"""
from math import cosh, hypot, log
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 320
Y0, Y1 = 262, 24
A, B = 50, 340              # left edges of the two plots
WA, WB = 226, 326           # their widths
KM, LM = .56, .28           # range of the right plot


def chain(K):
    return .5 * log(cosh(2 * K))


def step(K, L):
    return 2 * K * K + L, K * K


def orders(K, L):
    """True if the flow runs to strong coupling."""
    while 1e-6 < K < 5:
        K, L = step(K, L)
    return K >= 5


def critical(L):
    lo, hi = 0.0, 1.0
    for _ in range(45):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if orders(mid, L) else (mid, hi)
    return (lo + hi) / 2


def xa(K): return A + K / 2.2 * WA
def ya(K): return Y0 - K / 2.2 * (Y0 - Y1)
def xb(K): return B + K / KM * WB
def yb(L): return Y0 - L / LM * (Y0 - Y1)


def line(pts, color, dash="", width=2.0):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def arrows(pts, color):
    """Segments joining successive points, each with an arrowhead at its middle if long enough."""
    d = ""
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        r = hypot(x2 - x1, y2 - y1)
        d += f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}"
        if r > 16:
            u, v, x, y = (x2 - x1) / r, (y2 - y1) / r, x1 + .58 * (x2 - x1), y1 + .58 * (y2 - y1)
            d += f"M{x - 6 * u + 3.5 * v:.1f} {y - 6 * v - 3.5 * u:.1f}L{x:.1f} {y:.1f}L{x - 6 * u - 3.5 * v:.1f} {y - 6 * v + 3.5 * u:.1f}"
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.2"/>'


def mark(kind, x, y, color):
    if kind == "square":
        return f'<rect x="{x - 3.2:.1f}" y="{y - 3.2:.1f}" width="6.4" height="6.4" fill="{color}"/>'
    if kind == "triangle":
        return f'<path d="M{x:.1f} {y - 4.5:.1f}l4.2 7.4h-8.4z" fill="{color}"/>'
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
path = f"M{A} {Y1}V{Y0}h{WA}M{B} {Y1}V{Y0}h{WB}"
path += "".join(f"M{xa(k):.1f} {Y0}v5M{A} {ya(k):.1f}h-5" for k in (0, 1, 2))
path += "".join(f"M{xb(k / 10):.1f} {Y0}v5" for k in range(6)) + "".join(f"M{B} {yb(k / 10):.1f}h-5" for k in range(3))
out.append(f'<path d="{path}" fill="none" stroke="{INK}"/>')

# --- Chain ---
out.append(line([(xa(0), ya(0)), (xa(2.2), ya(2.2))], INK, "5 3", 1))
out.append(line([(xa(k / 20), ya(chain(k / 20))) for k in range(45)], BLUE))
K, stairs = 2.0, [(xa(2), Y0)]
for _ in range(7):
    K2 = chain(K)
    stairs += [(xa(K), ya(K2)), (xa(K2), ya(K2))]
    print(f"chain: K = {K:.4f} -> {K2:.4f}")
    K = K2
out.append(line(stairs, RED, "", 1.1))

# --- Square lattice ---
crit = [(critical(LM * i / 28), LM * i / 28) for i in range(29)]
print(f"critical coupling at L = 0: {crit[0][0]:.4f}")
out.append(line([(xb(k), yb(l)) for k, l in crit], INK, "7 4", 1.6))
STARTS = [(.36, 0, BLUE, "square", 8), (.42, 0, RED, "triangle", 5),
          (critical(0), 0, GREEN, "circle", 7), (critical(.26), .26, GREEN, "circle", 7)]
for K, L, color, kind, n in STARTS:
    pts = [(K, L)]
    for _ in range(n):
        pts.append(step(*pts[-1]))
    pts = [(xb(k), yb(l)) for k, l in pts if k < KM and l < LM]
    out.append(arrows(pts, color))
    out += [mark(kind, x, y, color) for x, y in pts]
out.append(f'<circle cx="{xb(1 / 3):.1f}" cy="{yb(1 / 9):.1f}" r="7" fill="none" stroke="{INK}" stroke-width="2"/>')

for x, y, s, c in ((xa(.95), ya(1.75), "K′ = K", INK), (xa(1.28), ya(.42), "decimation", BLUE),
                   (xb(.05), yb(.075), "disorder", BLUE), (xb(.47), yb(.05), "order", RED),
                   (xb(.275), yb(.235), "critical line", INK), (xb(.405), yb(.09), "fixed point", INK)):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{c}">{s}</text>')
out.append('<g text-anchor="middle">')
out += [f'<text x="{xa(k):.1f}" y="{Y0 + 18}">{k}</text>' for k in (0, 1, 2)]
out += [f'<text x="{xb(k / 10):.1f}" y="{Y0 + 18}">{k / 10:g}</text>' for k in range(6)]
out.append(f'<text x="{A + WA / 2}" y="{Y0 + 42}">coupling K of the chain</text>')
out.append(f'<text x="{B + WB / 2}" y="{Y0 + 42}">nearest-neighbour coupling K</text>')
out.append(f'<text transform="translate(18 {(Y0 + Y1) / 2}) rotate(-90)">new coupling K′</text>')
out.append(f'<text transform="translate(302 {(Y0 + Y1) / 2}) rotate(-90)">diagonal coupling L</text></g>')
out.append('<g text-anchor="end">')
out += [f'<text x="{A - 8}" y="{ya(k) + 4:.1f}">{k}</text>' for k in (0, 1, 2)]
out += [f'<text x="{B - 8}" y="{yb(k / 10) + 4:.1f}">{k / 10:g}</text>' for k in range(3)]
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
