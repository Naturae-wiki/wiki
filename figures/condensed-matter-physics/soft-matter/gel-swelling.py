"""Swelling of a polymer gel in the Flory-Rehner model with mobile counter-ions.

Left: sketch of the same network collapsed and swollen (not to scale). Right: equilibrium volume
V/V0 against the solvent parameter chi, from zero total osmotic pressure,
-[ln(1-phi) + phi + chi phi^2] - nu v (phi/phi0)^(1/3) + f nu v phi/phi0 = 0, phi = phi0 V0/V,
for f = 0, 2 and 4 mobile ions per strand. For f = 4 the vertical line joins the two coexisting
volumes (equal areas); the thin part of the curve is not the state of lowest free energy.
Used by content/condensed-matter-physics/soft-matter/gels.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/soft-matter/gel-swelling.py
"""
from math import hypot, log, log10, pi, sin
from pathlib import Path

from scipy.constants import N_A
from scipy.integrate import quad
from scipy.optimize import brentq

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H, Y0, Y1 = 720, 320, 268, 34
PHI0 = 0.1                                  # polymer volume fraction at preparation
V_S = 18.015e-6 / 0.99705 / N_A             # volume of a water molecule at 25 C, m^3
NU = 1e25 * V_S                             # strands per m^3 at preparation, times V_S


def pressure(phi, chi, f):
    """Total osmotic pressure in units of kT per solvent-molecule volume."""
    x = phi / PHI0
    return -(log(1 - phi) + phi + chi * phi**2) - NU * x ** (1 / 3) + f * NU * x


def chi_eq(s, f):
    """Value of chi for which the volume ratio s = V/V0 is an equilibrium."""
    return pressure(PHI0 / s, 0, f) / (PHI0 / s) ** 2


GRID = [10 ** (-0.82 + 1.9 * i / 1500) for i in range(1501)]


def coexistence(f):
    def ends(chi):
        s = [a for a, b in zip(GRID, GRID[1:]) if (chi_eq(a, f) - chi) * (chi_eq(b, f) - chi) <= 0]
        return s[0], s[-1]

    def area(chi):
        a, b = ends(chi)
        return quad(lambda s: pressure(PHI0 / s, chi, f), a, b)[0]
    chi = brentq(area, 0.625, 0.68)
    return (chi, *ends(chi))


def px(chi):
    return 400 + (chi - 0.3) / 0.6 * 290


def py(s):
    return Y0 - (log10(s) + 1) / 2.2 * (Y0 - Y1)


def strand(x1, y1, x2, y2, amp, waves):
    """Wavy line between two cross-links."""
    d = hypot(x2 - x1, y2 - y1)
    pts = []
    for i in range(waves * 6 + 1):
        t = i / (waves * 6)
        w = amp * sin(2 * pi * waves * t)
        pts.append(f"{x1 + (x2 - x1) * t - (y2 - y1) / d * w:.1f},{y1 + (y2 - y1) * t + (x2 - x1) / d * w:.1f}")
    return f'<polyline points="{" ".join(pts)}"/>'


def network(x0, y0, a, amp, waves):
    p = [[(x0 + a * i + 0.12 * a * ((i * 2 + j) % 3 - 1), y0 + a * j + 0.12 * a * ((i + 2 * j) % 3 - 1))
          for j in range(3)] for i in range(3)]
    s = [strand(*p[i][j], *p[i + 1][j], amp, waves) for i in range(2) for j in range(3)]
    s += [strand(*p[i][j], *p[i][j + 1], amp, waves) for i in range(3) for j in range(2)]
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5"/>' for q in p for x, y in q)
    return f'<g fill="none" stroke="{INK}" stroke-width="1.2">{"".join(s)}</g><g fill="{RED}">{dots}</g>'


chi_c, s_lo, s_hi = coexistence(4)
print(f"f = 4: chi = {chi_c:.4f}, V/V0 = {s_lo:.3f} and {s_hi:.3f}, ratio {s_hi / s_lo:.1f}")
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       network(28, 122, 32, 5, 4), network(150, 72, 82, 4, 4),
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M{px(.3):.1f} {Y1}V{Y0}H{px(.9):.1f}"/>',
       '<path d="' + "".join(f"M{px(.3 + i / 10):.1f} {Y0}v4" for i in range(7))
       + "".join(f"M{px(.3):.1f} {py(s):.1f}h-4" for s in (.1, 1, 10)) + '"/>',
       f'<path d="M{px(.3):.1f} {py(1):.1f}H{px(.9):.1f}" stroke-width="0.7" stroke-dasharray="2 3"/>']
for f, col, dash in ((0, INK, "2 4"), (2, BLUE, "7 4"), (4, RED, "")):
    parts = [GRID] if f < 4 else [[s for s in GRID if s <= s_lo], [s for s in GRID if s >= s_hi],
                                  [s for s in GRID if s_lo <= s <= s_hi]]
    for k, part in enumerate(parts):
        step = max(1, len(part) // 45)
        c = [(chi_eq(s, f), s) for s in part[::step] + part[-1:]]
        d = f' stroke-dasharray="{dash}"' if dash else ""
        out.append('<polyline points="' + " ".join(f"{px(a):.1f},{py(b):.1f}" for a, b in c if .3 <= a <= .9)
                   + f'" stroke="{col}" stroke-width="{0.8 if k == 2 else 2}"{d}/>')
out.append(f'<path d="M{px(chi_c):.1f} {py(s_lo):.1f}V{py(s_hi):.1f}" stroke="{RED}" stroke-width="2"/></g>')
for s in (s_lo, s_hi):
    out.append(f'<circle cx="{px(chi_c):.1f}" cy="{py(s):.1f}" r="4" fill="{RED}"/>')


def text(x, y, s, extra=""):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}"{extra}>{s}</text>')


MID = ' text-anchor="middle"'
text(60, 222, "collapsed", MID)
text(232, 268, "swollen", MID)
text(175, 20, "one network, two volumes", MID + ' font-weight="bold"')
text(545, 20, "equilibrium volume", MID + ' font-weight="bold"')
out.append(f'<circle cx="80" cy="296" r="3.5" fill="{RED}"/>')
text(90, 300, "cross-link (permanent)")
for i in range(7):
    text(px(.3 + i / 10), Y0 + 17, f"{.3 + i / 10:.1f}", MID)
for s in (.1, 1, 10):
    text(px(.3) - 8, py(s) + 4, f"{s:g}", ' text-anchor="end"')
text(545, Y0 + 38, "solvent parameter χ (larger = poorer solvent)", MID)
out.append('<text transform="translate(364 151) rotate(-90)" text-anchor="middle">volume / volume at preparation</text>')
text(px(.42), py(11.5), "f = 4", f' fill="{RED}"')
text(px(.43), py(5.4), "f = 2", f' fill="{BLUE}"')
text(px(.335), py(1.75), "f = 0")
text(px(.565), py(3.2), "jump", f' fill="{RED}"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
