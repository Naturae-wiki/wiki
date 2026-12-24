"""Zeros of orthogonal polynomials, shown on the Legendre family.

Left: P_3 and P_4 on [-1, 1]; between two neighbouring zeros of P_4 there is one zero of P_3.
Right: the zeros of P_1 to P_7, one row per degree. They interlace from row to row, and each
row holds the nodes of a Gauss quadrature rule; the area of a dot is proportional to its weight.
Used by content/differential-equations/special-functions/orthogonal-polynomials.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/special-functions/orthogonal-polynomial-zeros.py
"""
from math import cos, pi, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 320
TOP, BOT = 40, 270


def legendre(n, x):
    """P_n(x) and P_{n-1}(x) from the three-term recurrence."""
    a, b = 0.0, 1.0
    for k in range(n):
        a, b = b, ((2 * k + 1) * x * b - k * a) / (k + 1)
    return b, a


def nodes(n):
    """Zeros of P_n by Newton's method, with their Gauss weights 2 / ((1 - x^2) P_n'(x)^2)."""
    found = []
    for i in range(n):
        x = cos(pi * (i + 0.75) / (n + 0.5))
        for _ in range(20):
            p, q = legendre(n, x)
            slope = n * (q - x * p) / (1 - x * x)
            x -= p / slope
        found.append((x, 2 / ((1 - x * x) * slope ** 2)))
    return found


def px(x):
    return 188 + 144 * x


def py(y):
    return (TOP + BOT) / 2 - y * (BOT - TOP) / 2


def qx(x):
    return 512 + 132 * x


def row(n):
    return TOP + 10 + (n - 1) * 34


def sub(name, n, color=INK):
    return f'<tspan font-style="italic">{name}</tspan><tspan font-size="9" dy="3">{n}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">',
       f'<g fill="none" stroke="{INK}">']
ticks = "".join(f"M{px(x):.1f} {BOT}v4" for x in (-1, -0.5, 0, 0.5, 1))
ticks += "".join(f"M{px(-1):.1f} {py(y):.1f}h-4" for y in (-1, -0.5, 0, 0.5, 1))
out.append(f'<path d="M{px(-1):.1f} {TOP}V{BOT}H{px(1):.1f}M{px(-1):.1f} {py(0):.1f}H{px(1):.1f}{ticks}"/>')
for n, color, dash in ((3, RED, ' stroke-dasharray="7 4"'), (4, BLUE, "")):
    pts = " ".join(f"{px(i / 40 - 1):.1f},{py(legendre(n, i / 40 - 1)[0]):.1f}" for i in range(81))
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2"{dash}/>')
ticks = "".join(f"M{qx(x):.1f} {BOT}v4" for x in (-1, -0.5, 0, 0.5, 1))
out.append(f'<path d="M{qx(-1):.1f} {BOT}H{qx(1):.1f}{ticks}"/>')
out.append('<path d="' + "".join(f"M{qx(-1):.1f} {row(n)}H{qx(1):.1f}" for n in range(1, 8)) + '" opacity="0.3"/>')
links = []  # join each zero of p_n to its two neighbours in the row below
for n in range(1, 7):
    lower = sorted(x for x, _ in nodes(n + 1))
    for i, x in enumerate(sorted(x for x, _ in nodes(n))):
        links.append(f"M{qx(lower[i]):.1f} {row(n + 1)}L{qx(x):.1f} {row(n)}L{qx(lower[i + 1]):.1f} {row(n + 1)}")
out.append(f'<path d="{"".join(links)}" opacity="0.45" stroke-dasharray="2 3"/>')
out.append("</g>")

for x, _ in nodes(3):
    out.append(f'<rect x="{px(x) - 4.5:.1f}" y="{py(0) - 4.5:.1f}" width="9" height="9" fill="{RED}"/>')
for x, _ in nodes(4):
    out.append(f'<circle cx="{px(x):.1f}" cy="{py(0):.1f}" r="5" fill="{BLUE}"/>')
for n in range(1, 8):
    for x, w in nodes(n):
        out.append(f'<circle cx="{qx(x):.1f}" cy="{row(n)}" r="{7 * sqrt(w):.1f}" fill="{BLUE}"/>')


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{extra}>{s}</text>')


for f in (px, qx):
    for x in (-1, -0.5, 0, 0.5, 1):
        text(f(x), BOT + 17, f"{x:g}".replace("-", "−"))
    text(f(0), BOT + 36, '<tspan font-style="italic">x</tspan>')
for y in (-1, -0.5, 0, 0.5, 1):
    text(px(-1) - 8, py(y) + 4, f"{y:g}".replace("-", "−"), "end")
out.append(f'<path d="M96 20h26" stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"/>')
text(128, 24, sub("P", 3) + '<tspan dy="-3"> (squares)</tspan>', "start")
out.append(f'<path d="M212 20h26" stroke="{BLUE}" stroke-width="2"/>')
text(244, 24, sub("P", 4) + '<tspan dy="-3"> (dots)</tspan>', "start")
text(qx(0), 24, "zeros by degree; dot area = Gauss weight")
for n in range(1, 8):
    text(qx(-1) - 8, row(n) + 4, str(n), "end")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
