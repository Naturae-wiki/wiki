"""Accretion disk: how matter moves in and angular momentum out, and the light it emits.

Left: a disk seen from above; an inner ring turns faster than its outer neighbour, so friction
brakes the inner one and pushes the outer one. Right: computed spectra (nu L_nu against photon
energy) of thin steady disks round 10 and 10^8 solar masses, shining at a tenth of the Eddington
luminosity: a sum of blackbody rings with T(r) from the page, between 6GM/c^2 and 1000 times that.
Used by content/astrophysics/compact-objects/accretion.md.
Run: python figures/astrophysics/compact-objects/accretion-disk-torque-and-spectrum.py
"""
from math import cos, exp, log10, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 330
G, C, SIGMA, KB, HP = 6.6743e-11, 2.998e8, 5.6704e-8, 1.3807e-23, 6.6261e-34
MSUN, EV, L_EDD = 1.989e30, 1.6022e-19, 1.257e31  # L_EDD per solar mass, W
X0, X1, Y0, Y1 = 385, 645, 270, 45  # right plot
LX0, LX1, LY0, LY1 = -1, 4.3, -3.0, 0.0  # decades of eV; decades of fraction of L

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="start", color=INK):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def head(x, y, angle, color):
    out.append(f'<path d="M0 0l-11 -5v10z" fill="{color}" '
               f'transform="translate({x:.1f} {y:.1f}) rotate({angle:.0f})"/>')


def arc(cx, cy, r, a1, a2, color, width):
    """Anticlockwise arc from angle a1 to a2 (degrees), with an arrowhead at a2."""
    p = [(cx + r * cos(radians(a)), cy - r * sin(radians(a))) for a in (a1, a2 - 600 / r / pi / 2)]
    out.append(f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f}A{r} {r} 0 {int(a2 - a1 > 180)} 0 '
               f'{p[1][0]:.1f} {p[1][1]:.1f}" fill="none" stroke="{color}" stroke-width="{width}"/>')
    head(cx + r * cos(radians(a2)), cy - r * sin(radians(a2)), -a2 - 90, color)


# --- Left: two neighbouring rings ---
cx, cy = 125, 165
for r in (110, 80, 50):
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-dasharray="2 3"/>')
out.append(f'<circle cx="{cx}" cy="{cy}" r="13" fill="{INK}"/>')
arc(cx, cy, 65, 100, 250, INK, 3)
arc(cx, cy, 95, 145, 205, INK, 3)
# gas moving in, angular momentum moving out
out.append(f'<path d="M{cx + 170} {cy + 22}H{cx + 45}" stroke="{RED}" stroke-width="2.5"/>')
head(cx + 35, cy + 22, 180, RED)
out.append(f'<path d="M{cx + 40} {cy - 22}H{cx + 160}" stroke="{BLUE}" stroke-width="2.5" '
           f'stroke-dasharray="7 4"/>')
head(cx + 172, cy - 22, 0, BLUE)
text(cx + 162, cy + 44, "gas moves in", "middle", RED)
text(cx + 162, cy - 66, "angular", "middle", BLUE)
text(cx + 162, cy - 50, "momentum", "middle", BLUE)
text(cx + 162, cy - 34, "out", "middle", BLUE)
text(cx, 30, "disk seen from above", "middle")
text(cx, 300, "long arrow: fast inner ring", "middle")
text(cx, 318, "short arrow: slower outer ring", "middle")


# --- Right: spectra ---
def spectrum(mass, energies):
    """nu L_nu / L at the photon energies (eV) for a disk of 0.1 L_EDD (Newtonian thin disk)."""
    m = mass * MSUN
    r_in = 6 * G * m / C**2
    mdot = 0.1 * L_EDD * mass * 2 * r_in / (G * m)  # L = G m mdot / 2 r_in
    n, vals = 400, []
    rings = []
    for i in range(n):
        x = 1000 ** ((i + 0.5) / n)
        r = x * r_in
        t = (3 * G * m * mdot / (8 * pi * SIGMA * r**3) * (1 - 1 / sqrt(x))) ** 0.25
        rings.append((r, t, r * (1000 ** (1 / n) - 1)))
    for e in energies:
        nu, s = e * EV / HP, 0.0
        for r, t, dr in rings:
            y = e * EV / (KB * t)
            if y < 200:
                s += 2 * 2 * pi * r * dr * pi * 2 * HP * nu**3 / C**2 / (exp(y) - 1)
        vals.append(nu * s / (0.1 * L_EDD * mass))
    return vals


def px(d):
    return X0 + (d - LX0) / (LX1 - LX0) * (X1 - X0)


def py(d):
    return Y0 - (d - LY0) / (LY1 - LY0) * (Y0 - Y1)


ds = [LX0 + i * (LX1 - LX0) / 60 for i in range(61)]
for mass, color, dash in ((10, RED, ""), (1e8, BLUE, ' stroke-dasharray="7 4"')):
    vals = spectrum(mass, [10**d for d in ds])
    pts = [f"{px(d):.1f},{py(log10(v)):.1f}" for d, v in zip(ds, vals) if v > 10**LY0]
    out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="2.2"{dash}/>')
    k = max(range(61), key=lambda i: vals[i])
    print(mass, "peak at %.3g eV, value %.3g" % (10 ** ds[k], vals[k]))
ticks = "".join(f"M{px(d):.1f} {Y0}v5" for d in range(-1, 5))
ticks += "".join(f"M{X0} {py(d):.1f}h-5" for d in range(-3, 1))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
for d, s in zip(range(-1, 5), ("0.1", "1", "10", "100", "1000", "10⁴")):
    text(px(d), Y0 + 20, s, "middle")
for d, s in zip(range(-3, 1), ("0.001", "0.01", "0.1", "1")):
    text(X0 - 8, py(d) + 5, s, "end")
text((X0 + X1) / 2, Y0 + 42, "photon energy (eV)", "middle")
text(X0 - 40, 24, "power per e-fold of energy / total power")
text(px(0.7), py(-0.15), "10⁸ Suns", "middle", BLUE)
text(px(3.0), py(-0.15), "10 Suns", "middle", RED)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
