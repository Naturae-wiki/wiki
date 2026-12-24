"""Vibrational levels of HCl in a Morse well, and the fundamental infrared band at 300 K.

Left: Morse curve whose levels reproduce the measured constants w = 2990.95 and wx = 52.82 (1/cm)
of 1H35Cl, with its levels up to v = 12 and the harmonic parabola. Right: lines of the band v = 0 -> 1 from
the rotational constants B0 and B1, with thermal intensities; P branch dashed, R branch solid.
Used by content/atomic-molecular-optical-physics/molecules/vibrational-spectra.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/molecules/hcl-vibrational-spectrum.py
"""
from pathlib import Path

import numpy as np
from scipy.constants import c, e, h, k, physical_constants

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 330
WE, WX, RE = 2990.95, 52.82, 0.12746              # 1/cm, 1/cm, nm
NU0, B0, B1 = 2885.98, 10.4398, 10.1326           # band origin and rotational constants, 1/cm
EV = h * c * 100 / e                              # 1/cm -> eV
MU = 1.00782503 * 34.96885268 / 35.97667771 * physical_constants["atomic mass constant"][0]
KF = MU * (2 * np.pi * c * 100 * WE) ** 2         # force constant, N/m
DE = WE**2 / (4 * WX) * EV                        # Morse depth, eV
A = np.sqrt(KF / (2 * DE * e)) * 1e-9             # Morse width, 1/nm


def px(nm):
    return 52 + (nm - 0.07) / 0.23 * 262


def py(ev):
    return 270 - ev / 6 * 236


def qx(wn):
    return 372 + (wn - 2620) / 480 * 290


def qy(s):
    return 270 - s * 205


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}"><path d="M{px(.07)} 34V270H{px(.3):.0f}M{qx(2620)} 34V270H{qx(3100):.0f}'
       + "".join(f"M{px(.07)} {py(n):.1f}h-4" for n in range(7))
       + "".join(f"M{px(r):.1f} 270v4" for r in (.1, .15, .2, .25, .3))
       + "".join(f"M{qx(w):.1f} 270v4" for w in (2700, 2800, 2900, 3000, 3100)) + '"/>']
r = np.linspace(RE - np.log(1 + np.sqrt(6 / DE)) / A, 0.3, 90)
out.append('<polyline stroke-width="2" points="'
           + " ".join(f"{px(x):.1f},{py(DE * (1 - np.exp(-A * (x - RE))) ** 2):.1f}" for x in r) + '"/>')
half = np.sqrt(2 * 5.2 * e / KF) * 1e9
r = np.linspace(RE - half, RE + half, 41)
out.append(f'<polyline stroke="{RED}" stroke-width="1.5" stroke-dasharray="6 4" points="'
           + " ".join(f"{px(x):.1f},{py(KF * ((x - RE) * 1e-9) ** 2 / 2 / e):.1f}" for x in r) + '"/>')
g = [(WE * (v + .5) - WX * (v + .5) ** 2) * EV for v in range(13)]
seg = ""
for y in g:
    lo, hi = (RE - np.log(1 + s * np.sqrt(y / DE)) / A for s in (1, -1))
    seg += f"M{px(lo):.1f} {py(y):.1f}H{px(hi):.1f}"
out.append(f'<path d="{seg}" stroke="{BLUE}"/>')
out.append(f'<path d="M{px(.21):.1f} {py(DE):.1f}H{px(.3):.0f}" stroke-dasharray="1 3"/></g>')

# --- Right: P and R branches; intensity ~ nu (line strength) exp(-E_J / kT) ---
kt = k * 300 / (h * c * 100)
lines = [(NU0 + (B1 + B0) * m + (B1 - B0) * m * m, abs(m), m - 1 if m > 0 else -m) for m in range(-11, 12) if m]
inten = [nu * s * np.exp(-B0 * j * (j + 1) / kt) for nu, s, j in lines]
for name, color, dash, keep in (("P", RED, ' stroke-dasharray="4 2"', lambda x: x < NU0), ("R", BLUE, "", lambda x: x > NU0)):
    d = "".join(f"M{qx(l[0]):.1f} 270V{qy(i / max(inten)):.1f}" for l, i in zip(lines, inten) if keep(l[0]))
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="2"{dash}/>')
out.append(f'<path d="M{qx(NU0):.1f} 270V60" stroke="{INK}" stroke-dasharray="1 3"/>')
print("m, line:", [(l[2], round(l[0], 2)) for l in lines], "De", DE, "a", A)
out.append(f'<text x="{px(.215):.1f}" y="{py(DE) - 6:.1f}">Morse well depth</text>'
           f'<text x="{px(.192):.1f}" y="{py(5.75):.1f}" fill="{RED}">parabola</text>')
for v in (0, 1, 2, 12):
    hi = RE - np.log(1 - np.sqrt(g[v] / DE)) / A
    out.append(f'<text x="{max(px(hi) + 6, px(.162)):.1f}" y="{py(g[v]) + 4:.1f}" fill="{BLUE}">v = {v}</text>')
out.append('<g text-anchor="middle">')
out.append(f'<text x="{qx(NU0):.1f}" y="52">band origin</text>'
           f'<text x="{qx(2745):.1f}" y="82" fill="{RED}">P branch</text>'
           f'<text x="{qx(3040):.1f}" y="82" fill="{BLUE}">R branch</text>')
out += [f'<text x="{px(x):.1f}" y="288">{x:.2f}</text>' for x in (.1, .15, .2, .25, .3)]
out += [f'<text x="{qx(x):.1f}" y="288">{x}</text>' for x in (2700, 2800, 2900, 3000, 3100)]
out.append(f'<text x="{px(.19):.1f}" y="312">internuclear distance r (nm)</text>'
           f'<text x="{qx(2870):.1f}" y="312">wavenumber (cm⁻¹)</text>'
           f'<text transform="translate(16 152) rotate(-90)">energy (eV)</text>'
           f'<text transform="translate(358 152) rotate(-90)">relative absorption</text></g>')
out.append('<g text-anchor="end">'
           + "".join(f'<text x="{px(.07) - 8}" y="{py(n) + 4:.1f}">{n}</text>' for n in range(7)) + "</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
