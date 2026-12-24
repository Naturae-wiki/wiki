"""Donor and acceptor levels in the gap, and electron density of n-type silicon against temperature.

Left: schematic band edges with a donor level (n-type) and an acceptor level (p-type); the distances
of the levels from the edges are not to scale. Right: electron density n from charge neutrality,
n = p + N_d+, for N_d = 1e22 m^-3, E_c - E_d = 45.6 meV, constant gap 1.12 eV, m_n = 1.06 m_e,
m_p = 0.59 m_e, with the intrinsic density n_i for comparison.
Used by content/condensed-matter-physics/semiconductors/doping.md.

Run: python figures/condensed-matter-physics/semiconductors/donor-levels-and-carrier-density.py
"""
from math import exp, log10, pi
from pathlib import Path

from scipy.constants import e, hbar, k as kB, m_e
from scipy.optimize import brentq

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, Y0, Y1 = 700, 330, 268, 40
ND, ED, EG = 1e22, 0.0456, 1.12


def edge_density(T, m):
    return 2 * (m * m_e * kB * T / (2 * pi * hbar ** 2)) ** 1.5


def densities(T):
    """(n, n_i) at temperature T; mu is measured from the conduction band edge, in eV."""
    kT = kB * T / e
    nc, nv = edge_density(T, 1.06), edge_density(T, 0.59)

    def charge(mu):
        return nc * exp(mu / kT) - nv * exp((-EG - mu) / kT) - ND / (1 + 2 * exp((mu + ED) / kT))

    mu = brentq(charge, -EG, 0.05, xtol=1e-14)
    return nc * exp(mu / kT), (nc * nv) ** 0.5 * exp(-EG / 2 / kT)


def px(v):
    """1000 K / T -> pixel column."""
    return 402 + (v - 1) / 21 * 280


def py(n):
    return Y0 - (log10(n) - 19) / 5 * (Y0 - Y1)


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

# --- Left: band edges with impurity levels ---
YC, YV = 100, 230
for x, name in ((44, "n-type"), (196, "p-type")):
    out.append(f'<rect x="{x}" y="60" width="116" height="{YC - 60}" fill="#ffffff" stroke="{INK}"/>')
    out.append(f'<rect x="{x}" y="{YV}" width="116" height="38" fill="#9db4c4" stroke="{INK}"/>')
    out.append(text(x + 58, 46, name, extra=' font-weight="bold"'))
out.append(text(20, YC + 4, it("E", "c"), anchor="start") + text(20, YV + 4, it("E", "v"), anchor="start"))
for i in range(4):
    x = 58 + i * 26
    out.append(f'<path d="M{x - 7} 122h14" stroke="{RED}" stroke-width="2"/>')
    out.append(text(x, 137, "+", RED))
    out.append(f'<circle cx="{x}" cy="90" r="4" fill="{RED}"/>')
    out.append(f'<path d="M{x} 118V98m-3 6l3 -6l3 6" fill="none" stroke="{RED}"/>')
    x = 212 + i * 26
    out.append(f'<path d="M{x - 7} 208h14" stroke="{BLUE}" stroke-width="2"/>')
    out.append(text(x, 201, "−", BLUE))
    out.append(f'<circle cx="{x}" cy="242" r="4" fill="#ffffff" stroke="{BLUE}" stroke-width="1.6"/>')
    out.append(f'<path d="M{x} 236V212m-3 6l3 -6l3 6" fill="none" stroke="{BLUE}"/>')
out.append(text(54, 156, f'donor level {it("E", "d")}', RED, "start"))
out.append(text(198, 183, f'acceptor level {it("E", "a")}', BLUE, "start"))
out.append(text(102, 290, "electrons (filled dots)", extra=' font-size="11"'))
out.append(text(254, 290, "holes (open dots)", extra=' font-size="11"'))

# --- Right: n against 1000 K / T ---
grid = "".join(f"M{px(v):.1f} {Y0}v4" for v in (1, 5, 10, 15, 20))
grid += "".join(f"M{px(1):.1f} {py(10 ** p):.1f}h-4" for p in range(19, 25))
out.append(f'<path d="M{px(1):.1f} {Y1}V{Y0}H{px(22):.1f}{grid}" fill="none" stroke="{INK}"/>')
vs = [1 + 0.05 * i for i in range(20)] + [2 + 0.25 * i for i in range(81)]
full = " ".join(f"{px(v):.1f},{py(densities(1000 / v)[0]):.1f}" for v in vs)
out.append(f'<polyline points="{full}" fill="none" stroke="{RED}" stroke-width="2.4"/>')
low = brentq(lambda v: log10(densities(1000 / v)[1]) - 19, 1, 4)
pure = " ".join(f"{px(v):.1f},{py(densities(1000 / v)[1]):.1f}" for v in (1, 1.3, 1.6, 1.9, low))
out.append(f'<polyline points="{pure}" fill="none" stroke="{BLUE}" stroke-width="2" '
           f'stroke-dasharray="6 4"/>')
v = 1000 / 300
out.append(f'<path d="M{px(v):.1f} {Y0}V{py(densities(300)[0]):.1f}" stroke="{INK}" '
           f'stroke-dasharray="2 3"/><circle cx="{px(v):.1f}" cy="{py(densities(300)[0]):.1f}" r="4.5"/>')
out.append(text(px(v) + 6, 180, "300 K", anchor="start"))
out.append(text(px(1.7), py(9e22), "intrinsic", anchor="start"))
out.append(text(px(4.2), py(1.45e22), "extrinsic: donors ionized", anchor="start"))
out.append(text(px(15), py(2.4e21), "freeze-out", anchor="start"))
out.append(text(px(3.7), py(4e19), "pure silicon,", BLUE, "start"))
out.append(text(px(3.7), py(4e19) + 14, it("n", "i"), BLUE, "start"))
out.append(text(px(9), py(6e20), f'doped, {it("n")}', RED, "start"))
for v in (1, 5, 10, 15, 20):
    out.append(text(px(v), Y0 + 17, v))
out.append(text(px(9.5), Y0 + 38, f'1000 K / {it("T")}', anchor="start"))
for p in range(19, 25):
    out.append(text(px(1) - 7, py(10 ** p) + 4, power(p), anchor="end"))
out.append(text(0, 0, "electron density (m⁻³)",
                extra=f' transform="translate(354 {(Y0 + Y1) / 2:.0f}) rotate(-90)"'))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
