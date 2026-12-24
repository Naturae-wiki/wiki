"""Mass-radius curves of non-rotating neutron stars from the Tolman-Oppenheimer-Volkoff equation.

Dashed: cold degenerate gas of free neutrons (Oppenheimer and Volkoff's model). Solid: a model of matter
with nuclear forces, the SLy equation of state in the piecewise-polytropic fit of Read et al. (2009).
Dotted: the same free-neutron gas with Newtonian gravity and non-relativistic neutrons, R ~ M^(-1/3).
Shaded: radii below the Schwarzschild radius. Squares: radii inferred from NICER data on PSR J0740+6620
(12.39 km at 2.0 solar masses, and 12.33 km for a star of 1.4 solar masses, 95 per cent intervals).
Used by content/astrophysics/compact-objects/neutron-stars.md.

Writes a small hand-built SVG (no matplotlib) next to this script. Needs numpy and scipy.
Run: python figures/astrophysics/compact-objects/neutron-star-mass-radius.py
"""
from math import pi
from pathlib import Path

import numpy as np
from scipy.constants import G, c, hbar, m_n
from scipy.integrate import solve_ivp

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
MSUN = 1.988e30


def free_gas():
    """Table of pressure and energy density (both in Pa) of free neutrons; x = p_F / (m_n c)."""
    a = m_n**4 * c**5 / (pi**2 * hbar**3)
    x = np.logspace(-2.2, 0.7, 500)
    root = np.sqrt(1 + x * x)
    energy = a * (x * root * (1 + 2 * x * x) - np.arcsinh(x)) / 8
    pressure = a * (x * root * (2 * x * x / 3 - 1) + np.arcsinh(x)) / 8
    return pressure, energy


def sly():
    """Same for SLy: P/c^2 = K rho^gamma in g/cm^3, with the crust of Read et al."""
    pieces = [(6.80110e-9, 1.58425, 2.44034e7), (1.06186e-6, 1.28733, 3.78358e11),
              (5.32697e1, 0.62223, 2.62780e12), (3.99874e-8, 1.35692, None)]
    cc = (c * 100) ** 2
    p1, g1, g2, g3 = 10**34.384 / cc, 3.005, 2.988, 2.851
    r1, r2 = 10**14.7, 10**15.0
    k1 = p1 / r1**g1
    k2, core = p1 / r1**g2, (k1 / pieces[3][0]) ** (1 / (pieces[3][1] - g1))
    k3 = k2 * r2 ** (g2 - g3)
    pieces[3] = (*pieces[3][:2], core)
    pieces += [(k1, g1, r1), (k2, g2, r2), (k3, g3, 1e17)]
    rho, ps, es, a = np.logspace(5, 15.8, 900), [], [], 0.0
    offsets = []
    for i, (kk, g, hi) in enumerate(pieces):       # energy density = (1 + a) rho + P/(gamma - 1)
        if i:
            pk, pg, ph = pieces[i - 1]
            a += pk * ph ** (pg - 1) / (pg - 1) - kk * ph ** (g - 1) / (g - 1)
        offsets.append(a)
    for d in rho:
        i = next(j for j, piece in enumerate(pieces) if d <= piece[2])
        kk, g, _ = pieces[i]
        p = kk * d**g
        ps.append(p * 1e3 * c**2)
        es.append(((1 + offsets[i]) * d + p / (g - 1)) * 1e3 * c**2)
    return np.array(ps), np.array(es)


def star(table, pc):
    """Integrate the TOV equation from central pressure pc; returns radius in km and mass in suns."""
    lp, le = np.log(table[0]), np.log(table[1])

    def rhs(r, y):
        p, m = np.exp(y[0]), y[1]
        e = np.exp(np.interp(y[0], lp, le))
        return [-G * (e + p) * (m + 4 * pi * r**3 * p / c**2) / (c**2 * r * (r - 2 * G * m / c**2)) / p,
                4 * pi * r * r * e / c**2]

    end = lambda r, y: y[0] - max(lp[0], np.log(pc) - 27)
    end.terminal = True
    e0 = np.exp(np.interp(np.log(pc), lp, le))
    s = solve_ivp(rhs, (10, 6e4), [np.log(pc), 4 / 3 * pi * 1e3 * e0 / c**2], events=end, rtol=1e-7, atol=1e-9)
    return s.t[-1] / 1e3, s.y[1, -1] / MSUN


