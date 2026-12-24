"""Ionisation history of hydrogen and the last scattering of the cosmic microwave background.

Left: free electrons per hydrogen nucleus against redshift, from the Saha equation (equilibrium)
and from Peebles' rate equation for an effective three-level atom, integrated numerically.
Right: probability per unit redshift that a photon seen today last scattered at that redshift.
Parameters: T0 = 2.7255 K, h = 0.6766, matter 0.1424/h^2, baryons 0.02242/h^2, 24.5 % helium by
mass (taken as neutral), flat universe. Time runs to the right.
Used by content/cosmology/thermal-history/recombination.md.

Writes a small hand-built SVG (no matplotlib) next to this script. Needs numpy and scipy.
Run: python figures/cosmology/thermal-history/recombination-history.py
"""
from pathlib import Path

import numpy as np
from scipy.constants import G, c, e, hbar, k, m_e, pi
from scipy.integrate import solve_ivp

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
T0, HUB, B = 2.7255, 0.6766, 13.5984 * e
H100 = 1e5 / 3.0856775815e22
H0 = HUB * H100
RHO = 3 * H100**2 / (8 * pi * G)                       # critical density for h = 1
N_H0 = (1 - 0.245) * 0.02242 * RHO / 1.6735e-27        # hydrogen nuclei per m^3 today
OM = 0.1424 / HUB**2
OR = 7.5657e-16 * T0**4 / c**2 / (RHO * HUB**2) * 1.6918
SIGMA_T, TWO_PHOTON = 6.6524587e-29, 8.22
LYMAN = 2 * pi * hbar * c / (0.75 * B)


def hubble(z):
    return H0 * np.sqrt(OM * (1 + z) ** 3 + OR * (1 + z) ** 4 + 1 - OM - OR)


def states(t):
    return (m_e * k * t / (2 * pi * hbar**2)) ** 1.5


def saha(z):
    t = T0 * (1 + z)
    s = states(t) * np.exp(-B / (k * t)) / (N_H0 * (1 + z) ** 3)
    return 2 / (1 + np.sqrt(1 + 4 / s))


def slope(z, y):
    """dx/dz from Peebles' equation; the recombination coefficient is the usual fit."""
    x, t, n = y[0], T0 * (1 + z), N_H0 * (1 + z) ** 3
    alpha = 1.14e-19 * 4.309 * (t / 1e4) ** -0.6166 / (1 + 0.6703 * (t / 1e4) ** 0.53)
    beta = alpha * states(t) * np.exp(-B / 4 / (k * t))
    trap = LYMAN**3 / (8 * pi * hubble(z)) * n * (1 - x)
    share = (1 + trap * TWO_PHOTON) / (1 + trap * (TWO_PHOTON + beta))
    net = share * (alpha * n * x * x - beta * (1 - x) * np.exp(-0.75 * B / (k * t)))
    return [net / (hubble(z) * (1 + z))]


sol = solve_ivp(slope, (1650, 200), [saha(1650)], method="LSODA", rtol=1e-8, atol=1e-10,
                dense_output=True)
zs = np.arange(200, 1651, 1.0)
xs = sol.sol(zs)[0]
rate = xs * N_H0 * (1 + zs) ** 2 * SIGMA_T * c / hubble(zs)       # d(optical depth)/dz
tau = np.concatenate([[0], np.cumsum((rate[1:] + rate[:-1]) / 2)])
vis = rate * np.exp(-tau)
peak = zs[vis.argmax()]
print("peak", peak, "half maximum", zs[vis > vis.max() / 2][[0, -1]])

W, H, Y0, Y1 = 700, 340, 280, 34


def lx(z):
    return 74 + (1600 - z) / 1000 * 250


def ly(x):
    return Y0 + np.log10(x) / 4 * (Y0 - Y1) * -1 - (Y0 - Y1)


def rx(z):
    return 420 + (1400 - z) / 600 * 260


def ry(v):
    return Y0 - v / 5 * (Y0 - Y1)


def path(xy, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in xy)
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.3"{d}/>'


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
half = zs[vis > vis.max() / 2]
band = [z for z in zs if half[0] <= z <= half[-1]][::6]
poly = [(rx(half[-1]), Y0), (rx(half[0]), Y0)] + [(rx(z), ry(1e3 * vis[int(z) - 200])) for z in band]
out.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in poly)
           + f'" fill="{RED}" fill-opacity="0.15"/>')
out.append(f'<path d="M74 {Y1}V{Y0}H324M420 {Y1}V{Y0}H680'
           + "".join(f"M{lx(z):.1f} {Y0}v5" for z in (1500, 1200, 900, 600))
           + "".join(f"M{rx(z):.1f} {Y0}v5" for z in (1400, 1200, 1000, 800))
           + "".join(f"M74 {ly(10.0**i):.1f}h-5" for i in range(-4, 1))
           + "".join(f"M420 {ry(v):.1f}h-5" for v in range(0, 6))
           + f'" fill="none" stroke="{INK}"/>')
out.append(path([(lx(z), ly(sol.sol(z)[0])) for z in range(1600, 599, -15)], RED))
out.append(path([(lx(z), ly(saha(z))) for z in range(1600, 960, -10)], BLUE, "7 4"))
out.append(path([(rx(z), ry(1e3 * vis[z - 200])) for z in range(1400, 799, -8)], RED))
out.append(f'<path d="M{rx(peak):.1f} {Y0}V{ry(1e3 * vis.max()):.1f}" stroke="{INK}" stroke-dasharray="3 3"/>')
for z in (1500, 1200, 900, 600):
    out.append(text(lx(z), Y0 + 20, z, INK, "middle"))
for z in (1400, 1200, 1000, 800):
    out.append(text(rx(z), Y0 + 20, z, INK, "middle"))
for i, lab in enumerate(("1", "0.1", "0.01", "10⁻³", "10⁻⁴")):
    out.append(text(65, ly(10.0**-i) + 5, lab, INK, "end"))
for v in range(0, 6):
    out.append(text(411, ry(v) + 5, v, INK, "end"))
out += [text(199, Y0 + 42, "redshift z (time runs right)", INK, "middle"),
        text(550, Y0 + 42, "redshift z (time runs right)", INK, "middle"),
        '<text transform="translate(18 157) rotate(-90)" text-anchor="middle">free electrons per H nucleus</text>',
        '<text transform="translate(384 157) rotate(-90)" text-anchor="middle">last scattering per unit z (10⁻³)</text>',
        text(lx(1160), ly(0.42), "with real rates", RED),
        text(lx(1130), ly(0.0009), "equilibrium", BLUE, "end"),
        text(lx(1130), ly(0.0009) + 17, "(Saha)", BLUE, "end"),
        text(rx(peak) + 6, ry(0.3), f"peak {peak:.0f}"),
        text(rx(1390), 58, "fog"), text(rx(810), 58, "transparent", INK, "end"), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
