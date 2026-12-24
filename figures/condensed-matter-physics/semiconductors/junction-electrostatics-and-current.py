"""Charge, field and band edges of a silicon p-n junction, and its ideal current-voltage curve.

Left: abrupt junction at 300 K, N_a = 1e23 m^-3, N_d = 1e22 m^-3, zero bias, in the depletion
approximation. Right: |J| = J0 |exp(V / V_T) - 1| on a logarithmic scale, with J0 = 6.28e-8 A/m^2.
Used by content/condensed-matter-physics/semiconductors/pn-junction.md.

Run: python figures/condensed-matter-physics/semiconductors/junction-electrostatics-and-current.py
"""
from math import expm1, log, log10, sqrt
from pathlib import Path

from scipy.constants import e, epsilon_0, k as kB

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 700, 400
VT = kB * 300 / e
EPS, NA, ND, NI, GAP = 11.7 * epsilon_0, 1e23, 1e22, 1e16, 1.12
VBI = VT * log(NA * ND / NI ** 2)
WD = sqrt(2 * EPS * VBI / e * (1 / NA + 1 / ND))
XP, XN = WD * ND / (NA + ND), WD * NA / (NA + ND)
D_N, D_P, TAU = 0.10 * VT, 0.045 * VT, 1e-6
J0 = e * NI ** 2 * (sqrt(D_N / TAU) / NA + sqrt(D_P / TAU) / ND)


def phi(x):
    """Potential in V, zero in the neutral p region."""
    if x <= -XP:
        return 0.0
    if x <= 0:
        return e * NA * (x + XP) ** 2 / (2 * EPS)
    if x <= XN:
        return VBI - e * ND * (XN - x) ** 2 / (2 * EPS)
    return VBI


def px(x):
    return 60 + (x * 1e9 + 120) / 520 * 280


def vx(v):
    return 420 + (v + 0.4) / 1.15 * 262


def jy(j):
    return 340 - (log10(j) + 9) / 14 * 300


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def it(s, sub=""):
    low = f'<tspan font-size="9" dy="3">{sub}</tspan><tspan dy="-3">&#8203;</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{low}'


def power(p):
    """10 to the integer power p, with Unicode superscripts."""
    return "10" + str(p).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
xl, xr, x0, xa, xb = px(-120e-9), px(400e-9), px(0), px(-XP), px(XN)
out.append(f'<rect x="{xa:.1f}" y="32" width="{xb - xa:.1f}" height="312" fill="#efebe2"/>')
out.append(f'<path d="M{x0:.1f} 32V344" stroke="{INK}" stroke-dasharray="2 3"/>')
out.append(text((xl + xa) / 2, 24, "p") + text((xa + xb) / 2, 24, "depletion region") + text((xb + xr) / 2, 24, "n"))

