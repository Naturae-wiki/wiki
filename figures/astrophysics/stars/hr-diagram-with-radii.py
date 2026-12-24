"""Hertzsprung-Russell diagram of some well-known stars, with computed lines of constant radius.

The straight lines are L = R^2 (T / 5772 K)^4 in solar units, for radii from 0.01 to 1000 solar radii.
The thick curve joins typical main-sequence stars (temperature, luminosity, mass) from standard tables;
the points are rounded literature values, and for Sirius B the luminosity follows from its radius, 5634 km.
Used by content/astrophysics/stars/hertzsprung-russell-diagram.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/stars/hr-diagram-with-radii.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 480
X0, X1, Y0, Y1 = 70, 622, 420, 20
LT0, LT1, LL0, LL1 = log10(45000), log10(2400), -5, 6.5
# typical main sequence: effective temperature (K), luminosity (solar), mass (solar)
MAIN = [(2600, 5e-4, 0.09), (3200, 3.5e-3, 0.17), (3850, 0.069, 0.57), (4450, 0.17, 0.7), (5270, 0.46, 0.87),
        (5772, 1, 1), (6550, 3.6, 1.35), (7220, 7.2, 1.6), (8080, 13, 1.85), (9700, 35, 2.3),
        (15700, 480, 4.7), (22000, 5200, 9), (31400, 4.4e4, 18), (41400, 4.8e5, 37)]
SIRIUS_B = (5634e3 / 6.957e8) ** 2 * (25000 / 5772) ** 4
STARS = [("Sun", 5772, 1, "m", 9, -5), ("Sirius A", 9900, 25, "m", 10, 6), ("Vega", 9600, 40, "m", 8, -6),
         ("Spica A", 25300, 20500, "m", 9, 14), ("α Cen B", 5260, 0.5, "m", 10, 6),
         ("Proxima", 3000, 0.0016, "m", -9, 26), ("Rigel", 12100, 1.2e5, "g", 9, -7),
         ("Betelgeuse", 3600, 1e5, "g", 2, -11), ("Antares", 3660, 7.6e4, "g", -9, 14), ("Aldebaran", 3900, 440, "g", 9, 2),
         ("Arcturus", 4290, 170, "g", 8, 14), ("Sirius B", 25000, SIRIUS_B, "w", 9, 15),
         ("40 Eri B", 17200, 0.0142, "w", 9, 10), ("Procyon B", 7740, 0.00049, "w", 9, -5)]


def px(t):
    return X0 + (log10(t) - LT0) / (LT1 - LT0) * (X1 - X0)


def py(lum):
    return Y0 - (log10(lum) - LL0) / (LL1 - LL0) * (Y0 - Y1)


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<clipPath id="c"><rect x="{X0}" y="{Y1}" width="{X1 - X0}" height="{Y0 - Y1}"/></clipPath>',
       f'<g clip-path="url(#c)" fill="none">']
pts = " ".join(f"{px(t):.1f},{py(l):.1f}" for t, l, _ in MAIN)
out.append(f'<polyline points="{pts}" stroke="{BLUE}" stroke-width="22" stroke-opacity="0.22" '
           f'stroke-linejoin="round" stroke-linecap="round"/>')
for r in (0.01, 0.1, 1, 10, 100, 1000):
    a, b = 10**LT0, 10**LT1
    out.append(f'<path d="M{X0} {py(r * r * (a / 5772) ** 4):.1f}L{X1} {py(r * r * (b / 5772) ** 4):.1f}" '
               f'stroke="{INK}" stroke-opacity="0.55" stroke-dasharray="6 4"/>')
out.append("</g>")
for r in (0.01, 0.1, 1, 10, 100, 1000):        # labels on the frame, where each line leaves the plot
    lum = r * r * (10**LT1 / 5772) ** 4
    if lum > 10.0**LL0:
        out.append(text(X1 + 6, py(lum) + 5, f"{r:g} R☉"))
    else:
        t = 5772 * (10.0**LL0 / r**2) ** 0.25
        out.append(text(px(t) - 4, Y0 - 12, f"{r:g} R☉"))
ticks = "".join(f"M{px(t):.1f} {Y0}v5" for t in (40000, 20000, 10000, 5000, 3000))
ticks += "".join(f"M{X0} {py(10.0**e):.1f}h-5" for e in range(-4, 7, 2))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
for name, t, lum, kind, dx, dy in STARS:
    x, y = px(t), py(lum)
    if kind == "m":
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{BLUE}"/>')
    elif kind == "g":
        out.append(f'<path d="M{x:.1f} {y - 6:.1f}l6 6l-6 6l-6 -6z" fill="{RED}"/>')
    else:
        out.append(f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" fill="{GREEN}"/>')
    out.append(text(x + dx, y + dy, name, INK, "start" if dx > 0 else "end"))
for t, lum, m in MAIN:
    if m in (0.17, 0.57, 1, 2.3, 4.7, 18):
        out.append(f'<path d="M{px(t) - 12:.1f} {py(lum) + 5:.1f}l-8 3" stroke="{BLUE}"/>')
        out.append(text(px(t) - 23, py(lum) + 14, f"{m:g}", BLUE, "end"))
for t in (40000, 20000, 10000, 5000, 3000):
    out.append(text(px(t), Y0 + 21, f"{t // 1000} {t % 1000:03d}", INK, "middle"))
sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
for e in range(-4, 7, 2):
    out.append(text(X0 - 9, py(10.0**e) + 5, "1" if e == 0 else "10" + str(e).translate(sup), INK, "end"))
out += [text(346, Y0 + 44, "effective temperature (K), increasing to the left", INK, "middle"),
        f'<text transform="translate(18 230) rotate(-90)" text-anchor="middle">luminosity (Sun = 1)</text>',
        text(px(6000), py(700), "GIANTS", RED, "middle"), text(px(7400), py(2.2e5), "SUPERGIANTS", RED, "middle"),
        text(px(13500), py(1e-3) + 22, "WHITE DWARFS", GREEN, "end"),
        text(px(18500), py(45), "MAIN SEQUENCE", BLUE, "end"),
        text(px(18500), py(45) + 16, "(masses, Sun = 1)", BLUE, "end"), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
if __name__ == "__main__":
    for name, t, lum, *_ in STARS:
        print(f"{name}: R = {lum**0.5 * (5772 / t) ** 2:.4g} Rsun")
