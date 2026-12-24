"""How fast the flux of cosmic rays falls with energy.

Order-of-magnitude flux of cosmic rays above a given energy (per square metre per second), at
four energies from 1 GeV to 1e20 eV, joined by straight lines on log-log axes. The slope of each
segment (the integral spectral index) is computed from the points and printed on the plot; the
spectrum steepens with energy. The knee, near 4 PeV, is marked, and the dotted horizontal lines
convert the flux into "one particle per square metre per year" and "per square kilometre per
century".
Used by content/astrophysics/high-energy-astrophysics/cosmic-rays.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/high-energy-astrophysics/cosmic-ray-flux.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 620, 340
X0, X1, Y0, Y1 = 90, 590, 290, 25        # plot frame in pixels
LE0, LE1 = 8.5, 20.5                      # log10(E / eV) range
LF0, LF1 = -17, 5                         # log10(flux) range
POINTS = [(1e9, 1e4), (1e12, 1.0), (1e16, 1e-7), (1e20, 1e-15)]  # (E in eV, flux in m^-2 s^-1)
YEAR = 3.156e7                            # s
KNEE = 4e15                               # eV


SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def px(e):
    return X0 + (log10(e) - LE0) / (LE1 - LE0) * (X1 - X0)


def py(f):
    return Y0 - (log10(f) - LF0) / (LF1 - LF0) * (Y0 - Y1)


def main():
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    s.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
    for le in range(9, 21, 2):
        x = px(10.0 ** le)
        s.append(f'<line x1="{x:.0f}" y1="{Y0}" x2="{x:.0f}" y2="{Y0 + 5}" stroke="{INK}"/>')
        s.append(f'<text x="{x:.0f}" y="{Y0 + 19}" text-anchor="middle">10{str(le).translate(SUP)}</text>')
    s.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 40}" text-anchor="middle">energy E (eV)</text>')
    for lf in range(-16, 5, 4):
        y = py(10.0 ** lf)
        s.append(f'<line x1="{X0 - 5}" y1="{y:.0f}" x2="{X0}" y2="{y:.0f}" stroke="{INK}"/>')
        s.append(f'<text x="{X0 - 8}" y="{y + 4:.0f}" text-anchor="end">10{str(lf).translate(SUP)}</text>')
    s.append(f'<text x="20" y="{(Y0 + Y1) // 2}" text-anchor="middle" transform="rotate(-90 20 {(Y0 + Y1) // 2})">'
             f'flux above E (m⁻² s⁻¹)</text>')
    # Reference rates.
    for f, label in [(1 / YEAR, "1 per m² per year"), (1 / (1e6 * 100 * YEAR), "1 per km² per century")]:
        y = py(f)
        s.append(f'<line x1="{X0}" y1="{y:.0f}" x2="{X1}" y2="{y:.0f}" stroke="{GREEN}" stroke-dasharray="2 4"/>')
        s.append(f'<text x="{X0 + 6}" y="{y - 5:.0f}" fill="{GREEN}">{label}</text>')
    # Knee.
    xk = px(KNEE)
    s.append(f'<line x1="{xk:.0f}" y1="{Y1 + 10}" x2="{xk:.0f}" y2="{Y0}" stroke="{OCHRE}" stroke-dasharray="7 4"/>')
    s.append(f'<text x="{xk + 6:.0f}" y="{Y1 + 22}" fill="{OCHRE}">knee ≈ 4 PeV</text>')
    # Segments and slopes.
    pts = " ".join(f"{px(e):.0f},{py(f):.0f}" for e, f in POINTS)
    s.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2"/>')
    for (e1, f1), (e2, f2) in zip(POINTS, POINTS[1:]):
        slope = (log10(f2) - log10(f1)) / (log10(e2) - log10(e1))
        xm, ym = (px(e1) + px(e2)) / 2, (py(f1) + py(f2)) / 2
        label = f"slope {slope:.2f}".replace("-", "−")
        s.append(f'<text x="{xm + 8:.0f}" y="{ym - 8:.0f}" fill="{BLUE}">{label}</text>')
        print(f"{e1:.0e}-{e2:.0e} eV: integral slope {slope:.2f}")
    for e, f in POINTS:
        s.append(f'<circle cx="{px(e):.0f}" cy="{py(f):.0f}" r="4.5" fill="{RED}"/>')
    s.append('</svg>')
    Path(__file__).with_suffix(".svg").write_text("\n".join(s) + "\n")


if __name__ == "__main__":
    main()
