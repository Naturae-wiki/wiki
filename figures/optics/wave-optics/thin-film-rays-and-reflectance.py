"""Thin-film interference: the two reflected rays, and the reflectance they produce.

Left: a ray meets a film (index n, thickness d) at 45 degrees; the rays reflected by the top and
by the bottom surface leave parallel. AD is perpendicular to both, so the path difference is
n(AB + BC) - n1 AD. Angles are computed from Snell's law for n = 1.33.
Right: normal-incidence reflectance against wavelength, all reflections included, for a soap film
300 nm thick, bare glass (n = 1.52) and the same glass with a 99.6 nm layer of index 1.38.
Used by content/optics/wave-optics/thin-film-interference.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/wave-optics/thin-film-rays-and-reflectance.py
"""
from cmath import exp
from math import asin, cos, pi, radians, sin, tan
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 330


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def ray(x1, y1, x2, y2, color, dash="", at=0.55):
    """Line from 1 to 2 with an arrowhead at the fraction `at` of its length."""
    dx, dy = x2 - x1, y2 - y1
    n = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / n, dy / n
    tx, ty = x1 + at * dx, y1 + at * dy
    head = (f"{tx:.1f},{ty:.1f} {tx - 9 * ux + 4 * uy:.1f},{ty - 9 * uy - 4 * ux:.1f} "
            f"{tx - 9 * ux - 4 * uy:.1f},{ty - 9 * uy + 4 * ux:.1f}")
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{color}" stroke-width="2"{d}/>'
            f'<polygon points="{head}" fill="{color}"/>')


def reflectance(n1, n, n2, d, lam):
    """Normal-incidence reflectance of a film, with every internal reflection included."""
    ra, rb = (n1 - n) / (n1 + n), (n - n2) / (n + n2)
    e = exp(4j * pi * n * d / lam)
    return abs((ra + rb * e) / (1 + ra * rb * e)) ** 2


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: geometry ---
TOP, BOT, AX = 150, 255, 100                 # surfaces of the film; x of the point A
N = 1.33
th1 = radians(45)
th2 = asin(sin(th1) / N)
t = BOT - TOP
bx, cx = AX + t * tan(th2), AX + 2 * t * tan(th2)
ad = (cx - AX) * sin(th1)                    # length of AD, foot of the perpendicular from C
dx, dy = AX + ad * sin(th1), TOP - ad * cos(th1)
out.append(f'<rect x="8" y="{TOP}" width="292" height="{t}" fill="{BLUE}" fill-opacity="0.12"/>')
out.append(f'<path d="M8 {TOP}H300M8 {BOT}H300" stroke="{INK}" fill="none"/>')
out.append(f'<path d="M{AX} 62V{TOP + 62}M{bx:.1f} {BOT}V{BOT - 62}" stroke="{INK}" '
           f'stroke-dasharray="2 4" fill="none"/>')
s = 95
out.append(ray(AX - s * sin(th1), TOP - s * cos(th1), AX, TOP, INK))
L1 = 160
out.append(ray(AX, TOP, AX + L1 * sin(th1), TOP - L1 * cos(th1), RED, "", 0.92))
out.append(ray(AX, TOP, bx, BOT, BLUE, "7 4"))
out.append(ray(bx, BOT, cx, TOP, BLUE, "7 4"))
L2 = L1 - ad
out.append(ray(cx, TOP, cx + L2 * sin(th1), TOP - L2 * cos(th1), BLUE, "7 4", 0.92))
out.append(f'<path d="M{cx:.1f} {TOP}L{dx:.1f} {dy:.1f}" stroke="{INK}" fill="none"/>')
q = 8 * cos(th1)                             # right-angle mark at D
out.append(f'<path d="M{dx - q:.1f} {dy + q:.1f}l{q:.1f} {q:.1f}l{q:.1f} {-q:.1f}" '
           f'stroke="{INK}" fill="none"/>')
out.append(text(AX - 14, TOP + 17, "A"))
out.append(text(bx, BOT + 17, "B", "middle"))
out.append(text(cx + 5, TOP + 17, "C"))
out.append(text(dx - 9, dy - 6, "D", "end"))
out.append(text(AX - 24, 86, it("θ") + "₁"))
out.append(text(AX + 5, TOP + 58, it("θ") + "₂"))
out.append(text(AX + L1 * sin(th1) - 6, 30, "1", "middle", RED))
out.append(text(cx + L2 * sin(th1) + 5, TOP - L2 * cos(th1) - 4, "2", "start", BLUE))
out.append(text(12, TOP - 7, it("n") + "₁ = 1"))
out.append(text(12, BOT - 10, it("n") + " = 1.33"))
out.append(text(12, BOT + 20, it("n") + "₂"))
out.append(f'<path d="M284 {TOP + 2}V{BOT - 2}M280 {TOP + 9}l4 -7l4 7M280 {BOT - 9}l4 7l4 -7" '
           f'stroke="{INK}" fill="none"/>')
out.append(text(276, (TOP + BOT) / 2 + 5, it("d"), "end"))

# --- Right: reflectance ---
X0, X1, Y0, Y1 = 378, 640, 270, 40


def px(lam):
    return X0 + (lam - 400) / 300 * (X1 - X0)


def py(r):
    return Y0 - r / 0.09 * (Y0 - Y1)


ticks = "".join(f"M{px(v):.1f} {Y0}v4" for v in range(400, 701, 100))
ticks += "".join(f"M{X0} {py(v / 100):.1f}h-4" for v in range(0, 9, 2))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" stroke="{INK}" fill="none"/>')
CURVES = [((1, 1.33, 1, 300), BLUE, ""), ((1, 1, 1.52, 0), INK, "2 4"),
          ((1, 1.38, 1.52, 550 / 4 / 1.38), RED, "7 4")]
for film, color, dash in CURVES:
    pts = " ".join(f"{px(v):.1f},{py(reflectance(*film, v)):.1f}" for v in range(400, 701, 6))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2" fill="none"{d}/>')
for v in range(400, 701, 100):
    out.append(text(px(v), Y0 + 19, v, "middle"))
for v in range(0, 9, 2):
    out.append(text(X0 - 8, py(v / 100) + 4.5, v, "end"))
out.append(text((X0 + X1) / 2, Y0 + 42, "vacuum wavelength (nm)", "middle"))
out.append(f'<text transform="translate(342 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">'
           f'reflected power (%)</text>')
out.append(text(px(545), py(0.077) - 8, "soap film, 300 nm", "middle", BLUE))
out.append(text(px(545), py(0.0426) - 7, "bare glass", "middle"))
out.append(text(px(560), py(0.0126) - 11, "coated glass", "middle", RED))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
