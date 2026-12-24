"""Deforming the contour in the page's example, the integral of e^z/(z − 1) around three circles.

The big circle C: |z| = 2 (blue, solid) and the small circle |z − 1| = 0.4 (red, dashed) both
go once counterclockwise around z0 = 1, the only point where the integrand is not holomorphic.
In the shaded ring between them the integrand is holomorphic, so by Cauchy's theorem the two
integrals are equal, and shrinking the small circle gives 2πi·e^1 (Cauchy's formula). The circle
|z| = 1/2 (green, dotted) does not enclose z0, and its integral is 0. The three values printed
are computed by the script with the trapezoidal rule on 4000 points.
Used by content/analysis/complex-analysis/cauchy-integral-theorem-and-formula.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/complex-analysis/contour-shrinking.py
"""
import cmath
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 400
X0, Y0, S = 200, 200, 80             # pixel of z = 0, pixels per unit
Z0 = 1.0                             # the point where the integrand blows up
# centre, radius, colour, dash pattern, label angle (degrees) of the three circles
CIRCLES = [(0, 2.0, BLUE, "", 128), (Z0, 0.4, RED, "6 4", 62), (0, 0.5, GREEN, "2 4", 220)]


def g(z):
    return cmath.exp(z) / (z - Z0)


def contour_integral(c, r, n=4000):
    """Trapezoidal rule for the integral of g once counterclockwise around |z − c| = r."""
    total = 0
    for k in range(n):
        e = cmath.exp(2j * math.pi * k / n)
        total += g(c + r * e) * 1j * r * e
    return total * 2 * math.pi / n


def pix(z):
    return round(X0 + S * z.real), round(Y0 - S * z.imag)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def circle_path(c, r):
    """Circle as two SVG arcs, counterclockwise on screen as in the complex plane."""
    x, y = pix(c + r)
    rp = round(S * r)
    return f"M{x} {y}a{rp} {rp} 0 1 0 {-2 * rp} 0a{rp} {rp} 0 1 0 {2 * rp} 0Z"


def head(c, r, deg, color):
    """Arrowhead on the circle at angle deg, pointing counterclockwise."""
    t = math.radians(deg)
    p = c + r * cmath.exp(1j * t)
    tang = 1j * cmath.exp(1j * t)                       # direction of travel in the plane
    d = complex(tang.real, -tang.imag)                  # same direction on screen (y down)
    x, y = pix(p)
    tip = complex(x, y) + 5 * d
    a = tip - 11 * d * cmath.exp(0.45j)
    b = tip - 11 * d * cmath.exp(-0.45j)
    return (f'<path d="M{round(a.real)} {round(a.imag)}L{round(tip.real)} {round(tip.imag)}'
            f'L{round(b.real)} {round(b.imag)}" stroke="{color}" stroke-width="2" fill="none"/>')


values = [contour_integral(c, r) for c, r, *_ in CIRCLES]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">']
# Shaded ring between the big and the small circle (even-odd fill leaves the hole empty).
out.append(f'<path d="{circle_path(0, 2.0)}{circle_path(Z0, 0.4)}" fill="{OCHRE}" '
           f'fill-opacity="0.15" fill-rule="evenodd" stroke="none"/>')
out.append(f'<path d="M{X0 - 190} {Y0}H{X0 + 200}M{X0} {Y0 + 190}V{Y0 - 190}" stroke="{INK}" '
           f'stroke-width="0.8" fill="none"/>')
for (c, r, color, dash, deg) in CIRCLES:
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{circle_path(c, r)}" stroke="{color}" stroke-width="2" fill="none"{style}/>')
    for k in range(2):
        out.append(head(c, r, deg + 180 * k + 40, color))
x, y = pix(Z0)
out.append(f'<path d="M{x - 5} {y - 5}l10 10m0 -10l-10 10" stroke="{RED}" stroke-width="2.2"/>')
out.append(f'<text x="{x - 20}" y="{y + 50}">{it("z")}₀ = 1</text>')
out.append(f'<text x="{X0 + 196}" y="{Y0 - 6}">Re {it("z")}</text>')
out.append(f'<text x="{X0 + 6}" y="{Y0 - 180}">Im {it("z")}</text>')
out.append(f'<text x="{pix(-2.4 + 1.95j)[0]}" y="{pix(-2.4 + 1.95j)[1]}" fill="{BLUE}">{it("C")}: |{it("z")}| = 2</text>')
out.append(f'<text x="{pix(-1.25 - 0.62j)[0]}" y="{pix(-1.25 - 0.62j)[1]}" fill="{GREEN}">|{it("z")}| = 1/2</text>')
out.append(f'<text x="{pix(1.15 + 0.5j)[0]}" y="{pix(1.15 + 0.5j)[1]}" fill="{RED}">|{it("z")} − 1| = 0.4</text>')

# Readout of the computed integrals.
L = 420
out.append(f'<text x="{L}" y="40">∮ {it("e")}<tspan dy="-5" font-size="9">{it("z")}</tspan>'
           f'<tspan dy="5"> / ({it("z")} − 1) d{it("z")}, computed:</tspan></text>')
rows = [("|z| = 2", BLUE, ""), ("|z − 1| = 0.4", RED, "6 4"), ("|z| = 1/2", GREEN, "2 4")]
for k, ((name, color, dash), v) in enumerate(zip(rows, values)):
    yy = 70 + 26 * k
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{L} {yy - 4}h24" stroke="{color}" stroke-width="2"{style}/>')
    val = f"{v.imag:.2f}{it('i')}" if abs(v) > 1e-9 else "0"
    out.append(f'<text x="{L + 32}" y="{yy}">{name.replace("z", it("z"))}: {val}</text>')
exact = 2 * math.pi * math.e
out += [
    f'<text x="{L}" y="170">2π{it("i")}·{it("e")} = {exact:.2f}{it("i")}  (Cauchy formula)</text>',
    f'<text x="{L}" y="210">shaded ring: integrand holomorphic,</text>',
    f'<text x="{L}" y="228">so the blue and red integrals agree</text>',
    f'<text x="{L}" y="246">(Cauchy theorem on the ring).</text>',
    f'<text x="{L}" y="282">green circle: {it("z")}₀ outside,</text>',
    f'<text x="{L}" y="300">integrand holomorphic inside, so 0.</text>',
]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
