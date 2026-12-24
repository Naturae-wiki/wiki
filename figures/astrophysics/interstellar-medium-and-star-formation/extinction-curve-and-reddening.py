"""The interstellar extinction curve and its effect on the spectrum of a star.

Left: extinction relative to the visual band, A(lambda)/A_V, against 1/lambda, from the fit of Cardelli,
Clayton and Mathis (1989), for R_V = 3.1 (diffuse gas) and R_V = 5 (larger grains, as in some dense clouds).
Right: spectrum of a 10 000 K blackbody seen through dust with A_V = 0, 1 and 2 magnitudes, R_V = 3.1.
Used by content/astrophysics/interstellar-medium-and-star-formation/interstellar-dust-and-extinction.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/interstellar-medium-and-star-formation/extinction-curve-and-reddening.py
"""
from math import exp, log10
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, Y0, Y1 = 700, 350, 285, 34


def ratio(x, rv):
    """A(lambda)/A_V for x = 1/lambda in 1/micrometre, 0.3 < x < 8."""
    if x < 1.1:
        a, b = 0.574 * x**1.61, -0.527 * x**1.61
    elif x < 3.3:
        y = x - 1.82
        ca = (1, 0.17699, -0.50447, -0.02427, 0.72085, 0.01979, -0.77530, 0.32999)
        cb = (0, 1.41338, 2.28305, 1.07233, -5.38434, -0.62251, 5.30260, -2.09002)
        a, b = (sum(q * y**i for i, q in enumerate(s)) for s in (ca, cb))
    else:
        u = max(x - 5.9, 0)
        a = 1.752 - 0.316 * x - 0.104 / ((x - 4.67) ** 2 + 0.341) - 0.04473 * u**2 - 0.009779 * u**3
        b = -3.090 + 1.825 * x + 1.206 / ((x - 4.62) ** 2 + 0.263) + 0.2130 * u**2 + 0.1207 * u**3
    return a + b / rv


def planck(nm, t=1e4):
    return (400 / nm) ** 5 / (exp(1.43878e7 / (nm * t)) - 1)


def lx(x):
    return 50 + x / 8 * 260


def ly(a):
    return Y0 - a / 3.6 * (Y0 - Y1)


def rx(nm):
    return 410 + (nm - 300) / 700 * 270


def ry(f):
    """Logarithmic scale: two decades below the unreddened flux at 300 nm."""
    return Y1 + 8 - log10(f / planck(300)) / 2 * (Y0 - Y1 - 8)


def line(pts, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" '
            f'stroke="{color}" stroke-width="2.3"{d}/>')


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


xs = [0.3 + 0.1 * i for i in range(78)]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<path d="M50 {Y1}V{Y0}H310M410 {Y1}V{Y0}H680' + "".join(f"M{lx(v):.0f} {Y0}v5" for v in range(0, 9, 2))
       + "".join(f"M50 {ly(v):.1f}h-5" for v in range(4)) + "".join(f"M{rx(v):.1f} {Y0}v5" for v in range(400, 1001, 200))
       + "".join(f"M410 {ry(planck(300) * 10.0**-v):.1f}h-5" for v in range(3)) + f'" fill="none" stroke="{INK}"/>',
       line([(lx(x), ly(ratio(x, 3.1))) for x in xs], RED), line([(lx(x), ly(ratio(x, 5))) for x in xs], BLUE, "8 4")]
for name, um in (("K", 2.2), ("V", 0.55), ("B", 0.44)):
    x, y = lx(1 / um), ly(ratio(1 / um, 3.1))
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{INK}"/>' + (text(x + 10, y + 5, name) if name == "K" else
                                                                                   text(x - 8, y - 8, name, INK, "end")))
out += [text(401, ry(planck(300) * 10.0**-v) + 5, t, INK, "end") for v, t in enumerate(("1", "0.1", "0.01"))]
nms = list(range(300, 1001, 20))
for av, col, dash in ((0, INK, ""), (1, GREEN, "8 4"), (2, RED, "2 3")):
    pts = [(rx(l), ry(planck(l) * 10 ** (-0.4 * av * ratio(1000 / l, 3.1)))) for l in nms]
    out.append(line(pts, col, dash))
out += [text(lx(v), Y0 + 20, str(v), INK, "middle") for v in range(0, 9, 2)]
out += [text(41, ly(v) + 5, str(v), INK, "end") for v in range(4)]
out += [text(rx(v), Y0 + 20, str(v), INK, "middle") for v in range(400, 1001, 200)]
out += [text(180, 20, "extinction curve", INK, "middle"), text(545, 20, "a hot star behind dust", INK, "middle"),
        text(180, Y0 + 45, "1 / wavelength (1/μm)", INK, "middle"), text(545, Y0 + 45, "wavelength (nm)", INK, "middle"),
        '<text transform="translate(18 160) rotate(-90)" text-anchor="middle">extinction, relative to V</text>',
        '<text transform="translate(362 160) rotate(-90)" text-anchor="middle">flux per unit wavelength</text>',
        text(lx(4.3), ly(3.18) - 7, "217.5 nm", RED, "middle"), text(lx(5.5), ly(2.18), "R = 3.1", RED),
        text(lx(6.2), ly(1.1), "R = 5", BLUE), text(rx(450), ry(planck(450)) - 12, "no dust"),
        text(rx(330), ry(planck(300) * 0.26), "1 magnitude in V", GREEN),
        text(rx(330), ry(planck(300) * 0.1), "2 magnitudes in V", RED), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
if __name__ == "__main__":
    for name, nm in (("B", 440), ("H beta", 486.1), ("H alpha", 656.3), ("K", 2200), ("bump", 217.5)):
        print(name, round(ratio(1000 / nm, 3.1), 3), round(ratio(1000 / nm, 5), 3))
