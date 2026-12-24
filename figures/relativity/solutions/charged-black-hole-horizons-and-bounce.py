"""The charged black hole: horizons and the bounce of a neutral body. Lengths in units of r_s.

Left: A(r) = 1 - r_s/r + r_Q^2/r^2 for r_Q/r_s = 0, 0.4, 0.5 and 0.6; horizons are the zeros.
Right: radius against proper time of a neutral body falling from rest at infinity, for r_Q = 0.4 r_s
and for no charge, from (dr/dtau)^2 = c^2 (r_s/r - r_Q^2/r^2), integrated in closed form.
Used by content/relativity/solutions/reissner-nordstrom-solution.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/solutions/charged-black-hole-horizons-and-bounce.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 350
Q = 0.4
D = sqrt(1 - 4 * Q * Q)
RP, RM, RT = (1 + D) / 2, (1 - D) / 2, Q * Q


def lx(r):
    return 50 + r / 2.5 * 260


def ly(a):
    return 160 - a * 125


def rx(t):
    return 400 + (t + 1.6) / 3.2 * 215


def ry(r):
    return 300 - r / 1.8 * 260


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}"{extra}>{s}</text>'


def poly(pts, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" '
            f'stroke="{color}" stroke-width="2"{d}/>')


def tau(r):
    """Proper time (units r_s/c) between radius r and the turning point."""
    y = max(r - Q * Q, 0)
    return 2 / 3 * y ** 1.5 + 2 * Q * Q * sqrt(y)


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left: A(r) ---
o.append(f'<path d="M50 30V300H315M50 {ly(0):.0f}H315" fill="none" stroke="{INK}"/>')
for a in (-1, 0, 1):
    o.append(text(44, ly(a) + 4, str(a).replace("-", "−"), ' text-anchor="end"'))
for r in (0.5, 1, 1.5, 2, 2.5):
    o.append(f'<path d="M{lx(r):.0f} 300v4" stroke="{INK}"/>' + text(lx(r), 318, f"{r:g}", ' text-anchor="middle"'))
for q, col, dash in ((0, INK, "2 3"), (Q, RED, ""), (0.5, BLUE, "8 4"), (0.6, GREEN, "8 3 2 3")):
    pts = [(r, 1 - 1 / r + q * q / r ** 2) for r in (0.03 + 0.01 * i * (1 + i / 60) for i in range(101))]
    o.append(poly([(lx(r), ly(a)) for r, a in pts if -1.1 <= a <= 1.02 and r <= 2.5], col, dash))
for r, s in ((RM, "r₋"), (RP, "r₊")):
    o.append(f'<circle cx="{lx(r):.1f}" cy="{ly(0):.1f}" r="4" fill="{RED}"/>')
o.append(text(lx(RM) - 9, ly(0) + 17, "r₋", f' fill="{RED}" text-anchor="end"'))
o.append(text(lx(0.65), ly(0) + 14, "r₊", f' fill="{RED}" text-anchor="end"'))
for i, (s, col, dash) in enumerate((("0", INK, "2 3"), ("0.4", RED, ""), ("0.5", BLUE, "8 4"), ("0.6", GREEN, "8 3 2 3"))):
    y = 218 + 19 * i
    o.append(poly([(205, y - 4), (240, y - 4)], col, dash) + text(248, y, s))
o.append(text(205, 199, f'{it("r")}<tspan font-size="10" dy="3">Q</tspan><tspan dy="-3"> / </tspan>{it("r")}<tspan font-size="10" dy="3">s</tspan>'))
o.append(text(182, 338, "radius r / rₛ", ' text-anchor="middle"'))
o.append(text(50, 18, f'coefficient {it("A")}({it("r")})'))
# --- right: the bounce ---
o.append(f'<path d="M400 30V300H622" fill="none" stroke="{INK}"/>')
for r in (0, 0.5, 1, 1.5):
    o.append(f'<path d="M400 {ry(r):.0f}h-4" stroke="{INK}"/>' + text(392, ry(r) + 4, f"{r:g}", ' text-anchor="end"'))
for t in (-1, 0, 1):
    o.append(f'<path d="M{rx(t):.0f} 300v4" stroke="{INK}"/>' + text(rx(t), 318, str(t).replace("-", "−"), ' text-anchor="middle"'))
for r, s in ((RP, "r₊"), (RM, "r₋")):
    o.append(f'<path d="M400 {ry(r):.1f}H622" stroke="{INK}" stroke-dasharray="3 4"/>' + text(628, ry(r) + 4, s))
rs = [RT + (1.65 - RT) * (i / 40) ** 2 for i in range(41)]
half = [(tau(r), r) for r in rs if tau(r) <= 1.6]
o.append(poly([(rx(-t), ry(r)) for t, r in reversed(half)], RED))
o.append(poly([(rx(t), ry(r)) for t, r in half], RED, "7 4"))
t0 = -tau(RP) + 2 / 3 * RP ** 1.5     # both bodies pass r_+ together
sch = [(t0 - 2 / 3 * r ** 1.5, r) for r in (1.7 * (i / 30) ** 2 for i in range(31))]
o.append(poly([(rx(t), ry(r)) for t, r in sch if t > -1.6], INK, "2 3"))
o.append(text(rx(-0.05), 48, "falls in", f' fill="{RED}" text-anchor="end"'))
o.append(text(rx(0.12), 48, "ideal exit", f' fill="{RED}"'))
o.append(text(512, 338, "proper time cτ / rₛ", ' text-anchor="middle"'))
o.append(text(400, 18, f'radius {it("r")} / {it("r")}ₛ'))
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
