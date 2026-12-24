"""Energy curves of the hydrogen molecular ion: LCAO against the exact solution.

Left: total energy (electron plus proton repulsion), measured from H + p at infinite distance, for
the gerade and ungerade states. The exact curves come from a variational solution in prolate
spheroidal coordinates with a large Laguerre x Legendre basis. Right: LCAO electron density along
the axis at the exact equilibrium distance, with the average of two separate atoms for comparison.
Used by content/atomic-molecular-optical-physics/molecules/hydrogen-molecular-ion.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/molecules/h2-plus-energy-curves.py
"""
from pathlib import Path

import numpy as np
from numpy.polynomial.laguerre import laggauss
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from scipy.special import eval_laguerre, eval_legendre

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 330
HARTREE, BOHR = 27.211386, 0.0529177   # eV, nm


def exact(r, parity, n=16, m=12):
    """Lowest sigma energy (hartree) of the electron at proton distance r (bohr)."""
    a = max(0.6 * r, 0.3)
    t, w = laggauss(50)
    x, w = 1 + t / (2 * a), w / (2 * a)
    lag = np.array([eval_laguerre(i, t) for i in range(n)])
    slope = -a * lag - 2 * a * (np.cumsum(lag, axis=0) - lag)
    y, wy = leggauss(60)
    ells = range(0 if parity == "g" else 1, 2 * m, 2)
    leg = np.array([eval_legendre(k, y) * np.sqrt(k + 0.5) for k in ells])
    one, y2 = np.eye(m), (leg * wy * y * y) @ leg.T
    ang = np.diag([k * (k + 1.0) for k in ells])
    s0, s1, s2 = ((lag * w * x**k) @ lag.T for k in range(3))
    kin = (slope * w * (x * x - 1)) @ slope.T
    ham = r / 4 * (np.kron(kin, one) + np.kron(s0, ang)) - r * r / 2 * np.kron(s1, one)
    ovl = r**3 / 8 * (np.kron(s2, one) - np.kron(s0, y2))
    return eigh(ham, ovl, eigvals_only=True, subset_by_index=[0, 0])[0]


def lcao(r, sign):
    """LCAO energy (hartree) relative to H + p, from the overlap, Coulomb and resonance integrals."""
    s = np.exp(-r) * (1 + r + r * r / 3)
    j = (1 - (1 + r) * np.exp(-2 * r)) / r
    k = np.exp(-r) * (1 + r)
    return 1 / r - (j + sign * k) / (1 + sign * s)


def sub(s):
    return f'<tspan dy="3" font-size="9">{s}</tspan>'


def px(nm):
    return 58 + nm / 0.42 * 280


def py(ev):
    return 34 + (4 - ev) / 7.5 * 236


def zx(nm):
    return 410 + (nm + 0.16) / 0.32 * 252


def dy(rho):
    return 270 - rho / 0.36 * 236


def poly(points, color, dash=""):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" stroke="{color}" stroke-width="2"{extra}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M{px(0)} 34V270H{px(.42):.0f}M{zx(-.16)} 34V270H{zx(.16)}'
       + "".join(f"M{px(0)} {py(k):.1f}h-4" for k in range(-3, 5))
       + "".join(f"M{px(k / 10):.1f} 270v4" for k in range(5))
       + "".join(f"M{zx(-.16)} {dy(k / 10):.1f}h-4" for k in range(4))
       + "".join(f"M{zx(k / 10):.1f} 270v4" for k in range(-1, 2)) + '"/>',
       f'<path d="M{px(0)} {py(0):.1f}H{px(.42):.0f}" stroke-dasharray="1 3"/>']

