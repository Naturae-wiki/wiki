"""Excitations and static screening of the electron gas in the RPA, at the density of sodium.

Left: plasmon energy from eps(q, w) = 0 and the region of single-pair excitations. Right: r times the
potential of a point charge, relative to the bare charge, from the static RPA and Thomas-Fermi
dielectric functions, by the integral (2/pi) int sin(qr)/(q eps(q)) dq.
Used by content/condensed-matter-physics/many-body-physics/random-phase-approximation.md.

Writes a small hand-built SVG next to this script.
Run: python figures/condensed-matter-physics/many-body-physics/rpa-plasmon-and-screening.py
"""
from math import exp, log, pi, sqrt
from pathlib import Path

import numpy as np
from scipy import constants as c
from scipy.optimize import brentq

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 340
Y0 = 270
N = 2.54e28                              # conduction electrons of sodium per m^3
KF = (3 * pi ** 2 * N) ** (1 / 3)
A0 = c.physical_constants["Bohr radius"][0]
EF = (c.hbar * KF) ** 2 / (2 * c.m_e) / c.e   # eV
KS2 = 4 * KF / (pi * A0) / KF ** 2       # (k_s/k_F)^2


def lind(q, w):
    """Real part of P0/g(E_F); q in k_F, w in 2 E_F."""
    a, b = w / q - q / 2, w / q + q / 2
    return .5 + ((1 - b * b) * log(abs((b + 1) / (b - 1))) - (1 - a * a) * log(abs((a + 1) / (a - 1)))) / (4 * q)


def eps(q, w):
    return 1 + KS2 / q ** 2 * lind(q, w)


def edge(q):
    return (q + q * q / 2) * (1 + 1e-10)


QC = brentq(lambda q: eps(q, edge(q)), .1, 2)
print("k_F", KF, "E_F", EF, "q_c/k_F", QC)


def plasmon(q):
    return 2 * EF * (brentq(lambda w: eps(q, w), edge(q), 20) if q < QC - 1e-6 else edge(q))


def charge(rs, tf=False):
    """r V(r) relative to a bare charge; subtract the Thomas-Fermi part, known exactly."""
    ks = sqrt(KS2)
    if tf:
        return [exp(-ks * r) for r in rs]
    q = np.concatenate([np.linspace(1e-4, 1.9, 6000), 2 + np.linspace(-1, 1, 20001) ** 3 * .1,
                        np.linspace(2.1, 60, 60000)])
    q = np.unique(q[np.abs(q - 2) > 1e-13])
    x = q / 2
    f = .5 + (1 - x * x) / (4 * x) * np.log(np.abs((1 + x) / (1 - x)))
    d = 1 / (1 + KS2 / q ** 2 * f) - 1 / (1 + KS2 / q ** 2)
    return [exp(-ks * r) + 2 / pi * np.trapezoid(np.sin(q * r) / q * d, q) for r in rs]


def px(q):
    return 50 + q / 1.5 * 265


def py(e):
    return Y0 - e / 14 * 225


def qx(r):
    return 400 + r / 1.0 * 260


def qy(v):
    return Y0 - 45 - v * 180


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
qm = brentq(lambda q: 2 * EF * edge(q) - 14, .5, 2)
up = [(qm * i / 30, 2 * EF * edge(qm * i / 30)) for i in range(31)]
o.append('<polygon points="' + " ".join(f"{px(q):.1f},{py(e):.1f}" for q, e in up + [(1.5, 14), (1.5, 0)])
         + f'" fill="{BLUE}" fill-opacity=".14" stroke="none"/>')
o.append(poly([(px(q), py(e)) for q, e in up], BLUE, 1.6, "6 4"))
qs = [.01 + (QC - .01) * i / 30 for i in range(31)]
o.append(poly([(px(q), py(plasmon(q))) for q in qs], RED, 2.4))
o.append(f'<circle cx="{px(QC):.1f}" cy="{py(2 * EF * edge(QC)):.1f}" r="4" fill="{RED}" stroke="none"/>')
o.append(f'<path d="M{px(0):.1f} {py(14):.1f}V{Y0}H{px(1.5):.1f}'
         + "".join(f"M{px(q):.1f} {Y0}v4" for q in (0, .5, 1, 1.5))
         + "".join(f"M{px(0):.1f} {py(e):.1f}h-4" for e in range(0, 15, 2)) + '"/>')
o.append(f'<path d="M{qx(0):.1f} {qy(1):.1f}V{Y0}H{qx(1):.1f}'
         + "".join(f"M{qx(r / 5):.1f} {Y0}v4" for r in range(6))
         + "".join(f"M{qx(0):.1f} {qy(v):.1f}h-4" for v in (0, .5, 1)) + '"/>')
o.append(f'<path d="M{qx(0):.1f} {qy(0):.1f}H{qx(1):.1f}" stroke-width=".6"/>')
rr = [i / 100 for i in range(0, 101)]
kr = [r * 1e-9 * KF for r in rr]
rpa, tf = charge(kr), charge(kr, True)
print("r (nm), RPA, TF:", [(r, round(a, 4), round(b, 4)) for r, a, b in zip(rr, rpa, tf)][::5])
o.append(poly([(qx(r), qy(v)) for r, v in zip(rr, tf)], GREEN, 1.8, "6 4"))
o.append(poly([(qx(r), qy(v)) for r, v in zip(rr, rpa)], RED, 2.2))
o.append(poly([(qx(rr[i]), qy(10 * rpa[i])) for i in range(len(rr)) if rr[i] >= .3], BLUE, 1.6, "2 3"))
o.append("</g>")
for q, s in ((0, "0"), (.5, "0.5"), (1, "1"), (1.5, "1.5")):
    o.append(t(px(q), Y0 + 18, s, MID))
for e in range(0, 15, 2):
    o.append(t(px(0) - 8, py(e) + 4, e, END))
for r in range(6):
    o.append(t(qx(r / 5), Y0 + 18, "0" if r == 0 else "1" if r == 5 else f"{r / 5:.1f}", MID))
for v, s in ((0, "0"), (.5, "0.5"), (1, "1")):
    o.append(t(qx(0) - 8, qy(v) + 4, s, END))
o.append(t(px(.75), 24, "energy ħω (eV)", MID))
o.append(t(qx(.5), 24, "charge seen at distance r (fraction)", MID))
o.append(t(px(.75), Y0 + 42, "wave number q / Fermi wave number", MID))
o.append(t(qx(.5), Y0 + 42, "distance r (nm)", MID))
o.append(t(px(.08), py(7), "plasmon", f'fill="{RED}"'))
o.append(t(px(.86), py(4.2), "electron-hole", f'fill="{BLUE}"'))
o.append(t(px(.86), py(4.2) + 15, "pairs", f'fill="{BLUE}"'))
o.append(t(px(QC) - 8, py(9.6), "end of the plasmon", END))
o.append(t(qx(.16), qy(.5), "RPA (solid)", f'fill="{RED}"'))
o.append(t(qx(.16), qy(.5) + 17, "Thomas-Fermi (dashed)", f'fill="{GREEN}"'))
o.append(t(qx(.45), qy(.27), "RPA × 10 (dotted)", f'fill="{BLUE}"'))
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
