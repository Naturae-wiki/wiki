"""The Moon test: accelerations at three distances against 1/r, 1/r^2 and 1/r^3 laws.

The points use no value of G: free fall at the surface, and 4 pi^2 r / T^2 for two orbits.
Used by content/mechanics/gravitation-and-central-forces/universal-gravitation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/moon-test-inverse-square.py
"""
from math import log10, pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 380


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, width=2, dash="", fill="none", close=False):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

R = 6.371e6
POINTS = [(R, 9.81), (4.2164e7, 4 * pi**2 * 4.2164e7 / 86164**2),
          (3.844e8, 4 * pi**2 * 3.844e8 / (27.32 * 86400) ** 2)]


def px(q):
    """Distance in Earth radii -> pixel column (logarithmic)."""
    return 76 + log10(q) / 2 * 540


def py(g):
    """Acceleration in m/s^2 -> pixel row (logarithmic, 10^-5 to 10^1.3)."""
    return 326 - (log10(g) + 5) / 6.3 * 306


out.append(line([(px(1), py(10**1.3)), (px(1), py(1e-5)), (px(100), py(1e-5))], width=1))
for q in (1, 2, 5, 10, 20, 50, 100):
    out.append(line([(px(q), 326), (px(q), 331)], width=1))
    out.append(text(px(q), 345, q, anchor="middle"))
for k in range(-5, 2):
    out.append(line([(px(1), py(10**k)), (px(1) - 5, py(10**k))], width=1))
    sup = str(k).translate(str.maketrans("-01234567", "⁻⁰¹²³⁴⁵⁶⁷"))
    out.append(text(px(1) - 8, py(10**k) + 4, f"10{sup}", anchor="end"))
out.append(text(px(10), 368, f"distance from the Earth's centre, {it('r')} / {it('R')}", anchor="middle"))
out.append(f'<text transform="translate(20 180) rotate(-90)" text-anchor="middle" fill="{INK}">acceleration (m/s²)</text>')
for n, color, dash in ((1, GREEN, "3 4"), (2, BLUE, ""), (3, OCHRE, "9 5")):
    out.append(line([(px(1), py(9.81)), (px(100), py(9.81 / 100**n))], color, 2, dash))
out.append(text(px(16), py(1.15), f"if the pull fell as 1/{it('r')}", GREEN))
out.append(text(px(18), py(0.055), f"1/{it('r')}²", BLUE))
out.append(text(px(6.6), py(0.0042), f"if it fell as 1/{it('r')}³", OCHRE, "end"))
for r, g in POINTS:
    out.append(f'<circle cx="{px(r / R):.1f}" cy="{py(g):.1f}" r="5.5" fill="{RED}"/>')
out.append(text(px(1) + 14, py(9.81) - 6, "falling apple, 9.81", RED))
out.append(text(px(6.62) + 10, py(0.224) - 2, "geostationary, 0.224", RED))
out.append(text(px(60.3) - 12, py(0.00272) + 12, "Moon, 0.00272", RED, "end"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
