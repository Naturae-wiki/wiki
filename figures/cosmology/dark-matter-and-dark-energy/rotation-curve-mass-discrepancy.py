"""Rotation curve of a Milky-Way-like galaxy: what visible matter predicts and what is observed.

Left: circular speed against radius. The visible matter (mass M_VIS in an exponential disk of
scale length R_D, treated as if it were spherical: an illustrative simplification) gives a speed
that falls as 1/sqrt(R) outside the disk, while the observed speed stays near V_OBS. The halo
curve is the extra contribution needed, v_halo^2 = V_OBS^2 - v_vis^2, plotted where the visible
matter alone falls short. Right: the corresponding enclosed masses M(<R) = v^2 R / G; the
visible mass saturates and the total keeps growing in proportion to R.
Used by content/cosmology/dark-matter-and-dark-energy/dark-matter-evidence.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/dark-matter-and-dark-energy/rotation-curve-mass-discrepancy.py
"""
from math import exp, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 300

G = 6.6743e-11           # m^3 kg^-1 s^-2
MSUN = 1.98892e30        # kg
KPC = 3.0856776e19       # m
M_VIS = 6e10             # solar masses of visible matter
R_D = 3.0                # kpc, scale length of the disk
V_OBS = 220.0            # km/s, observed flat part of the rotation curve
R_FLAT = 5.0             # kpc, radius beyond which the observed curve is drawn flat
R_MAX, V_MAX, M_MAX = 40.0, 280.0, 5.0   # axis limits (kpc, km/s, 1e11 solar masses)


def m_vis(r):
    """Visible mass inside radius r (solar masses), exponential disk in spherical approximation."""
    x = r / R_D
    return M_VIS * (1 - (1 + x) * exp(-x))


def v_vis(r):
    """Circular speed (km/s) due to the visible matter alone."""
    return sqrt(G * m_vis(r) * MSUN / (r * KPC)) / 1e3


def v_halo(r):
    return sqrt(max(V_OBS ** 2 - v_vis(r) ** 2, 0.0))


def m_tot(r):
    """Total mass (solar masses) inside r implied by the observed speed."""
    return (V_OBS * 1e3) ** 2 * r * KPC / G / MSUN


X0, X1, Y0, Y1 = 56, 318, 250, 30        # left plot frame
U0, U1 = 408, 664                        # right plot frame (same rows)


def px(r):
    return X0 + r / R_MAX * (X1 - X0)


def py(v):
    return Y0 - v / V_MAX * (Y0 - Y1)


def ux(r):
    return U0 + r / R_MAX * (U1 - U0)


def uy(m11):
    return Y0 - m11 / M_MAX * (Y0 - Y1)


def line(fx, fy, f, r_from, r_to, n=36):
    rs = [r_from + (r_to - r_from) * i / n for i in range(n + 1)]
    return " ".join(f"{fx(r):.0f},{fy(f(r)):.0f}" for r in rs)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']
# frames and ticks
t = "".join(f"M{px(r):.0f} {Y0}v4" for r in range(0, 41, 10))
t += "".join(f"M{X0} {py(v):.0f}h-4" for v in range(0, 281, 100))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{t}"/>')
t = "".join(f"M{ux(r):.0f} {Y0}v4" for r in range(0, 41, 10))
t += "".join(f"M{U0} {uy(m):.0f}h-4" for m in range(0, 6))
out.append(f'<path d="M{U0} {Y1}V{Y0}H{U1}{t}"/>')
# left curves
out.append(f'<polyline points="{line(px, py, lambda r: V_OBS, R_FLAT, R_MAX, 2)}" '
           f'stroke="{RED}" stroke-width="2.5"/>')
out.append(f'<polyline points="{line(px, py, v_vis, 0.3, R_MAX)}" stroke="{BLUE}" '
           f'stroke-width="2" stroke-dasharray="7 4"/>')
out.append(f'<polyline points="{line(px, py, v_halo, R_FLAT, R_MAX)}" stroke="{GREEN}" '
           f'stroke-width="2" stroke-dasharray="2 4"/>')
# right curves
r_cut = min(R_MAX, M_MAX * 1e11 / m_tot(1.0))   # stay inside the plot
out.append(f'<polyline points="{line(ux, uy, lambda r: m_tot(r) / 1e11, R_FLAT, r_cut, 2)}" '
           f'stroke="{RED}" stroke-width="2.5"/>')
out.append(f'<polyline points="{line(ux, uy, lambda r: m_vis(r) / 1e11, 0.0, R_MAX)}" '
           f'stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"/>')
out.append("</g>")
# markers at the Sun's radius
for r in (8.2,):
    out.append(f'<circle cx="{px(r):.0f}" cy="{py(V_OBS):.0f}" r="4" fill="{RED}"/>')
    out.append(f'<circle cx="{ux(r):.0f}" cy="{uy(m_tot(r) / 1e11):.0f}" r="4" fill="{RED}"/>')

out.append('<g text-anchor="middle">')
for r in range(0, 41, 10):
    out.append(f'<text x="{px(r):.0f}" y="{Y0 + 17}">{r}</text>')
    out.append(f'<text x="{ux(r):.0f}" y="{Y0 + 17}">{r}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 38}">radius R (kpc)</text>')
out.append(f'<text x="{(U0 + U1) // 2}" y="{Y0 + 38}">radius R (kpc)</text>')
out.append(f'<text transform="translate(14 {(Y0 + Y1) // 2}) rotate(-90)">circular speed (km/s)</text>')
out.append(f'<text transform="translate(372 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'enclosed mass (10¹¹ solar masses)</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for v in range(0, 281, 100):
    out.append(f'<text x="{X0 - 7}" y="{py(v) + 4:.0f}">{v}</text>')
for m in range(0, 6):
    out.append(f'<text x="{U0 - 7}" y="{uy(m) + 4:.0f}">{m}</text>')
out.append("</g>")
out.append(f'<text x="{px(14):.0f}" y="{py(V_OBS) - 9:.0f}" fill="{RED}">observed (flat)</text>')
out.append(f'<text x="{px(8.2) - 14:.0f}" y="{py(V_OBS) - 9:.0f}" fill="{RED}" text-anchor="end">Sun</text>')
out.append(f'<text x="{px(6):.0f}" y="{py(60):.0f}" fill="{BLUE}">visible matter only</text>')
out.append(f'<text x="{px(21):.0f}" y="{py(v_halo(21)) + 17:.0f}" fill="{GREEN}">dark halo needed</text>')
out.append(f'<text x="{ux(19):.0f}" y="{uy(m_tot(19) / 1e11) + 14:.0f}" fill="{RED}">total, from</text>')
out.append(f'<text x="{ux(19):.0f}" y="{uy(m_tot(19) / 1e11) + 29:.0f}" fill="{RED}">the observed speed</text>')
out.append(f'<text x="{ux(20):.0f}" y="{uy(M_VIS / 1e11) - 9:.0f}" fill="{BLUE}">visible matter</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
