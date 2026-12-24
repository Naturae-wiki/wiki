"""The five levels of a p^2 configuration from LS coupling to jj coupling.

Energies are the eigenvalues of electrostatic repulsion (parameter F2) plus spin-orbit coupling
(parameter zeta) in the p^2 states, in units of 15 F2 + 3 zeta, the sum of the total spreads that
each interaction would produce alone. Horizontal axis: t = 3 zeta / (15 F2 + 3 zeta).
Markers: measured levels of carbon (2p^2) and lead (6p^2) from the NIST tables, with zeta and F2
taken from the 3P splitting and the 3P-1D gap (carbon) or from a least-squares fit (lead).
Used by content/atomic-molecular-optical-physics/many-electron-atoms/jj-coupling.md.

Writes a small hand-built SVG (no matplotlib) next to this script and prints the lead fit.
Run: python figures/atomic-molecular-optical-physics/many-electron-atoms/p2-ls-to-jj.py
"""
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
CARBON = np.array([0, 16.417, 43.413, 10192.657, 21648.030])     # J = 0, 1, 2, 2, 0 (cm^-1)
LEAD = np.array([0, 7819.263, 10650.327, 21457.798, 29466.830])  # J = 0, 1, 2, 2, 0 (cm^-1)
JS = (0, 1, 2, 2, 0)


def levels(f2, z):
    """Energies of the five levels, in the order J = 0, 1, 2, 2, 0, without the common F0."""
    j0 = np.linalg.eigvalsh([[-5 * f2 - z, 2**0.5 * z], [2**0.5 * z, 10 * f2]])
    j2 = np.linalg.eigvalsh([[-5 * f2 + z / 2, z / 2**0.5], [z / 2**0.5, f2]])
    return np.array([j0[0], -5 * f2 - z / 2, j2[0], j2[1], j0[1]])


def misfit(p):
    e = levels(*p)
    return (e - e[0] - LEAD)[1:]


F2_PB, Z_PB = least_squares(misfit, [1000, 7000], x_scale=[1000, 7000]).x
Z_C = 2 * CARBON[2] / 3                            # 3P width = 3A, A = zeta / 2
F2_C = (CARBON[3] - (3 * CARBON[1] + 5 * CARBON[2]) / 9) / 6
print(f"lead: F2 = {F2_PB:.0f}, zeta = {Z_PB:.0f}, levels", np.round(misfit([F2_PB, Z_PB]) + LEAD[1:]))
print(f"carbon: F2 = {F2_C:.0f}, zeta = {Z_C:.1f}")

W, H, TOP, BOT = 680, 340, 30, 290
X0, X1 = 150, 520


def px(t):
    return X0 + t * (X1 - X0)


def py(e):
    return BOT - (e + 0.72) / 1.45 * (BOT - TOP)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


STYLE = {0: (RED, ""), 1: (GREEN, "2 3"), 2: (BLUE, "8 4")}
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">', f'<path d="M{X0} {TOP}V{BOT}H{X1}V{TOP}']
out[-1] += "".join(f"M{px(t):.1f} {BOT}v4" for t in (0, 0.25, 0.5, 0.75, 1)) + '"/>'
ts = np.linspace(0, 1, 41)
curves = np.array([levels((1 - t) / 15, t / 3) for t in ts])
for k, j in enumerate(JS):
    color, dash = STYLE[j]
    pts = " ".join(f"{px(t):.1f},{py(e):.1f}" for t, e in zip(ts, curves[:, k]))
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2"{style}/>')
marks = []
for f2, z, data in ((F2_C, Z_C, CARBON), (F2_PB, Z_PB, LEAD)):
    unit = 15 * f2 + 3 * z
    t = 3 * z / unit
    shift = np.mean(levels(f2, z) - data)        # the common zero of energy is free
    print(f"t = {t:.4f}")
    for e in (data + shift) / unit:
        marks.append(f'<circle cx="{px(t):.1f}" cy="{py(e):.1f}" r="4.5" fill="{INK}"/>')
    if t > 0.1:
        out.append(f'<path d="M{px(t):.1f} {TOP}V{BOT}" stroke-dasharray="1 4"/>')
        tpb = t
out.append("</g>")
out += marks
out.append('<g text-anchor="middle">')
for t in (0, 0.25, 0.5, 0.75, 1):
    out.append(f'<text x="{px(t):.1f}" y="{BOT + 17}">{t:g}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{BOT + 38}">t = 3ζ / (15F₂ + 3ζ)'
           f'</text>')
out.append(f'<text x="{X0}" y="18">carbon, LS limit</text><text x="{px(tpb):.1f}" y="18">lead</text>'
           f'<text x="{X1 + 24}" y="18">jj limit</text>')
out.append("</g>")
for e, lab in ((-1 / 3, "³P"), (1 / 15, "¹D"), (2 / 3, "¹S")):
    out.append(f'<text x="{X0 - 12}" y="{py(e) + 4:.1f}" text-anchor="end">{lab}</text>')
for e, lab in ((-2 / 3, "(1/2, 1/2)"), (-1 / 6, "(1/2, 3/2)"), (1 / 3, "(3/2, 3/2)")):
    out.append(f'<text x="{X1 + 10}" y="{py(e) + 4:.1f}">{lab}</text>')
out.append(f'<text transform="translate(100 {(TOP + BOT) / 2}) rotate(-90)" text-anchor="middle">'
           f'energy / (15F₂ + 3ζ)</text>')
for i, j in enumerate((0, 1, 2)):
    color, dash = STYLE[j]
    yy = 112 + 20 * i
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M596 {yy - 4}h28" stroke="{color}" stroke-width="2"{style}/>'
               f'<text x="630" y="{yy}">{it("J")} = {j}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
