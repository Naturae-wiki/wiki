"""Parker's isothermal solar wind and the spiral of the interplanetary magnetic field.

Left: flow speed against distance from the Sun for coronal temperatures of 1 and 2 million
kelvin, from M^2 - ln M^2 = 4 ln x + 4/x - 3 with M = u/c, x = r/r_c, c^2 = 2kT/m_p and
r_c = GM/(2c^2). Circles mark the critical points, where the speed equals the sound speed.
Right: field lines phi = phi_0 - Omega r/u in the equatorial plane, for u = 400 km/s and a solar
rotation period of 25.4 days, out to 1.5 au; the angle to the radial direction at 1 au is 47 deg.
Used by content/plasma-physics/fusion-and-space-plasmas/solar-wind.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, log, log10, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 340
GM, RS, AU = 6.674e-11 * 1.989e30, 6.957e8, 1.496e11
MP, KB = 1.6726e-27, 1.380649e-23


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def wind(r, temp):
    """Speed in m/s at distance r (m) for coronal temperature temp (K), by bisection."""
    c2 = 2 * KB * temp / MP
    x = r / (GM / (2 * c2))
    lo, hi = (1.0, 400.0) if x > 1 else (1e-30, 1.0)
    rhs = 4 * log(x) + 4 / x - 3
    for _ in range(200):
        mid = (lo + hi) / 2 if x > 1 else sqrt(lo * hi)
        if (mid - log(mid) < rhs) == (x > 1):
            lo = mid
        else:
            hi = mid
    return sqrt(c2 * lo)


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left: speed against distance, logarithmic in distance ---
X0, X1, Y0, Y1 = 62, 340, 280, 40


def px(r):
    return X0 + log10(r / RS) / log10(300) * (X1 - X0)


def py(u):
    return Y0 - u / 8e5 * (Y0 - Y1)


o.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
for r in (1, 3, 10, 30, 100, 300):
    o.append(f'<path d="M{px(r * RS):.1f} {Y0}v4" stroke="{INK}"/>' + text(px(r * RS), Y0 + 18, r))
for u in range(0, 900, 200):
    o.append(f'<path d="M{X0} {py(u * 1e3):.1f}h-4" stroke="{INK}"/>' + text(X0 - 8, py(u * 1e3) + 5, u, "end"))
o.append(f'<path d="M{px(AU):.1f} {Y0}V{Y1}" stroke="{INK}" stroke-dasharray="2 4"/>')
o.append(text(px(AU) - 5, Y1 - 8, "Earth"))
for temp, color, dash in ((1e6, BLUE, ' stroke-dasharray="7 4"'), (2e6, RED, "")):
    pts = " ".join(f"{px(RS * 300 ** (i / 60)):.1f},{py(wind(RS * 300 ** (i / 60), temp)):.1f}" for i in range(61))
    o.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.4"{dash}/>')
    c = sqrt(2 * KB * temp / MP)
    o.append(f'<circle cx="{px(GM / (2 * c * c)):.1f}" cy="{py(c):.1f}" r="5" fill="#fbf8f2" stroke="{color}" '
             'stroke-width="2"/>')
o.append(text(150, 130, "2 million K", color=RED) + text(270, 215, "1 million K", color=BLUE))
o.append(text((X0 + X1) / 2, 320, "distance / solar radius"))
o.append(text(0, 0, "speed (km/s)", extra=' transform="translate(18 160) rotate(-90)"'))
# --- right: spiral, seen from the north; the Sun turns anticlockwise ---
CX, CY, S = 512, 165, 84                # S pixels per au
OMEGA, U = 2 * pi / (25.4 * 86400), 4e5
o.append(f'<circle cx="{CX}" cy="{CY}" r="{S}" fill="none" stroke="{INK}" stroke-dasharray="2 4"/>')
for j in range(8):
    pts = []
    for i in range(31):
        r = 1.5 * i / 30
        phi = 2 * pi * j / 8 + OMEGA * AU / U - OMEGA * r * AU / U
        pts.append(f"{CX + S * r * cos(phi):.1f},{CY - S * r * sin(phi):.1f}")
    o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{RED}" '
             f'stroke-width="{2.6 if j == 0 else 1.3}"/>')
o.append(f'<path d="M{CX} {CY}H{CX + S * 1.55:.0f}" stroke="{INK}" stroke-dasharray="7 4"/>')
o.append(f'<circle cx="{CX}" cy="{CY}" r="7" fill="{INK}"/>')
o.append(f'<circle cx="{CX + S}" cy="{CY}" r="5" fill="{BLUE}"/>')
o.append(f'<path d="M{CX + 14} {CY - 12}A18 18 0 0 0 {CX - 14} {CY - 12}" fill="none" stroke="{INK}" stroke-width="1.8"/>'
         f'<path d="M{CX - 20} {CY - 4}L{CX - 17.5} {CY - 15}L{CX - 10.5} {CY - 9}z" fill="{INK}"/>')
o.append(text(CX, 320, "field lines seen from the north"))
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
if __name__ == "__main__":
    print([round(wind(AU, t) / 1e3) for t in (1e6, 2e6)])
