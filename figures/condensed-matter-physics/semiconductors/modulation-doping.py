"""Electrons at a GaAs/AlGaAs interface with donors only in the AlGaAs (modulation doping).

Left: conduction-band edge from a self-consistent Schroedinger-Poisson calculation at T = 0 for
3.0e15 electrons per square metre and 0.5e15 residual ionized acceptors, the two lowest levels, the
Fermi energy and the density along z. Right: density against the thickness of the undoped
spacer, from the balance of energies for 1e24 donors per cubic metre.
Used by content/condensed-matter-physics/semiconductors/two-dimensional-electron-gas.md.

Run: python figures/condensed-matter-physics/semiconductors/modulation-doping.py  (needs scipy)
"""
import re
from math import pi
from pathlib import Path

import numpy as np
from scipy.linalg import eigh_tridiagonal

W, H = 660, 330
Y0, Y1 = 278, 24
INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript: smaller and lower, then back to the line."""
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3">&#8203;</tspan>'


def label_width(s):
    """Rough width in pixels of a 12 px label that contains tspans."""
    small = sum(len(t) for t in re.findall(r'font-size="9">([^<]*)<', s))
    plain = re.sub(r"<[^>]*>|&#8203;", "", s)
    return 0.6 * 12 * (len(plain) - 0.45 * sum(c in " ,.()/|ijlt:" for c in plain) - 0.25 * small)


def text(x, y, s, color=INK, anchor="start", extra=""):
    if "<" in s and anchor != "start":      # some viewers misplace anchored text with tspans
        x -= label_width(s) / (2 if anchor == "middle" else 1)
        anchor = "start"
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def path(d, color=INK, width=1.0, dash="", fill="none", opacity=1):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    style += f' fill-opacity="{opacity}"' if opacity < 1 else ""
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>'


def curve(points, color=INK, width=2.0, dash=""):
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def rotated(x, y, s):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate(-90)">{text(0, 0, s, anchor="middle")}</g>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']

HB = 0.0380998                       # hbar^2 / 2 m_e in eV nm^2
Q = 18.0951                          # e / epsilon_0 in V nm
EPS, EPS_A = 12.8, 12.0              # relative permittivity of GaAs and of the AlGaAs
M, M_A, DEC = 0.067, 0.092, 0.261    # masses in units of m_e, band offset in eV
N_A, N_D, DONOR = 0.5e-3, 1e-3, 0.006  # acceptors per nm^2, donors per nm^3, donor depth in eV
G = M / (2 * pi * HB)                # density of states per nm^2 and eV


def well(n):
    """Self-consistent band edge, levels, densities and Fermi energy for n electrons per nm^2."""
    z = np.linspace(-25, 120, 2901)
    d = z[1] - z[0]
    inv = 1 / np.where(z < 0, M_A, M)
    mid = (inv[1:] + inv[:-1]) / 2
    kin = HB / d**2 * (np.append(mid, mid[-1]) + np.insert(mid, 0, mid[0]))
    rho = np.exp(-((z - 8) / 6) ** 2) * (z > 0)
    rho /= rho.sum() * d
    band = None
    for _ in range(60):
        field = Q / EPS * np.where(z < 0, n + N_A, n * (1 - np.cumsum(rho) * d) + N_A)
        new = np.cumsum(field) * d
        new -= new[np.argmin(abs(z))]
        band = new if band is None else 0.7 * band + 0.3 * new
        edge = band + np.where(z < 0, DEC, 0)
        e, v = eigh_tridiagonal(edge + kin, -HB / d**2 * mid, select="i", select_range=(0, 1))
        p = v**2 / d
        fermi, n2 = e[0] + n / G, 0
        if fermi > e[1]:
            fermi = (n / G + e[0] + e[1]) / 2
            n2 = (fermi - e[1]) * G
        rho = (p[:, 0] * (n - n2) + p[:, 1] * n2) / n
    return z, edge, e, rho, fermi


def spacer(n):
    """Spacer thickness (nm) for which n electrons per nm^2 are transferred."""
    rest = DEC - DONOR - well(n)[4] - Q * (n + N_A) ** 2 / (2 * EPS_A * N_D)
    return rest * EPS_A / (Q * (n + N_A))


z, edge, levels, rho, fermi = well(3e-3)
d0 = spacer(3e-3)
w0 = (3e-3 + N_A) / N_D              # width of the ionized layer


def x(zz):
    return 55 + (zz + 46) / 88 * 270


def y(e):
    return Y0 - e / 0.28 * (Y0 - Y1)


# --- Left: band diagram ---
top = DEC - Q / EPS_A * (3e-3 + N_A) * d0
curv = Q / EPS_A * N_D / 2
out.append(f'<rect x="{x(-46):.1f}" y="{Y1}" width="{x(-d0) - x(-46):.1f}" height="{Y0 - Y1}" fill="{RED}" opacity="0.13"/>')
out.append(path(f"M55 {Y1}V{Y0}H325" + "".join(f"M55 {y(e):.1f}h-4" for e in (0, .05, .1, .15, .2, .25))
                + "".join(f"M{x(t):.1f} {Y0}v4" for t in (-40, -20, 0, 20, 40))))
dens = [(x(a), y(levels[0] + 0.9 * b)) for a, b in zip(z[::12], rho[::12]) if -4 < a < 31]
base = f"L{dens[-1][0]:.1f} {y(levels[0]):.1f}L{dens[0][0]:.1f} {y(levels[0]):.1f}Z"
out.append(path("M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in dens) + base, BLUE, 1, "", BLUE, 0.25))
left = [(x(-d0 - w0 - 1), y(top - curv * w0**2))]
left += [(x(-d0 - s), y(top - curv * (w0**2 - (w0 - s) ** 2))) for s in np.linspace(w0, 0, 6)]
left += [(x(0), y(DEC)), (x(0), y(0))]
right = [(x(a), y(b)) for a, b in zip(z[500::20], edge[500::20]) if 0 <= a <= 42]
out.append(curve(left + right, INK, 2))
out.append(path(f"M{x(-46):.1f} {y(fermi):.1f}H{x(42):.1f}", RED, 1.6, "7 4"))
out.append(path(f"M{x(0):.1f} {y(levels[1]):.1f}H{x(24):.1f}", GREEN, 1.6, "2 3"))
for e in (0, 50, 100, 150, 200, 250):
    out.append(text(48, y(e / 1000) + 4, str(e), anchor="end"))
for t in (-40, -20, 0, 20, 40):
    out.append(text(x(t), Y0 + 17, str(t).replace("-", "−"), anchor="middle"))
out.append(text(190, Y0 + 38, f"distance from the interface {it('z')} (nm)", anchor="middle"))
out.append(rotated(14, 150, "electron energy (meV)"))
out.append(text(x(-46), 15, "donors", RED))
out.append(text(x(-17), 15, "spacer", anchor="middle"))
out.append(text(x(22), 15, "GaAs", anchor="middle"))
out.append(text(x(42), y(fermi) + 20, f"{it('E')}{sub('F')} = {fermi * 1000:.0f}", RED, "end"))
out.append(text(x(24), y(0.074), f"{it('E')}{sub('2')} = {levels[1] * 1000:.0f}", GREEN))
out.append(text(x(9), y(0.013), f"{it('E')}{sub('1')} = {levels[0] * 1000:.0f}, density", BLUE))

# --- Right: density against spacer ---


def xs(s):
    return 400 + (s - 20) / 80 * 230


def yn(n):
    return Y0 - n / 5.5 * (Y0 - Y1)


ns = np.array([5.1, 4.7, 4.3, 3.9, 3.5, 3.2, 3.0, 2.8, 2.5, 2.2, 1.9, 1.6, 1.3, 1.1, 1.0, .95])
pts = [(xs(s), yn(n)) for n, s in ((n, spacer(n * 1e-3)) for n in ns) if 20 <= s <= 100]
out.append(path(f"M400 {Y1}V{Y0}H630" + "".join(f"M400 {yn(n):.1f}h-4" for n in range(6))
                + "".join(f"M{xs(s)} {Y0}v4" for s in (20, 40, 60, 80, 100))))
out.append(curve(pts, BLUE, 2.2))
out.append(f'<circle cx="{xs(d0):.1f}" cy="{yn(3):.1f}" r="4.5" fill="{RED}"/>')
out.append(text(xs(d0) + 9, yn(3) - 4, f"left panel: {d0:.0f} nm", RED))
for n in range(6):
    out.append(text(392, yn(n) + 4, str(n), anchor="end"))
for s in (20, 40, 60, 80, 100):
    out.append(text(xs(s), Y0 + 17, str(s), anchor="middle"))
out.append(text(515, Y0 + 38, f"thickness of the spacer {it('d')} (nm)", anchor="middle"))
out.append(rotated(372, 150, f"electrons per area {it('n')} (10¹⁵ m⁻²)"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
