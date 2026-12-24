"""Franck-Condon principle: the CO curves X and A, and the factors for absorption from v = 0.

Left: Morse curves built from the measured constants, the wave function of v = 0 in the ground
state and that of v = 2 in the excited state, and the vertical transition. The energy scale has a
break. Right: Franck-Condon factors from the numerical solution of the two Morse problems for
CO (X -> A), and for CN (X -> B), whose two bond lengths are almost equal.
Used by content/atomic-molecular-optical-physics/molecules/franck-condon-principle.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/molecules/franck-condon-co.py
"""
from pathlib import Path

import numpy as np
from scipy.constants import atomic_mass, c, h, hbar
from scipy.linalg import eigh_tridiagonal

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 720, 380
CM = 100 * h * c                                   # 1/cm -> J
CO = 12 * 15.99491462 / 27.99491462 * atomic_mass  # reduced masses, kg
CN = 12 * 14.0030740 / 26.0030740 * atomic_mass
R = np.linspace(.08, .22, 4001)                    # nm


def morse(w, wx, re, mu, n):
    """Curve (1/cm), first n energies (1/cm) and wave functions of a Morse well."""
    depth = w * w / 4 / wx
    a = 2 * np.pi * c * 100 * w * np.sqrt(mu / (2 * depth * CM)) * 1e-9
    u = depth * (1 - np.exp(-a * (R - re))) ** 2
    t = hbar**2 / (2 * mu * ((R[1] - R[0]) * 1e-9) ** 2) / CM
    en, v = eigh_tridiagonal(u + 2 * t, np.full(len(R) - 1, -t), select="i", select_range=(0, n - 1))
    return u, en, v


ux, ex, vx = morse(2169.81, 13.288, .11283, CO, 2)
ua, ea, va = morse(1518.2, 19.4, .12353, CO, 9)
fco = (va.T @ vx[:, 0]) ** 2
fcn = (morse(2163.9, 20.2, .11499, CN, 9)[2].T @ morse(2068.59, 13.087, .11718, CN, 1)[2][:, 0]) ** 2
print(np.round(fco, 3), np.round(fcn, 3))


def px(r):
    return 50 + (r - .09) / .08 * 270


def py(en, upper):
    return (172 if upper else 330) - en / 9000 * (138 if upper else 126)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       '<path d="M50 24V336H320' + "".join(f"M{px(r):.1f} 336v4" for r in (.1, .12, .14, .16))
       + f'" fill="none" stroke="{INK}"/>',
       f'<path d="M44 190l12 -6M44 197l12 -6" stroke="{INK}"/>']
for u, col, up in ((ux, BLUE, False), (ua, RED, True)):
    pts = " ".join(f"{px(r):.1f},{py(e, up):.1f}" for r, e in zip(R[::25], u[::25]) if e < 9000 and r < .17)
    out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2"/>')
for u, en, col, up in [(ux, ex[0], BLUE, False)] + [(ua, e, RED, True) for e in ea[:5]]:
    rr = R[u < en]
    out.append(f'<path d="M{px(rr[0]):.1f} {py(en, up):.1f}H{px(rr[-1]):.1f}" stroke="{col}" stroke-opacity="0.6"/>')
for v, en, col, up in ((vx[:, 0], ex[0], BLUE, False), (va[:, 2] * -np.sign(va[1000, 2]), ea[2], RED, True)):
    v = v / abs(v).max() * 20
    sel = [i for i in range(0, len(R), 14) if abs(v[i]) > .15]
    pts = " ".join(f"{px(R[i]):.1f},{py(en, up) - v[i]:.1f}" for i in range(sel[0], sel[-1] + 1, 14))
    out.append(f'<polyline points="{pts}" fill="{col}" fill-opacity="0.18" stroke="{col}"/>')
xv, top, bot = px(.11283), py(np.interp(.11283, R, ua), True), py(ex[0], False)
out.append(f'<path d="M{xv:.1f} {bot:.1f}V{top + 7:.1f}" stroke="{GREEN}" stroke-width="2.2" stroke-dasharray="7 3"/>'
           f'<path d="M{xv - 5:.1f} {top + 9:.1f}h10l-5 -9z" fill="{GREEN}"/>')
out.append(f'<text x="{px(.131):.1f}" y="222" fill="{GREEN}">vertical transition</text>'
           f'<text x="{px(.15):.1f}" y="{py(700, True):.1f}" fill="{RED}">state A</text>'
           f'<text x="{px(.131):.1f}" y="{py(4200, False):.1f}" fill="{BLUE}">state X</text>'
           f'<text x="{px(.1305):.1f}" y="{py(ex[0], False) + 4:.1f}" fill="{BLUE}">v = 0</text>'
           f'<text x="{px(.1535):.1f}" y="{py(ea[2], True) + 4:.1f}" fill="{RED}">v = 2</text>')
out.append('<g text-anchor="middle">' + "".join(f'<text x="{px(r):.1f}" y="354">{r:.2f}</text>' for r in (.1, .12, .14, .16))
           + '<text x="185" y="373">internuclear distance r (nm)</text>'
           '<text transform="translate(30 180) rotate(-90)">energy</text></g>')


def qx(v):
    return 412 + v * 33


def qy(f):
    return 336 - f * 300


out.append(f'<path d="M392 24V336H700' + "".join(f"M392 {qy(f / 5):.0f}h-4" for f in range(6)) + f'" fill="none" stroke="{INK}"/>')
for v in range(9):
    out.append(f'<rect x="{qx(v) - 11}" y="{qy(fco[v]):.1f}" width="11" height="{fco[v] * 300:.1f}" fill="{RED}"/>'
               f'<rect x="{qx(v) + 1}" y="{qy(fcn[v]):.1f}" width="10" height="{fcn[v] * 300:.1f}" fill="white" stroke="{BLUE}" stroke-width="1.5"/>'
               f'<text x="{qx(v)}" y="354" text-anchor="middle">{v}</text>')
out.append(f'<rect x="490" y="60" width="12" height="12" fill="{RED}"/><text x="510" y="71">CO: bond 0.0107 nm longer</text>'
           f'<rect x="490" y="84" width="12" height="12" fill="white" stroke="{BLUE}" stroke-width="1.5"/>'
           '<text x="510" y="95">CN: bond 0.0022 nm shorter</text>'
           '<text x="546" y="373" text-anchor="middle">vibrational number of the upper state</text>'
           '<text transform="translate(352 180) rotate(-90)" text-anchor="middle">Franck–Condon factor from v = 0</text><g text-anchor="end">'
           + "".join(f'<text x="384" y="{qy(f / 5) + 4:.0f}">{f / 5:.1f}</text>' for f in range(6)) + "</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
