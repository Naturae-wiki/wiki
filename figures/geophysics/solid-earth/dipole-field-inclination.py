"""The Earth's main field as a centred dipole, and what a compass sees at each latitude.

Left: field lines of a dipole in a meridian plane, r = L sin^2(theta), for a few values of L
(in Earth radii); the dipole points from north to south inside the Earth, so outside the field
runs from the southern hemisphere to the northern one. Right: for the dipole moment of 2020,
7.71e22 A m^2, the inclination I of the field (tan I = 2 tan of the geomagnetic latitude, solid)
and its strength at the surface (dashed, right axis), against geomagnetic latitude.
Used by content/geophysics/solid-earth/geomagnetism.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geophysics/solid-earth/dipole-field-inclination.py
"""
from math import asin, atan, cos, degrees, pi, radians, sin, sqrt, tan
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 320
MU0_4PI = 1e-7               # mu_0 / (4 pi) in T m / A
M_DIP = 7.71e22              # dipole moment, A m^2 (IGRF-13, 2020)
R_E = 6.371e6                # mean Earth radius, m
B0 = MU0_4PI * M_DIP / R_E**3  # equatorial surface field, T
# Right plot frame.
PX0, PX1, PY0, PY1 = 395, 600, 270, 40


def lx(lat):
    """Geomagnetic latitude in degrees -> pixel column."""
    return PX0 + lat / 90 * (PX1 - PX0)


def ly(i_deg):
    """Inclination in degrees (0 to 90) -> pixel row."""
    return PY0 - i_deg / 90 * (PY0 - PY1)


def by(b_ut):
    """Field strength in microtesla (0 to 70) -> pixel row."""
    return PY0 - b_ut / 70 * (PY0 - PY1)


def main():
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    # Left: field lines around the Earth, Earth radius 48 px, centre (175, 160).
    cx, cy, re = 175, 160, 48
    for L in (1.5, 2.2, 3.2):
        for side in (1, -1):
            pts = []
            th0 = 0.0 if L <= 1 else asin(sqrt(1 / L))
            n = 60
            for k in range(n + 1):
                th = th0 + (pi - 2 * th0) * k / n
                r = L * sin(th) ** 2 * re
                pts.append(f"{cx + side * r * sin(th):.0f},{cy - r * cos(th):.0f}")
            s.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{BLUE}" stroke-width="1.4"/>')
            # Arrow at the equator crossing, pointing north (upwards on the page).
            xe = cx + side * L * re
            s.append(f'<path d="M{xe:.0f} {cy - 7}l-4 8h8z" fill="{BLUE}"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{re}" fill="{OCHRE}" fill-opacity="0.3" stroke="{INK}" stroke-width="1.5"/>')
    # Dipole arrow inside, pointing south.
    s.append(f'<line x1="{cx}" y1="{cy - 24}" x2="{cx}" y2="{cy + 16}" stroke="{RED}" stroke-width="3"/>')
    s.append(f'<path d="M{cx} {cy + 26}l-6 -11h12z" fill="{RED}"/>')
    s.append(f'<text x="{cx + 8}" y="{cy + 4}" fill="{RED}" font-style="italic">m</text>')
    s.append(f'<line x1="{cx}" y1="{cy - re - 92}" x2="{cx}" y2="{cy + re + 92}" stroke="{INK}" '
             f'stroke-dasharray="4 4"/>')
    s.append(f'<text x="{cx}" y="17" text-anchor="middle">geomagnetic north</text>')
    s.append(f'<text x="{cx}" y="{H - 5}" text-anchor="middle">geomagnetic south</text>')
    # Right: inclination and field strength.
    s.append(f'<path d="M{PX0} {PY1}V{PY0}H{PX1}V{PY1}" fill="none" stroke="{INK}"/>')
    for lat in range(0, 91, 30):
        x = lx(lat)
        s.append(f'<line x1="{x:.0f}" y1="{PY0}" x2="{x:.0f}" y2="{PY0 + 5}" stroke="{INK}"/>')
        s.append(f'<text x="{x:.0f}" y="{PY0 + 19}" text-anchor="middle">{lat}°</text>')
    s.append(f'<text x="{(PX0 + PX1) // 2}" y="{PY0 + 38}" text-anchor="middle">geomagnetic latitude</text>')
    for i in range(0, 91, 30):
        y = ly(i)
        s.append(f'<line x1="{PX0 - 5}" y1="{y:.0f}" x2="{PX0}" y2="{y:.0f}" stroke="{INK}"/>')
        s.append(f'<text x="{PX0 - 8}" y="{y + 4:.0f}" text-anchor="end">{i}°</text>')
    for b in range(0, 71, 20):
        y = by(b)
        s.append(f'<line x1="{PX1}" y1="{y:.0f}" x2="{PX1 + 5}" y2="{y:.0f}" stroke="{INK}"/>')
        s.append(f'<text x="{PX1 + 8}" y="{y + 4:.0f}">{b}</text>')
    s.append(f'<text x="{PX0 - 8}" y="{PY1 - 12}" text-anchor="middle" fill="{RED}">inclination</text>')
    s.append(f'<text x="{PX1 + 12}" y="{PY1 - 12}" text-anchor="middle" fill="{BLUE}">field, μT</text>')
    inc, mag = [], []
    for k in range(91):
        lat = radians(k)
        inc.append(f"{lx(k):.0f},{ly(degrees(atan(2 * tan(lat))) if k < 90 else 90):.0f}")
        mag.append(f"{lx(k):.0f},{by(B0 * 1e6 * sqrt(1 + 3 * sin(lat) ** 2)):.0f}")
    s.append(f'<polyline points="{" ".join(inc)}" fill="none" stroke="{RED}" stroke-width="2"/>')
    s.append(f'<polyline points="{" ".join(mag)}" fill="none" stroke="{BLUE}" stroke-width="2" '
             f'stroke-dasharray="7 4"/>')
    # Mark the worked example: latitude 45 degrees.
    i45 = degrees(atan(2.0))
    s.append(f'<circle cx="{lx(45):.0f}" cy="{ly(i45):.0f}" r="4" fill="{RED}"/>')
    s.append(f'<text x="{lx(45) - 6:.0f}" y="{ly(i45) - 8:.0f}" text-anchor="end" fill="{RED}">{i45:.1f}°</text>')
    b45 = B0 * 1e6 * sqrt(1 + 3 * sin(radians(45)) ** 2)
    s.append(f'<rect x="{lx(45) - 4:.0f}" y="{by(b45) - 4:.0f}" width="8" height="8" fill="{BLUE}"/>')
    s.append(f'<text x="{lx(45) + 8:.0f}" y="{by(b45) + 18:.0f}" fill="{BLUE}">{b45:.1f} μT</text>')
    s.append('</svg>')
    Path(__file__).with_suffix(".svg").write_text("\n".join(s) + "\n")
    print(f"B0 = {B0 * 1e6:.2f} uT, pole {2 * B0 * 1e6:.2f} uT, I(45) = {i45:.2f}, B(45) = {b45:.2f} uT")


if __name__ == "__main__":
    main()