gas, matter = free_gas(), sly()
curve_gas = [star(gas, p) for p in np.logspace(32.0, 35.2, 28)]
curve_sly = [star(matter, p) for p in np.logspace(32.8, 35.45, 36)]
W, H, X0, X1, Y0, Y1 = 660, 400, 60, 640, 340, 20


def px(r):
    return X0 + (r - 4) / 16 * (X1 - X0)


def py(m):
    return Y0 - m / 2.5 * (Y0 - Y1)


def line(pts, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    s = " ".join(f"{px(r):.1f},{py(m):.1f}" for r, m in pts if 4 <= r <= 20 and m <= 2.5)
    return f'<polyline points="{s}" fill="none" stroke="{color}" stroke-width="2.4"{d}/>'


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


XI, DTH = 3.65375, 2.71406           # first zero and -xi^2 theta' of the Lane-Emden function n = 3/2
KN = (3 * pi**2) ** (2 / 3) / 5 * hbar**2 / m_n ** (8 / 3)


def newton_radius(m):
    """Polytrope P = KN rho^(5/3): R = xi a, M = 4 pi a^3 rho_c DTH, a^2 = A rho_c^(-1/3); rho_c eliminated."""
    return XI * 5 * KN / (8 * pi * G) * (4 * pi * DTH / (m * MSUN)) ** (1 / 3) / 1e3


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
rs = lambda m: 2 * G * m * MSUN / c**2 / 1e3
m4 = 4 / rs(1)
out.append(f'<polygon points="{px(4):.1f},{py(m4):.1f} {px(4):.1f},{Y1} {px(rs(2.5)):.1f},{Y1}" '
           f'fill="{INK}" fill-opacity="0.22"/>')
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}' + "".join(f"M{px(r):.1f} {Y0}v5" for r in range(4, 21, 2))
           + "".join(f"M{X0} {py(m / 2):.1f}h-5" for m in range(6)) + f'" fill="none" stroke="{INK}"/>')
out.append(line([(newton_radius(m / 50), m / 50) for m in range(18, 126, 4)], GREEN, "2 3"))
out += [line(curve_gas, RED, "8 4"), line(curve_sly, BLUE)]
for m, r, up, dn in ((2.0, 12.39, 1.30, 0.98), (1.4, 12.33, 0.76, 0.81)):
    out.append(f'<path d="M{px(r - dn):.1f} {py(m):.1f}H{px(r + up):.1f}M{px(r - dn):.1f} {py(m) - 5:.1f}v10'
               f'M{px(r + up):.1f} {py(m) - 5:.1f}v10" stroke="{INK}" stroke-width="1.5"/>'
               f'<rect x="{px(r) - 4:.1f}" y="{py(m) - 4:.1f}" width="8" height="8" fill="{INK}"/>')
out += [text(px(r), Y0 + 20, str(r), INK, "middle") for r in range(4, 21, 2)]
out += [text(X0 - 9, py(m / 2) + 5, f"{m / 2:g}", INK, "end") for m in range(6)]
out += [text((X0 + X1) / 2, Y0 + 44, "radius (km)", INK, "middle"),
        '<text transform="translate(20 180) rotate(-90)" text-anchor="middle">mass (Sun = 1)</text>',
        text(px(4) + 8, Y1 + 18, "black hole"), text(px(13.9), py(2.0) + 5, "NICER, PSR J0740+6620"),
        text(px(13.9), py(1.4) + 5, "inferred for 1.4 suns"),
        text(px(9.6), py(1.2), "with nuclear forces", BLUE, "end"), text(px(7.9), py(0.5), "free neutrons,", RED, "end"),
        text(px(7.9), py(0.5) + 16, "Einstein gravity", RED, "end"),
        text(px(16.1), py(1.02), "free neutrons,", GREEN), text(px(16.1), py(1.02) + 16, "Newton gravity", GREEN), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
if __name__ == "__main__":
    for name, cur in (("free", curve_gas), ("SLy", curve_sly)):
        r, m = max(cur, key=lambda q: q[1])
        print(f"{name}: maximum mass {m:.3f} suns at R = {r:.2f} km")
    ms = [q for q in curve_sly if q[1] < 2.03]
    print("SLy R(1.4) =", np.interp(1.4, [q[1] for q in ms[:20]], [q[0] for q in ms[:20]]))
    print("Newtonian free neutrons R(1.4) =", newton_radius(1.4))