# --- Left: energy curves ---
grid = np.concatenate([np.arange(0.8, 3.6, 0.1), np.arange(3.6, 8.0, 0.25)])
mins = {}
for parity, sign, color in (("g", 1, BLUE), ("u", -1, RED)):
    for f, dash in ((lambda r: exact(r, parity) + 1 / r + 0.5, ""), (lambda r: lcao(r, sign), "6 4")):
        e = np.array([f(r) for r in grid]) * HARTREE
        keep = (e < 4) & (grid * BOHR < 0.42)
        out.append(poly(((px(r * BOHR), py(v)) for r, v in zip(grid[keep], e[keep])), color, dash))
        if parity == "g":
            mins[dash] = (grid[e.argmin()] * BOHR, e.min())

# --- Right: density along the axis, in units of 1/bohr^3 ---
r0 = 1.997
s0 = np.exp(-r0) * (1 + r0 + r0 * r0 / 3)
z = np.sort(np.concatenate([np.linspace(-3, 3, 61), [-r0 / 2, r0 / 2]]))
a, b = (np.exp(-abs(z - q)) / np.sqrt(np.pi) for q in (-r0 / 2, r0 / 2))
for rho, color, dash in (((a + b) ** 2 / (2 + 2 * s0), BLUE, ""), ((a - b) ** 2 / (2 - 2 * s0), RED, "2 3"),
                         ((a * a + b * b) / 2, INK, "7 4")):
    out.append(poly(zip(zx(z * BOHR), dy(rho)), color, dash))
out.append("</g>")
for q in (-r0 / 2, r0 / 2):
    out.append(f'<circle cx="{zx(q * BOHR):.1f}" cy="270" r="5" fill="{INK}"/>')

# --- Text ---
for r, e in mins.values():
    out.append(f'<circle cx="{px(r):.1f}" cy="{py(e):.1f}" r="4" fill="{BLUE}"/>')
out.append(f'<text x="{px(.215):.1f}" y="{py(1.9):.1f}" fill="{RED}">antibonding, σ{sub("u")}</text>'
           f'<text x="{px(.215):.1f}" y="{py(-2.4):.1f}" fill="{BLUE}">bonding, σ{sub("g")}</text>'
           f'<path d="M{px(.215):.1f} 44h26M{px(.215):.1f} 62h26" stroke="{INK}" stroke-width="2"/>'
           f'<path d="M{px(.215):.1f} 62h26" stroke="#fff" stroke-width="3"/>'
           f'<path d="M{px(.215):.1f} 62h26" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>'
           f'<text x="{px(.215) + 32:.1f}" y="48">exact</text>'
           f'<text x="{px(.215) + 32:.1f}" y="66">LCAO</text>')
out.append('<g text-anchor="middle">')
out.append(f'<text x="{zx(0)}" y="{dy(.13):.1f}" fill="{BLUE}">bonding</text>'
           f'<text x="{zx(-.078):.1f}" y="{dy(.31):.1f}" fill="{RED}">antibonding</text>'
           f'<text x="{zx(0)}" y="20">dashed: average of two atoms</text>')
out += [f'<text x="{px(k / 10):.1f}" y="288">{k / 10:.1f}</text>' for k in range(5)]
out += [f'<text x="{zx(k / 10):.1f}" y="288">{f"{k / 10:g}".replace("-", "−")}</text>' for k in range(-1, 2)]
out.append(f'<text x="{px(.21):.1f}" y="312">proton distance R (nm)</text>'
           f'<text x="{zx(0)}" y="312">position along the axis (nm)</text>'
           f'<text transform="translate(16 152) rotate(-90)">energy relative to H + p (eV)</text>'
           f'<text transform="translate(372 152) rotate(-90)">density (units of 1/a₀³)</text></g>')
out.append('<g text-anchor="end">')
out += [f'<text x="{px(0) - 8}" y="{py(k) + 4:.1f}">{str(k).replace("-", "−")}</text>' for k in range(-3, 5)]
out += [f'<text x="{zx(-.16) - 8}" y="{dy(k / 10) + 4:.1f}">{k / 10:g}</text>' for k in range(4)]
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
