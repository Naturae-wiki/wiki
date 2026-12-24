"""Rotational levels of carbon monoxide and its absorption spectrum at two temperatures.

Left: levels B J(J+1) with the allowed transitions between neighbours. Right: integrated absorption
of each line J -> J+1, proportional to nu (J+1) [exp(-E_J/kT) - exp(-E_(J+1)/kT)] / Z, at 300 K and
at 10 K; each set is normalized to its strongest line.
Used by content/atomic-molecular-optical-physics/molecules/rotational-spectra.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/molecules/co-rotational-spectrum.py
"""
from pathlib import Path

import numpy as np
from scipy.constants import c, h, k

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 330
B, D = 57.635968e9, 183.5e3                       # constants of 12C16O in its lowest vibration, Hz


def level(j):
    """Rotational term F(J) in Hz."""
    return B * j * (j + 1) - D * (j * (j + 1)) ** 2


def absorption(t, jmax=32):
    """Line positions (1/cm) and relative integrated absorptions of J -> J+1."""
    j = np.arange(jmax)
    nu = level(j + 1) - level(j)
    s = nu * (j + 1) * (np.exp(-h * level(j) / k / t) - np.exp(-h * level(j + 1) / k / t))
    return nu / c / 100, s / s.max()


def py(j):
    return 270 - j * (j + 1) / 32 * 236


def qx(wn):
    return 290 + wn / 125 * 370


def qy(s):
    return 270 - s * 205


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<path d="M56 34V270' + "".join(f"M56 {270 - n / 32 * 236:.1f}h-4" for n in range(0, 31, 10))
       + f'M290 34V270H{qx(125):.0f}' + "".join(f"M{qx(w):.1f} 270v4" for w in range(0, 121, 20))
       + "".join(f"M290 {qy(s):.1f}h-4" for s in (0, .5, 1)) + f'" fill="none" stroke="{INK}"/>',
       '<path d="' + "".join(f"M80 {py(j):.1f}h90" for j in range(6)) + f'" stroke="{INK}" stroke-width="2"/>']
ar = ""
for j in range(5):
    x = 95 + 15 * j
    ar += f"M{x} {py(j):.1f}V{py(j + 1) + 2:.1f}l-3 5m3 -5l3 5"
out.append(f'<path d="{ar}" fill="none" stroke="{BLUE}" stroke-width="1.4"/>')
for j in range(6):
    out.append(f'<text x="176" y="{py(j) + (6 if j == 0 else 4):.1f}">J = {j}</text>')
for j in range(5):
    out.append(f'<text x="{101 + 15 * j}" y="{(py(j) + py(j + 1)) / 2 + 6:.1f}" fill="{BLUE}">{2 * (j + 1)}B</text>')
nu, s = absorption(300)
out.append('<path d="' + "".join(f"M{qx(a):.1f} 270V{qy(b):.1f}" for a, b in zip(nu, s) if a < 124)
           + f'" stroke="{BLUE}" stroke-width="2"/>')
nu, s = absorption(10)
for a, b in zip(nu, s):
    if b > 0.01:
        out.append(f'<path d="M{qx(a) - 2:.1f} 270V{qy(b):.1f}" stroke="{RED}" stroke-width="1.5" stroke-dasharray="4 2"/>'
                   f'<circle cx="{qx(a) - 2:.1f}" cy="{qy(b):.1f}" r="3.5" fill="{RED}"/>')
out.append(f'<text x="{qx(10):.1f}" y="52" fill="{RED}">10 K (dashed, dots)</text>'
           f'<text x="{qx(72):.1f}" y="70" fill="{BLUE}">300 K (solid)</text>')
out.append('<g text-anchor="middle">')
out += [f'<text x="{qx(w):.1f}" y="288">{w}</text>' for w in range(0, 121, 20)]
out.append(f'<text x="{qx(62):.1f}" y="312">wavenumber of the line (cm⁻¹)</text>'
           f'<text transform="translate(16 152) rotate(-90)">energy / B</text>'
           f'<text transform="translate(248 152) rotate(-90)">absorption / strongest line</text></g>')
out.append('<g text-anchor="end">')
out += [f'<text x="48" y="{270 - n / 32 * 236 + 4:.1f}">{n}</text>' for n in range(0, 31, 10)]
out += [f'<text x="282" y="{qy(s) + 4:.1f}">{s:g}</text>' for s in (0, .5, 1)]
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