# charge density: zero line at y = 100, 52 px for e N_a
out.append(f'<path d="M{xl:.1f} 100H{xr:.1f}" stroke="{INK}"/>')
out.append(f'<path d="M{xa:.1f} 100V152H{x0:.1f}V100Z" fill="{BLUE}" fill-opacity="0.45" stroke="{BLUE}"/>')
out.append(f'<path d="M{x0:.1f} 100V94.8H{xb:.1f}V100Z" fill="{RED}" fill-opacity="0.45" stroke="{RED}"/>')
out.append(text(x0 + 8, 132, "acceptor ions, −", BLUE, "start") + text(x0 + 60, 88, "donor ions, +", RED, "start"))
out.append(text(34, 104, it("ρ")))
# field: zero line at y = 178, pointing to -x, so drawn downwards
out.append(f'<path d="M{xl:.1f} 178H{xr:.1f}" stroke="{INK}"/>')
out.append(f'<path d="M{xa:.1f} 178L{x0:.1f} 226L{xb:.1f} 178" fill="none" stroke="{GREEN}" stroke-width="2.2"/>')
out.append(text(x0 + 62, 224, "−4.7 MV/m at the interface", GREEN, "start"))
out.append(text(34, 182, it("ℰ")))
# bands: 62 px per eV
xs = [-120e-9, -XP] + [-XP + (XP + XN) * i / 40 for i in range(1, 41)] + [400e-9]
for shift, label in ((0, "c"), (GAP, "v")):
    pts = " ".join(f"{px(x):.1f},{246 + 48 * (phi(x) + shift):.1f}" for x in xs)
    out.append(f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="2.2"/>')
    out.append(text(xr + 6, 250 + 48 * (VBI + shift), it("E", label), anchor="start"))
mu_y = 246 + 48 * (GAP - VT * log(1.137e25 / NA))
out.append(f'<path d="M{xl:.1f} {mu_y:.1f}H{xr:.1f}" stroke="{RED}" stroke-width="1.6" stroke-dasharray="6 4"/>')
out.append(text(xl - 14, mu_y + 4, it("μ"), RED, "start"))
y1, y2 = 246, 246 + 48 * VBI
out.append(f'<path d="M{xl + 30:.1f} {y2:.1f}V{y1 + 1}m-3 6l3 -6l3 6M{xl + 30:.1f} {y2:.1f}m-3 -6l3 6l3 -6" fill="none" stroke="{BLUE}"/>')
out.append(f'<path d="M{xl:.1f} {y2:.1f}H{x0 + 60:.1f}" stroke="{BLUE}" stroke-dasharray="2 3"/>')
out.append(text(xl - 6, (y1 + y2) / 2 + 4, it("eV", "bi"), BLUE, "start"))
ticks = "".join(f"M{px(x * 1e-9):.1f} 350v4" for x in range(-100, 401, 100))
out.append(f'<path d="M{xl:.1f} 350H{xr:.1f}{ticks}" fill="none" stroke="{INK}"/>')
for x in range(-100, 401, 100):
    out.append(text(px(x * 1e-9), 368, str(x).replace("-", "−")))
out.append(text(150, 388, f'position {it("x")} (nm)', anchor="start"))

# --- Right: current-voltage curve ---
t = "".join(f"M{vx(v / 10):.1f} 340v4" for v in range(-4, 8, 2)) + "".join(f"M{vx(-0.4):.1f} {jy(10.0 ** p):.1f}h-4" for p in range(-9, 6, 2))
out.append(f'<path d="M{vx(-0.4):.1f} 40V340H{vx(0.75):.1f}{t}" fill="none" stroke="{INK}"/>')
for a, b, dash in ((-0.4, -0.0004, ' stroke-dasharray="6 4"'), (0.0004, 0.72, "")):
    pts = []
    for i in range(61):
        v = a + (b - a) * (1 - (1 - i / 60) ** 3 if a < 0 else (i / 60) ** 3)
        pts.append(f"{vx(v):.1f},{jy(J0 * abs(expm1(v / VT))):.1f}")
    out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{RED if b > 0 else BLUE}" stroke-width="2.4"{dash}/>')
out.append(text(vx(-0.38), jy(J0) - 28, f'reverse: |{it("J")}| = {it("J", "0")}', BLUE, "start"))
out.append(text(vx(0.33), jy(20), "forward:", RED, "end"))
out.append(text(vx(0.33), jy(20) + 15, "×10 every 60 mV", RED, "end"))
for v in range(-4, 8, 2):
    out.append(text(vx(v / 10), 358, f"{v / 10:g}".replace("-", "−")))
for p in range(-9, 6, 2):
    out.append(text(vx(-0.4) - 7, jy(10.0 ** p) + 4, power(p), anchor="end"))
out.append(text(vx(0.08), 380, f'bias {it("V")} (V)', anchor="start"))
out.append(text(vx(-0.15), 24, f'current density |{it("J")}| (A/m²)', anchor="start"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
