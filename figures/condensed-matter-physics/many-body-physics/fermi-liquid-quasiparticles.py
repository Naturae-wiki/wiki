"""Momentum distribution and spectral functions of a model Fermi liquid at zero temperature.

Self-energy, the same for all momenta: Sigma(E) = -E/(1 - iE/W)^2 (lambda = 1), causal, with
Im Sigma proportional to -E^2 near the Fermi energy. It gives Z = 1/2 and m*/m = 2.
A(E) = -Im 1/(E - xi - Sigma)/pi; n(xi) is the integral of A over E < 0.
Used by content/condensed-matter-physics/many-body-physics/fermi-liquid-theory.md.

Writes a small hand-built SVG next to this script.
Run: python figures/condensed-matter-physics/many-body-physics/fermi-liquid-quasiparticles.py
"""
from math import pi
from pathlib import Path

from scipy.integrate import quad

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 330
Y0, HT = 262, 205


def spectral(e, xi):
    return -(1 / (e - xi + e / (1 - 1j * e) ** 2 + 1e-12j)).imag / pi


def occupation(xi):
    """Integral of A over E < 0 for |xi| > 0."""
    pts = sorted({-6.0, min(-0.01, xi), min(-0.005, xi / 2), min(-0.002, xi / 4), -1e-3, 0.0})
    s = quad(spectral, -float("inf"), -6, args=(xi,))[0]
    for a, b in zip(pts, pts[1:]):
        s += quad(spectral, a, b, args=(xi,), limit=400)[0]
    return s


def px(x):
    return 50 + (x + 1.5) / 3 * 260


def py(n):
    return Y0 - n * HT


def qx(e):
    return 385 + (e + 0.8) / 1.0 * 270


def qy(a):
    return Y0 - a / 8 * HT


def poly(pts, color, w=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return ('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
            + f'" stroke="{color}" stroke-width="{w}"{d}/>')


def t(x, y, s, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" {extra}>{s}</text>'


MID, END = 'text-anchor="middle"', 'text-anchor="end"'
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<g fill="none" stroke="{INK}">']
o.append(f'<path d="M{px(-1.5):.1f} {Y0 - HT - 10}V{Y0}H{px(1.5):.1f}'
         + "".join(f"M{px(x):.1f} {Y0}v4" for x in (-1.5, -1, -.5, 0, .5, 1, 1.5))
         + "".join(f"M{px(-1.5):.1f} {py(n):.1f}h-4" for n in (0, .5, 1)) + '"/>')
o.append(f'<path d="M{qx(-.8):.1f} {Y0}H{qx(.2):.1f}'
         + "".join(f"M{qx(e):.1f} {Y0}v4" for e in (-.8, -.6, -.4, -.2, 0, .2)) + '"/>')
o.append(f'<path d="M{qx(0):.1f} {Y0}V{Y0 - HT}" stroke-dasharray="4 3"/>')
o.append(poly([(px(-1.5), py(1)), (px(0), py(1)), (px(0), py(0)), (px(1.5), py(0))], BLUE, 1.8, "6 4"))
left = [(-1.5 + 1.498 * i / 40) for i in range(41)]
nl = [(x, occupation(x)) for x in left]
o.append(poly([(px(x), py(n)) for x, n in nl], RED, 2.2))
o.append(poly([(px(-x), py(1 - n)) for x, n in reversed(nl)], RED, 2.2))
top = nl[-1][1]
print("n just below, above:", top, 1 - top, " n(-1.5) =", nl[0][1])
xz = px(0) + 14
o.append(f'<path d="M{xz:.1f} {py(top):.1f}V{py(1 - top):.1f}m-3 -7l3 7l3 -7M{xz - 3:.1f} {py(top) + 7:.1f}l3 -7l3 7'
         f'M{px(0):.1f} {py(top):.1f}h18" stroke-width="1.1"/>')
for xi, col, dash in ((-.8, GREEN, "2 3"), (-.5, BLUE, "7 4"), (-.3, RED, "")):
    c = xi / 2
    es = sorted({-.8 + i * .02 for i in range(41)} | {c + .1 * abs(xi) ** 1.5 * (j / 12) * 2.5 for j in range(-24, 25) if c + .1 * abs(xi) ** 1.5 * (j / 12) * 2.5 < 0} | {0, .1, .2})
    o.append(poly([(qx(e), qy(spectral(e, xi) if abs(e) > 1e-9 else 0)) for e in es if e >= -.8], col, 1.9, dash))
    print(xi, "peak", max((spectral(e / 2000, xi), e / 2000) for e in range(-1600, 0)))
o.append("</g>")
for x, s in ((-1.5, "−1.5"), (-1, "−1"), (-.5, "−0.5"), (0, "0"), (.5, "0.5"), (1, "1"), (1.5, "1.5")):
    o.append(t(px(x), Y0 + 18, s, MID))
for n, s in ((0, "0"), (.5, "0.5"), (1, "1")):
    o.append(t(px(-1.5) - 8, py(n) + 4, s, END))
for e, s in ((-.8, "−0.8"), (-.6, "−0.6"), (-.4, "−0.4"), (-.2, "−0.2"), (0, "0"), (.2, "0.2")):
    o.append(t(qx(e), Y0 + 18, s, MID))
o.append(t(px(0), 22, "occupation of the bare states", MID))
o.append(t(qx(-.3), 22, "spectral function A(E)", MID))
o.append(t(px(0), Y0 + 42, "energy ξ without interaction (units of W)", MID))
o.append(t(qx(-.3), Y0 + 42, "energy E from the Fermi level (units of W)", MID))
o.append(t(px(0) + 22, py(.5) + 4, "jump Z = 0.5"))
o.append(t(px(.35), py(1) + 4, "free gas (dashed)", f'fill="{BLUE}"'))
o.append(t(px(-1.42), py(.68), "interacting", f'fill="{RED}"'))
o.append(t(qx(-.4) - 6, qy(1.75), "ξ = −0.8", f'fill="{GREEN}" ' + END))
o.append(t(qx(-.25) - 9, qy(3.7), "ξ = −0.5", f'fill="{BLUE}" ' + END))
o.append(t(qx(-.15) - 9, qy(7), "ξ = −0.3", f'fill="{RED}" ' + END))
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
