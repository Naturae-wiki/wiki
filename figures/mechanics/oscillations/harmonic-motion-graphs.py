"""Position, velocity and acceleration of a harmonic oscillator against time, one above the other.

Block of 0.5 kg on a spring of 200 N/m, starting at x = 3 cm with v = -0.8 m/s, so that the
amplitude is 5 cm, the largest speed 1 m/s and the largest acceleration 20 m/s^2.
Used by content/mechanics/oscillations/harmonic-oscillator.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/oscillations/harmonic-motion-graphs.py
"""
from math import atan2, cos, hypot, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 430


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

M, K, X0, V0 = 0.5, 200.0, 0.03, -0.8
w0 = sqrt(K / M)
A = hypot(X0, V0 / w0)
phi = atan2(-V0 / w0, X0)
T = 2 * pi / w0
t_turn = (pi - phi) / w0            # first instant at x = -A
t_eq = t_turn + T / 4               # next passage through x = 0
T_END = 0.7


def X(t):
    return 88 + t / T_END * 540


PANELS = [  # centre row, function, largest value, tick label, name, colour, dash
    (85, lambda t: 100 * A * cos(w0 * t + phi), 5, "5", f'{it("x")} (cm)', BLUE, ""),
    (205, lambda t: -A * w0 * sin(w0 * t + phi), 1, "1", f'{it("v")} (m/s)', RED, "8 3"),
    (325, lambda t: -A * w0 ** 2 * cos(w0 * t + phi), 20, "20", f'{it("a")} (m/s²)', GREEN, "3 3"),
]
for t in (t_turn, t_eq):
    path(f"M{X(t):.1f} 30V380", INK, 1, "2 3")
for yc, f, top, tick, name, color, dash in PANELS:
    def Y(v, yc=yc, top=top):
        return yc - 42 * v / top

    path(f"M{X(0):.1f} {yc - 50}V{yc + 50}M{X(0):.1f} {yc}H{X(T_END):.1f}"
         f"M{X(0):.1f} {yc - 42}h-4M{X(0):.1f} {yc + 42}h-4M{X(0):.1f} {yc}h-4")
    curve(f, 0, T_END, 90, X, Y, color, 2, dash)
    for t in (t_turn, t_eq):
        dot(X(t), Y(f(t)), color)
    text(X(0) - 8, yc - 38, tick, "end")
    text(X(0) - 8, yc + 4, "0", "end")
    text(X(0) - 8, yc + 46, "−" + tick, "end")
    out.append(f'<text transform="translate(30 {yc}) rotate(-90)" text-anchor="middle" fill="{color}">{name}</text>')
text(X(t_turn) + 8, 20, "turning point", "end")
text(X(t_eq) - 8, 20, "equilibrium")
# The period, between two successive minima of x.
ya = 144
path(f"M{X(t_turn):.1f} {ya}H{X(t_turn + T):.1f}m-6 -3l6 3l-6 3M{X(t_turn) + 6:.1f} {ya - 3}l-6 3l6 3")
path(f"M{X(t_turn + T):.1f} 127V{ya + 5}")
text(X(t_turn + 0.62 * T), ya - 5, f'period {it("T")} = 0.314 s', "middle")
path(f"M{X(0):.1f} 380H{X(T_END):.1f}" + "".join(f"M{X(i / 10):.1f} 380v4" for i in range(8)))
for i in range(8):
    text(X(i / 10), 398, f"{i / 10:.1f}", "middle")
text(X(T_END / 2), 420, f'time {it("t")} (s)', "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
