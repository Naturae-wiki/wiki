"""Activation of cloud droplets and their growth to raindrops, at 5 degrees Celsius.

Left: equilibrium supersaturation over a droplet, s = A/r - B/r^3 (Koehler curve), for salt nuclei
of 1e-19, 1e-18 and 1e-17 kg, and for pure water (B = 0). Right: droplet radius against time by
condensation, r^2 = 2 G s t with s = 0.3 %, and by collection of smaller drops, dr/dt =
E w v / (4 rho), from 25 micrometres with E = 1 and w = 1 g/m^3; the fall speed v balances weight
against the Schiller-Naumann drag on a sphere.
Used by content/geophysics/atmosphere-and-ocean/cloud-physics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geophysics/atmosphere-and-ocean/cloud-droplet-growth.py
"""
from math import log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 700, 350
RHO, RV, T, SIGMA = 1000.0, 461.5, 278.15, 0.0756      # water, vapour, temperature, surface tension
A = 2 * SIGMA / (RHO * RV * T)
G_COND = 7.347e-11                                     # m^2/s, from the formula in the page
S_CLOUD, LWC, R_START = 0.003, 1e-3, 25e-6
MU, RHO_AIR, GRAV = 1.75e-5, 1.1, 9.81
Y0, Y1 = 290, 34


def koehler(r, mass):
    """Equilibrium supersaturation in percent; mass of salt (kg), two ions per formula unit."""
    b = 3 * 2 * mass * 0.018015 / (4 * pi * RHO * 0.05844)
    return 100 * (A / r - b / r**3), sqrt(3 * b / A)


def fall_speed(r):
    """Terminal speed (m/s) of a sphere of water of radius r in air."""
    stokes = 2 / 9 * r * r * RHO * GRAV / MU
    v = stokes
    for _ in range(100):
        v = (v + stokes / (1 + 0.15 * (2 * r * RHO_AIR * v / MU) ** 0.687)) / 2
    return v


def sx(r):
    return 62 + (log10(r) + 7.3) / 2.3 * 246


def sy(s):
    return Y0 - (s + 0.2) / 0.9 * (Y0 - Y1)


def gx(minutes):
    return 420 + minutes / 70 * 250


def gy(r):
    return Y0 - (log10(r) + 6) / 3.2 * (Y0 - Y1)


def curve(points, color, dash="", width=2.2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<g fill="none" stroke="{INK}"><path d="M62 {Y1}V{Y0}H308M420 {Y1}V{Y0}H670"/>',
       f'<path d="M62 {sy(0):.1f}H308" stroke-opacity="0.5"/>']
ticks = "".join(f"M{sx(r):.1f} {Y0}v5" for r in (1e-7, 1e-6, 1e-5))
ticks += "".join(f"M62 {sy(s / 5):.1f}h-5" for s in range(-1, 4))
ticks += "".join(f"M{gx(t):.1f} {Y0}v5" for t in range(0, 61, 20))
ticks += "".join(f"M420 {gy(r):.1f}h-5" for r in (1e-6, 1e-5, 1e-4, 1e-3))
out.append(f'<path d="{ticks}"/></g>')

radii = [10 ** (-7.3 + i * 2.3 / 110) for i in range(111)]
pure = [(sx(r), sy(koehler(r, 0)[0])) for r in radii if koehler(r, 0)[0] < 0.7]
out.append(curve(pure, INK, "5 4", 1.6))
for mass, color, dash in ((1e-19, RED, ""), (1e-18, BLUE, "9 3"), (1e-17, GREEN, "2 3")):
    pts = [(sx(r), sy(koehler(r, mass)[0])) for r in radii if koehler(r, mass)[0] > -0.2]
    out.append(curve(pts, color, dash))
    rc = koehler(1e-6, mass)[1]
    out.append(f'<circle cx="{sx(rc):.1f}" cy="{sy(koehler(rc, mass)[0]):.1f}" r="4" fill="{color}"/>')

out.append(curve([(gx(t / 4), gy(sqrt(2 * G_COND * S_CLOUD * t * 15))) for t in range(1, 281, 3)
                  if 2 * G_COND * S_CLOUD * t * 15 > 1e-12], BLUE, "7 4"))
t, r, path = R_START**2 / (2 * G_COND * S_CLOUD), R_START, []
while r < 1e-3:
    if len(path) == 0 or gy(path[-1][1]) - gy(r) > 3:
        path.append((t / 60, r))
    dr = r * 2e-3
    t += dr * 4 * RHO / (LWC * fall_speed(r))
    r += dr
path.append((t / 60, r))
out.append(curve([(gx(m), gy(q)) for m, q in path], RED, width=2.6))
out.append(f'<circle cx="{gx(path[0][0]):.1f}" cy="{gy(path[0][1]):.1f}" r="4" fill="{RED}"/>')

for v, lab in ((1e-7, "0.1"), (1e-6, "1"), (1e-5, "10")):
    out.append(text(sx(v), Y0 + 20, lab, INK, "middle"))
for s in range(-1, 4):
    out.append(text(53, sy(s / 5) + 5, f"{s / 5:.1f}".replace("-", "−"), INK, "end"))
for m in range(0, 61, 20):
    out.append(text(gx(m), Y0 + 20, str(m), INK, "middle"))
for v, lab in ((1e-6, "1"), (1e-5, "10"), (1e-4, "100"), (1e-3, "1000")):
    out.append(text(411, gy(v) + 5, lab, INK, "end"))
out.append(text(185, Y0 + 42, "droplet radius (μm)", INK, "middle"))
out.append(text(545, Y0 + 42, "time (minutes)", INK, "middle"))
for x, lab in ((18, "supersaturation (%)"), (368, "droplet radius (μm)")):
    out.append(f'<text transform="translate({x} 162) rotate(-90)" text-anchor="middle">{lab}</text>')
out.append(text(sx(2.6e-7), 60, "pure water (dashed)"))
out.append(text(sx(3.2e-7), sy(0.40), "salt, 10⁻¹⁹ kg", RED))
out.append(text(sx(8.5e-7), sy(0.155), "10⁻¹⁸ kg", BLUE))
out.append(text(sx(1.3e-6), sy(-0.07), "10⁻¹⁷ kg", GREEN))
out.append(text(gx(34), gy(1.5e-5), "condensation", BLUE))
out.append(text(gx(35), gy(1.0e-4), "collision and", RED, "end"))
out.append(text(gx(35), gy(1.0e-4) + 17, "coalescence", RED, "end"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
