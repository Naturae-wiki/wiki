"""Electrons from a caesium-137 source, and K conversion coefficients against transition energy.

Left: number of electrons per 100 decays and per keV: the calculated continuous spectrum of the main beta
branch (94.7 percent, end point 514 keV, unique first-forbidden shape, non-relativistic Fermi function), and
the conversion lines of the 661.66 keV transition of barium-137 broadened to a full width of 12 keV:
7.8 electrons per 100 decays from the K shell, 1.4 from L and 0.4 from the outer shells.
Right: alpha_K / Z^3. Lines: L/(L+1) alpha^4 (2 m c^2 / E)^(L + 5/2). Points: tabulated values for E2
transitions, taken from ENSDF decay files (circles: Z = 22 to 28; squares: Z = 66 to 70).
Used by content/nuclear-physics/decays/internal-conversion.md.

Writes a small hand-built SVG next to this script.
Run: python figures/nuclear-physics/decays/conversion-lines-and-coefficients.py
"""
from math import exp, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, Y0, Y1 = 720, 340, 280, 40
ME, ALPHA = 510.999, 1 / 137.036
LIGHT = [(136.5, 6.94e-06), (152.9, 5.38e-06), (308.2, 3.83e-07), (749.1, 2.15e-08), (810.8, 1.7e-08),
         (1014.8, 9.57e-09), (1332.5, 5.18e-09)]
HEAVY = [(79.8, 5.4e-06), (118.2, 2.13e-06), (200.2, 5.51e-07), (299.8, 1.6e-07), (448.5, 5.6e-08), (649.0,
         2.26e-08), (899.9, 1.11e-08), (1320.0, 5.13e-09)]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", colour=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{colour}"{extra}>{s}</text>')


def beta(t, q=514.03, z=56):
    """Unnormalized beta spectrum of a unique first-forbidden decay."""
    if not 0 < t < q:
        return 0.0
    e = t + ME
    p2 = e * e - ME * ME
    eta = 2 * pi * ALPHA * z * e / sqrt(p2)
    return eta / (1 - exp(-eta)) * sqrt(p2) * e * (q - t) ** 2 * (p2 + (q - t) ** 2)


NORM = sum(beta(t + 0.5) for t in range(514)) / 94.7
SIGMA = 12 / 2.355
LINES = [(624.22, 7.79), (656.0, 1.40), (660.6, 0.38)]
gauss = lambda t, c: exp(-((t - c) / SIGMA) ** 2 / 2) / (SIGMA * sqrt(2 * pi))
spectrum = lambda t: beta(t) / NORM + sum(n * gauss(t, c) for c, n in LINES)

# --- Left panel ---
XA, XB = 60, 340
px = lambda t: XA + t / 700 * (XB - XA)
py = lambda n: Y0 - n / 0.7 * (Y0 - Y1)
text((XA + XB) / 2, 18, "electrons from caesium-137", extra=' font-weight="bold"')
out.append(f'<path d="M{XA} {Y1}V{Y0}H{XB}' + "".join(f"M{px(t):.1f} {Y0}v4" for t in range(0, 701, 100))
           + "".join(f"M{XA} {py(n / 10):.1f}h-4" for n in range(0, 8)) + f'" fill="none" stroke="{INK}"/>')
for t in range(0, 701, 100):
    text(px(t), Y0 + 18, str(t))
for n in range(0, 8, 1):
    text(XA - 8, py(n / 10) + 4, f"0.{n}", "end")
text((XA + XB) / 2, Y0 + 40, "kinetic energy (keV)")
text(0, 0, "electrons per keV, per 100 decays", extra=f' transform="translate(20 {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
cont = " ".join(f"{px(t):.1f},{py(spectrum(t)):.1f}" for t in range(2, 580, 12))
peak = " ".join(f"{px(t):.1f},{py(spectrum(t)):.1f}" for t in range(578, 692, 3))
out.append(f'<polyline points="{cont}" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
out.append(f'<polyline points="{peak}" fill="none" stroke="{RED}" stroke-width="2.2"/>')
text(px(300), py(0.27), "beta particles", "start", BLUE)
text(px(612), py(0.62), "K line, 624", "end", RED)
text(px(664), py(0.14), "L, M…", "start", RED)

# --- Right panel, logarithmic ---
XC, XD, EA, EB, LO, HI = 440, 700, 50, 1500, -10, -3
qx = lambda e: XC + (log10(e) - log10(EA)) / (log10(EB) - log10(EA)) * (XD - XC)
qy = lambda v: Y0 - (log10(v) - LO) / (HI - LO) * (Y0 - Y1)
text((XC + XD) / 2, 18, "K conversion coefficient", extra=' font-weight="bold"')
ticks = (50, 100, 200, 500, 1000)
out.append(f'<path d="M{XC} {Y1}V{Y0}H{XD}' + "".join(f"M{qx(e):.1f} {Y0}v4" for e in ticks)
           + "".join(f"M{XC} {qy(10.0 ** k):.1f}h-4" for k in range(LO, HI + 1)) + f'" fill="none" stroke="{INK}"/>')
for e in ticks:
    text(qx(e), Y0 + 18, str(e))
for k in range(LO, HI + 1):
    text(XC - 36, qy(10.0 ** k) + 5, f'10<tspan dy="-5" font-size="9">−{-k}</tspan>', "start")
text((XC + XD) / 2, Y0 + 40, "transition energy E (keV)")
text(0, 0, "α of the K shell / Z³", extra=f' transform="translate(395 {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
for order, colour, dash in ((1, BLUE, "3 3"), (2, INK, ""), (3, GREEN, "8 4")):
    f = lambda e: order / (order + 1) * ALPHA**4 * (2 * ME / e) ** (order + 2.5)
    start = max(EA, 2 * ME * (order / (order + 1) * ALPHA**4 / 10.0**HI) ** (1 / (order + 2.5)))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{qx(start):.1f} {qy(f(start)):.1f}L{qx(EB):.1f} {qy(f(EB)):.1f}" stroke="{colour}" stroke-width="2"{d}/>')
for e, v in LIGHT:
    out.append(f'<circle cx="{qx(e):.1f}" cy="{qy(v):.1f}" r="4" fill="{RED}"/>')
for e, v in HEAVY:
    out.append(f'<rect x="{qx(e) - 3.5:.1f}" y="{qy(v) - 3.5:.1f}" width="7" height="7" fill="white" stroke="{RED}" stroke-width="1.8"/>')
for order, colour, dash, y in ((3, GREEN, "8 4", 46), (2, INK, "", 62), (1, BLUE, "3 3", 78)):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M566 {y}h24" stroke="{colour}" stroke-width="2"{d}/>')
    text(596, y + 4, f"formula, E{order}", "start", colour)
out.append(f'<circle cx="578" cy="94" r="4" fill="{RED}"/><rect x="574.5" y="106.5" width="7" height="7" fill="white" stroke="{RED}" stroke-width="1.8"/>')
text(596, 98, "E2, Z = 22–28", "start", RED)
text(596, 114, "E2, Z = 66–70", "start", RED)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
