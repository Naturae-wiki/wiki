"""Distance and shielding: dose rate near a point gamma source.

Dose rate D(r, x) = D1 (1 m / r)^2 exp(-mu x) for a point source with an assumed dose rate
D1 = 200 microSv/h at 1 m, behind x = 0, 1 and 3 cm of lead. mu = 0.805 /cm is the narrow-beam
attenuation coefficient of lead at 1 MeV, mu/rho = 0.07102 cm^2/g from the NIST tables times the
density 11.34 g/cm^3 (no build-up: a real shield transmits somewhat more). The horizontal line
is 10 microSv/h, the ICRP 103 occupational limit of 20 mSv per year spread over an assumed
2000 working hours. Log-log axes, so the inverse-square law is a straight line of slope -2.
Used by content/medical-physics/medical-physics/radiation-protection.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/medical-physics/medical-physics/time-distance-shielding.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 640, 380
X0, X1, Y0, Y1 = 80, 600, 320, 25
RMIN, RMAX, DMIN, DMAX = 0.5, 10.0, 0.1, 1000.0
D1 = 200.0                 # microSv/h at 1 m (assumed)
MU = 0.07102 * 11.34       # 1/cm, lead at 1 MeV
REF = 20000.0 / 2000.0     # microSv/h: 20 mSv per year over 2000 h
SHIELDS = [(0, RED, "", "no shield"), (1, BLUE, "8 4", "1 cm lead"), (3, GREEN, "2 3", "3 cm lead")]


def px(r):
    return round(X0 + (X1 - X0) * math.log10(r / RMIN) / math.log10(RMAX / RMIN))


def py(d):
    return round(Y0 - (Y0 - Y1) * math.log10(d / DMIN) / math.log10(DMAX / DMIN))


def rate(r, x):
    return D1 / r ** 2 * math.exp(-MU * x)


def main():
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    s.append(f'<rect x="{X0}" y="{Y1}" width="{X1 - X0}" height="{Y0 - Y1}" fill="none" stroke="{INK}"/>')
    for r in [0.5, 1, 2, 5, 10]:
        s.append(f'<path d="M{px(r)} {Y0}v6" stroke="{INK}"/>'
                 f'<text x="{px(r)}" y="{Y0 + 20}" text-anchor="middle">{r:g}</text>')
    for d in [0.1, 1, 10, 100, 1000]:
        s.append(f'<path d="M{X0 - 6} {py(d)}h6" stroke="{INK}"/>'
                 f'<path d="M{X0} {py(d)}H{X1}" stroke="{INK}" stroke-opacity="0.12"/>'
                 f'<text x="{X0 - 10}" y="{py(d) + 4}" text-anchor="end">{d:g}</text>')
    s.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 44}" text-anchor="middle">distance from the source r (m)</text>'
             f'<text x="24" y="{(Y0 + Y1) // 2}" text-anchor="middle" '
             f'transform="rotate(-90 24 {(Y0 + Y1) // 2})">dose rate (μSv/h)</text>')
    # Reference line.
    s.append(f'<path d="M{X0} {py(REF)}H{X1}" stroke="{OCHRE}" stroke-width="2"/>'
             f'<path d="M{X1 - 222} 110h30" stroke="{OCHRE}" stroke-width="2"/>'
             f'<text x="{X1 - 184}" y="114" font-size="11">{REF:g} μSv/h = 20 mSv per 2000 h</text>')
    # Curves with markers at 1, 2, 3 m.
    ly = 50
    for x, color, dash, label in SHIELDS:
        pts = " ".join(f"{px(r)},{py(rate(r, x))}"
                       for r in [RMIN * (RMAX / RMIN) ** (i / 60) for i in range(61)])
        da = f' stroke-dasharray="{dash}"' if dash else ""
        s.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2"{da}/>')
        for r in (1, 2, 3):
            s.append(f'<circle cx="{px(r)}" cy="{py(rate(r, x))}" r="3.5" fill="{color}"/>')
        s.append(f'<path d="M{X1 - 222} {ly}h30" stroke="{color}" stroke-width="2"{da}/>'
                 f'<text x="{X1 - 184}" y="{ly + 4}">{label}: ×{math.exp(-MU * x):.3f}</text>')
        ly += 20
    # Annotations at 1 m and 3 m, unshielded.
    s.append(f'<text x="{px(1) + 8}" y="{py(rate(1, 0)) - 6}" fill="{RED}" font-size="11">'
             f'{rate(1, 0):.0f} μSv/h at 1 m</text>'
             f'<text x="{px(3) + 8}" y="{py(rate(3, 0)) - 6}" fill="{RED}" font-size="11">'
             f'{rate(3, 0):.0f} at 3 m</text>'
             f'<text x="{px(3) - 8}" y="{py(rate(3, 3)) + 18}" text-anchor="end" fill="{GREEN}" font-size="11">'
             f'{rate(3, 3):.1f} at 3 m behind 3 cm</text>')
    s.append(f'<text x="{X0 + 10}" y="{Y0 - 12}" font-size="11">slope −2: inverse-square law</text>')
    s.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(s) + "\n")


if __name__ == "__main__":
    main()
