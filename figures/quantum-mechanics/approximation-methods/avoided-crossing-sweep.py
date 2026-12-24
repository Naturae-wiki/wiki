"""A two-level system swept through an avoided crossing at three rates.

H = (hbar/2) [[a t, D], [D, -a t]], minimum gap hbar D. Left: instantaneous energies (solid) and the
energies without coupling (dashed). Right: probability of being in the instantaneous ground state,
from numerical integration of the Schrodinger equation started in the ground state, for three
values of eps = a/(2 D^2); the marks at the right edge are the Landau-Zener result 1 - exp(-pi/(4 eps)).
Used by content/quantum-mechanics/approximation-methods/adiabatic-approximation.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/approximation-methods/avoided-crossing-sweep.py
"""
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, Y0, Y1 = 740, 330, 265, 45
XL, WL, XR, WR = 45, 270, 405, 235
XMAX = 6.0                                 # both plots: a t / D from -XMAX to XMAX
CASES = [(0.1, GREEN, ""), (0.284, BLUE, "7 4"), (2.84, RED, "2 3")]


def text(x, y, s, colour=INK, anchor="middle", size=12):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def line(xs, ys, colour, dash="", width=2):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="{width}"{d}/>'


def ground(z):
    """Instantaneous ground state for a t / D = z."""
    return np.linalg.eigh(np.array([[z, 1.0], [1.0, -z]]) / 2)[1][:, 0]


def ground_probability(eps, zs):
    """Integrate in z = a t / D: i d(psi)/dz = [[z, 1], [1, -z]] psi / (4 eps)."""
    def rhs(z, y):
        return -1j / (4 * eps) * np.array([z * y[0] + y[1], y[0] - z * y[1]])
    start = -60.0
    sol = solve_ivp(rhs, (start, zs[-1]), ground(start).astype(complex), t_eval=zs,
                    method="DOP853", rtol=1e-8, atol=1e-10)
    return np.array([abs(ground(z) @ y) ** 2 for z, y in zip(zs, sol.y.T)])


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="DejaVu Sans, Verdana, sans-serif">']

# --- Left: levels ---
ym, sy = (Y0 + Y1) / 2, (Y0 - Y1) / 6.6
z = np.linspace(-XMAX, XMAX, 61)
lx = XL + (z + XMAX) / (2 * XMAX) * WL
xc = XL + WL / 2
for s in (1, -1):
    out.append(line([lx[0], lx[-1]], [ym + s * sy * 3, ym - s * sy * 3], INK, "4 4", 1))
out.append(line(lx, ym - sy * np.sqrt(z * z + 1) / 2, RED))
out.append(line(lx, ym + sy * np.sqrt(z * z + 1) / 2, BLUE, width=3))
out.append(f'<path d="M{XL} {Y1}V{Y0}H{XL + WL}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{xc} {ym - sy / 2 + 1:.1f}V{ym + sy / 2 - 1:.1f}" stroke="{GREEN}" stroke-width="3"/>')
out.append(text(XL + WL + 6, ym - 3, "smallest", GREEN, "end") + text(XL + WL + 6, ym + 12, "gap ħΔ", GREEN, "end"))
out.append(text(xc, ym - sy * 2.6, "excited state |+&gt;", RED))
out.append(text(xc, ym + sy * 2.4, "ground state |−&gt;", BLUE))
out.append(text(xc, 20, "instantaneous energies", size=13))
out.append(f'<text transform="translate(28 {ym:.0f}) rotate(-90)" text-anchor="middle" font-size="12" fill="{INK}">energy</text>')

# --- Right: probabilities ---
zs = np.linspace(-XMAX, XMAX, 121)


def rx(v):
    return XR + (v + XMAX) / (2 * XMAX) * WR


def ry(p):
    return Y0 - p * (Y0 - Y1)


for eps, colour, dash in CASES:
    p = ground_probability(eps, zs)
    final = 1 - np.exp(-np.pi / (4 * eps))
    out.append(line(rx(zs), ry(p), colour, dash, 2.2))
    out.append(f'<path d="M{XR + WR + 4} {ry(final):.1f}h12" stroke="{colour}" stroke-width="3"/>')
    out.append(text(XR + WR + 20, ry(final) + 4 - (3 if eps == 0.1 else 0), f"{final:.4f}" if eps == 0.1 else f"{final:.3f}", colour, "start"))
    print(eps, final, p[-1])
out.append(f'<path d="M{XR} {Y1 - 8}V{Y0}H{XR + WR}' + "".join(f"M{XR} {ry(q):.1f}h-5" for q in (0, 0.5, 1))
           + f'" fill="none" stroke="{INK}"/>')
for q in (0, 0.5, 1):
    out.append(text(XR - 9, ry(q) + 4, q, anchor="end"))
for x0, ww in ((XL, WL), (XR, WR)):
    for k in (-6, -3, 0, 3, 6):
        x = x0 + (k + XMAX) / (2 * XMAX) * ww
        out.append(f'<path d="M{x:.1f} {Y0}v5" stroke="{INK}"/>' + text(x, Y0 + 19, str(k).replace("-", "−")))
    out.append(text(x0 + ww / 2, Y0 + 42, "sweep parameter αt/Δ"))
out.append(text(XR + WR / 2, 20, "probability of the instantaneous ground state", size=13))
out.append(text(rx(-5.8), ry(0.42), "ε = 0.1 (solid)", GREEN, "start", 11))
out.append(text(rx(-5.8), ry(0.33), "ε = 0.284 (dashed)", BLUE, "start", 11))
out.append(text(rx(-5.8), ry(0.24), "ε = 2.84 (dotted)", RED, "start", 11))
out.append(text(XR + WR + 28, ry(0.6), "final", INK) + text(XR + WR + 28, ry(0.6) + 15, "values", INK))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
