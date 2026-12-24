"""Energy of a harmonic oscillator against position, and its orbit in phase space.

Mass 0.20 kg on a spring of 80 N/m with amplitude 5 cm: total energy 0.10 J. Left: the parabola
U = k x^2 / 2 under the line E; the gap between them is K. Right: the ellipse in the (x, p) plane,
with twelve dots at equal intervals of time.
Used by content/mechanics/oscillations/energy-of-the-harmonic-oscillator.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/oscillations/energy-parabola-and-phase-ellipse.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def curve(f, a, b, n, X, Y, color=INK, width=2, dash=""):
    """Polyline of y = f(t) for t from a to b, through the pixel maps X and Y."""
    ts = [a + (b - a) * i / n for i in range(n + 1)]
    path("M" + "L".join(f"{X(t):.1f} {Y(f(t)):.1f}" for t in ts), color, width, dash)


def dot(x, y, color, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

M, K, A = 0.20, 80.0, 0.05
w = sqrt(K / M)
E = K * A * A / 2
Y0, Y1 = 250, 40


def X(x):                            # left plot, x in cm
    return 185 + x / 6 * 130


def Y(u):                            # energy in J
    return Y0 - u / 0.12 * (Y0 - Y1)


path(f"M{X(-6):.1f} {Y1 - 8}V{Y0}H{X(6):.1f}" + "".join(f"M{X(i):.1f} {Y0}v4" for i in range(-5, 6))
     + "".join(f"M{X(-6):.1f} {Y(u / 100):.1f}h-4" for u in (0, 2, 4, 6, 8, 10)))
curve(lambda x: K * (x / 100) ** 2 / 2, -5.4, 5.4, 44, X, Y, BLUE)
path(f"M{X(-6):.1f} {Y(E):.1f}H{X(6):.1f}", INK, 1.5, "7 4")
x1, u1 = 3, K * 0.03 ** 2 / 2
path(f"M{X(x1):.1f} {Y0}V{Y(u1):.1f}", BLUE, 4)
path(f"M{X(x1):.1f} {Y(u1):.1f}V{Y(E):.1f}", RED, 4, "4 2")
text(X(x1) + 9, Y(u1 / 2) + 12, f'{it("U")} = 0.036 J', "start", BLUE)
text(X(x1) - 8, Y((u1 + E) / 2) + 4, f'{it("K")} = 0.064 J', "end", RED)
text(X(0), Y(E) - 8, f'total energy {it("E")} = 0.10 J', "middle")
for s in (-5, 5):
    dot(X(s), Y(E), INK)
for i in range(-4, 5, 2):
    text(X(i), Y0 + 17, str(i).replace("-", "−"), "middle")
for u in (0, 2, 4, 6, 8, 10):
    text(X(-6) - 7, Y(u / 100) + 4, f"{u / 100:.2f}", "end")
text(X(0), Y0 + 40, f'position {it("x")} (cm)', "middle")
out.append(f'<text transform="translate(13 145) rotate(-90)" text-anchor="middle" fill="{INK}">energy (J)</text>')


def PX(x):                           # right plot, x in cm
    return 520 + x / 6 * 120


def PY(p):                           # p in kg m/s
    return 145 - p / 0.24 * 105


path(f"M{PX(-6):.1f} 145H{PX(6):.1f}M520 32V258")
pts = [(100 * A * cos(2 * pi * i / 60), -M * w * A * sin(2 * pi * i / 60)) for i in range(61)]
path("M" + "L".join(f"{PX(x):.1f} {PY(p):.1f}" for x, p in pts), GREEN, 2)
for i in range(12):
    dot(PX(100 * A * cos(pi * i / 6)), PY(-M * w * A * sin(pi * i / 6)), GREEN)
# Arrowheads halfway between dots: clockwise motion.
for i in (1, 7, 13, 19):
    th = pi * i / 12
    x, y = PX(100 * A * cos(th)), PY(-M * w * A * sin(th))
    x2, y2 = PX(100 * A * cos(th + 0.05)), PY(-M * w * A * sin(th + 0.05))
    n = sqrt((x2 - x) ** 2 + (y2 - y) ** 2)
    c, s = (x2 - x) / n, (y2 - y) / n
    path(f"M{x + 6 * c:.1f} {y + 6 * s:.1f}L{x - 5 * c + 5 * s:.1f} {y - 5 * s - 5 * c:.1f}"
         f"L{x - 5 * c - 5 * s:.1f} {y - 5 * s + 5 * c:.1f}Z", GREEN, 1, "", GREEN)
text(PX(5) + 5, 141, "5")
text(PX(-5) - 5, 141, "−5", "end")
text(526, PY(0.2) - 6, "0.2")
text(526, PY(-0.2) + 15, "−0.2")
text(520, 24, f'momentum {it("p")} (kg m/s)', "middle")
text(520, Y0 + 40, f'position {it("x")} (cm)', "middle")
text(476, 112, "area", "middle", GREEN)
text(476, 128, f'2π{it("E")}/{it("ω")}', "middle", GREEN)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
