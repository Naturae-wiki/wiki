"""Axial stress in a vertical steel rod, from Cauchy's equation d(sigma)/dx = rho (g + a).

Four cases: hanging at rest, lifted with a = 2 m/s^2, in free fall, standing on the ground.
Used by content/continuum-mechanics/stress-and-constitutive-laws/balance-equations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/continuum-mechanics/stress-and-constitutive-laws/rod-axial-stress-cases.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
RHO, G, L = 7850.0, 9.81, 100.0
W, H = 660, 330


def sigma(x, a, free):
    """Axial stress in MPa at the height x, with zero stress at the height `free`."""
    return RHO * (G + a) * (x - free) / 1e6


def X(s):
    return 330 + 25 * s


def Y(x):
    return 262 - 2.1 * x


CASES = [("standing", 0.0, L, GREEN, "2 4"), ("free fall", -G, 0.0, INK, "10 3 2 3"),
         ("hanging", 0.0, 0.0, BLUE, ""), ("lifted", 2.0, 0.0, RED, "8 4")]
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
     f'<g fill="none" stroke="{INK}">',
     f'<path d="M{X(-10)} {Y(0)}H{X(11)}M{X(-10)} {Y(0)}V{Y(105):.0f}"/>',
     '<path d="' + "".join(f"M{X(s)} {Y(0)}v5" for s in range(-10, 11, 5))
     + "".join(f"M{X(-10)} {Y(x):.0f}h-5" for x in range(0, 101, 25)) + '"/>']
for name, a, free, color, dash in CASES:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<path d="M{X(sigma(0, a, free)):.1f} {Y(0)}L{X(sigma(L, a, free)):.1f} {Y(L):.0f}" '
             f'stroke="{color}" stroke-width="2.4"{d}/>')
o.append("</g>")
top, lift = sigma(L, 0, 0), sigma(L, 2, 0)
o.append(f'<g fill="{GREEN}"><text x="{X(-9.2):.0f}" y="{Y(60):.0f}">standing on</text>'
         f'<text x="{X(-9.2):.0f}" y="{Y(52):.0f}">the ground</text>'
         f'<text x="{X(-9.2):.0f}" y="{Y(44):.0f}">(compression)</text></g>')
o.append(f'<text x="{X(0) - 8}" y="{Y(30):.0f}" text-anchor="end">free fall</text>')
o.append(f'<text x="{X(1.2):.0f}" y="{Y(62):.0f}" fill="{BLUE}">hanging</text>')
o.append(f'<text x="{X(1.2):.0f}" y="{Y(54):.0f}" fill="{BLUE}">at rest</text>')
o.append(f'<text x="{X(6.4):.0f}" y="{Y(52):.0f}" fill="{RED}">lifted with</text>')
o.append(f'<text x="{X(6.4):.0f}" y="{Y(44):.0f}" fill="{RED}">{"a"} = 2 m/s²</text>')
o.append(f'<text x="{X(top):.0f}" y="{Y(L) - 9:.0f}" text-anchor="middle" fill="{BLUE}">{top:.2f}</text>')
o.append(f'<text x="{X(lift) + 6:.0f}" y="{Y(L) - 9:.0f}" text-anchor="middle" fill="{RED}">{lift:.2f}</text>')
o.append('<g text-anchor="middle">' + "".join(
    f'<text x="{X(s)}" y="{Y(0) + 21}">{str(s).replace("-", "−")}</text>' for s in range(-10, 11, 5))
    + f'<text x="{X(0)}" y="{Y(0) + 46}">axial stress (MPa), positive in tension</text></g>')
o.append('<g text-anchor="end">' + "".join(
    f'<text x="{X(-10) - 10}" y="{Y(x) + 4.5:.0f}">{x}</text>' for x in range(0, 101, 25)) + "</g>")
o.append(f'<text x="{X(-10) - 40}" y="{Y(105) - 14:.0f}">height (m)</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
