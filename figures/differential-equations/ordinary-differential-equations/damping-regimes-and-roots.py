"""Second-order linear ODEs: x'' + b x' + 25 x = 0 with x(0) = 1, x'(0) = 0.

(a) Solutions for four values of the damping coefficient b (in 1/s):
    b = 0: undamped, x = cos 5t;
    b = 2: underdamped, the page's example, x = e^(-t) (cos w t + sin(w t)/w), w = sqrt(24);
    b = 10: critical (b^2 = 4c), x = (1 + 5t) e^(-5t);
    b = 26: overdamped, roots -1 and -25, x = (25 e^(-t) - e^(-25 t)) / 24.
(b) The roots of r^2 + b r + 25 = 0 as b grows from 0 to 26: they start at +-5i, move along
    the circle |r| = 5 while complex, meet at r = -5 when b = 10, and then split along the
    real axis towards -1 and -25.
Used by content/differential-equations/ordinary-differential-equations/second-order-linear-odes.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/ordinary-differential-equations/damping-regimes-and-roots.py
"""
import cmath
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
C = 25.0
W24 = math.sqrt(24)


def solution(b):
    """x(t) for x'' + b x' + 25 x = 0, x(0) = 1, x'(0) = 0, from the characteristic roots."""
    disc = b * b - 4 * C
    if abs(disc) < 1e-12:                                   # repeated root r = -b/2
        r = -b / 2
        return lambda t: (1 - r * t) * math.exp(r * t)
    if disc < 0:                                            # complex roots alpha +- i beta
        al, be = -b / 2, math.sqrt(-disc) / 2
        return lambda t: math.exp(al * t) * (math.cos(be * t) - al / be * math.sin(be * t))
    rp, rm = (-b + math.sqrt(disc)) / 2, (-b - math.sqrt(disc)) / 2
    A = -rm / (rp - rm)                                     # A + B = 1, A rp + B rm = 0
    return lambda t: A * math.exp(rp * t) + (1 - A) * math.exp(rm * t)


# checks against the closed forms quoted in the docstring and on the page
assert abs(solution(2)(0.7) - math.exp(-0.7) * (math.cos(W24 * 0.7) + math.sin(W24 * 0.7) / W24)) < 1e-12
assert abs(solution(26)(0.3) - (25 * math.exp(-0.3) - math.exp(-7.5)) / 24) < 1e-12
assert abs(solution(10)(0.3) - (1 + 1.5) * math.exp(-1.5)) < 1e-12

W, H = 720, 340
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="sans-serif">']


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}"{extra}>{s}</text>')


def path(pts, colour, width=2, dash=None):
    d = " ".join(f"{'M' if i == 0 else 'L'} {x:.0f} {y:.0f}" for i, (x, y) in enumerate(pts))
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}"{da}/>')


GREY = "#8a847e"
STYLES = [(0, GREY, 1.5, "6 3", "b = 0 (undamped)"), (2, RED, 2.2, None, "b = 2 (page example)"),
          (10, BLUE, 2.2, "8 3 2 3", "b = 10 (critical)"), (26, GREEN, 2.2, "3 2", "b = 26 (overdamped)")]

# (a) time responses
x0, x1, y0, y1 = 70, 350, 40, 240
TMAX = 3.0
sx = lambda t: x0 + (x1 - x0) * t / TMAX
sy = lambda v: (y0 + y1) / 2 - (y1 - y0) / 2 * v / 1.05
text((x0 + x1) / 2, 26, "(a) x(t) for x\u2033 + b x\u2032 + 25 x = 0", size=13)
out.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="{INK}" stroke-width="1.5"/>')
out.append(f'<line x1="{x0}" y1="{sy(0):.0f}" x2="{x1}" y2="{sy(0):.0f}" stroke="{INK}" stroke-width="1.5"/>')
for t in (0, 1, 2, 3):
    out.append(f'<line x1="{sx(t):.0f}" y1="{sy(0):.0f}" x2="{sx(t):.0f}" y2="{sy(0) + 5:.0f}" stroke="{INK}"/>')
    text(sx(t), y1 + 16, str(t))
for v in (-1, -0.5, 0, 0.5, 1):
    out.append(f'<line x1="{x0 - 5}" y1="{sy(v):.0f}" x2="{x0}" y2="{sy(v):.0f}" stroke="{INK}"/>')
    text(x0 - 9, sy(v) + 4, f"{v:g}", anchor="end")
text((x0 + x1) / 2, y1 + 34, "time t (s)", size=13)
out.append(f'<text x="{x0 - 44}" y="{(y0 + y1) / 2}" fill="{INK}" font-size="13" text-anchor="middle" '
           f'transform="rotate(-90 {x0 - 44} {(y0 + y1) / 2})">x (m)</text>')
N = 150
ts = [TMAX * i / N for i in range(N + 1)]
for b, colour, width, dash, label in STYLES:
    x = solution(b)
    path([(sx(t), sy(x(t))) for t in ts], colour, width, dash)
for n, (b, colour, width, dash, label) in enumerate(STYLES):     # legend below the panel
    lx, ly = x0 - 30 + (n % 2) * 160, y1 + 62 + (n // 2) * 18
    path([(lx, ly - 4), (lx + 24, ly - 4)], colour, width, dash)
    text(lx + 30, ly, label, colour, 11, "start")

# (b) root locus
cx, cy, k = 676, 120, 10.4                                  # origin of the complex plane, px per unit
text(560, 26, "(b) roots of r\u00b2 + b r + 25 = 0", size=13)
out.append(f'<line x1="{cx - 26.5 * k:.0f}" y1="{cy}" x2="{cx + 2.5 * k:.0f}" y2="{cy}" stroke="{INK}" stroke-width="1.2"/>')
out.append(f'<line x1="{cx}" y1="{cy - 6.5 * k:.0f}" x2="{cx}" y2="{cy + 6.5 * k:.0f}" stroke="{INK}" stroke-width="1.2"/>')
text(cx + 2.5 * k, cy + 30, "Re r", INK, 11, "end")
text(cx - 5, cy - 6.5 * k + 6, "Im r", INK, 11, "end")
for v in (-25, -20, -15, -10, -5):
    out.append(f'<line x1="{cx + v * k:.0f}" y1="{cy}" x2="{cx + v * k:.0f}" y2="{cy + 4}" stroke="{INK}"/>')
    text(cx + v * k, cy + 17, f"\u2212{-v}", INK, 11)
for v in (-5, 5):
    out.append(f'<line x1="{cx}" y1="{cy - v * k:.0f}" x2="{cx + 4}" y2="{cy - v * k:.0f}" stroke="{INK}"/>')
    text(cx + 7, cy - v * k + 4, ("" if v > 0 else "\u2212") + "5i", INK, 11, "start")
up, down = [], []
for i in range(0, 61):                                      # complex branch, 0 <= b <= 10
    b = 10 * i / 60
    r = (-b + cmath.sqrt(b * b - 4 * C)) / 2
    up.append((cx + r.real * k, cy - r.imag * k))
    down.append((cx + r.real * k, cy + r.imag * k))
path(up, BLUE, 2)
path(down, BLUE, 2)
path([(cx - 1 * k, cy), (cx - 25 * k, cy)], GREEN, 3.5)     # real branch, 10 <= b <= 26
marks = [(0, [5j, -5j]), (2, [-1 + W24 * 1j, -1 - W24 * 1j]), (10, [-5]), (26, [-1, -25])]
for (b, rs), (_, colour, _, _, _) in zip(marks, STYLES):
    for r in rs:
        r = complex(r)
        out.append(f'<circle cx="{cx + r.real * k:.0f}" cy="{cy - r.imag * k:.0f}" r="4.2" '
                   f'fill="{colour}" stroke="white" stroke-width="1"/>')
text(cx - 5 * k, cy - 10, "\u22125 (b = 10)", BLUE, 11)
text(cx - 25 * k + 4, cy - 10, "\u221225 (b = 26)", GREEN, 11)
rows = [("b = 0: roots \u00b15i", GREY), ("b = 2: roots \u22121 \u00b1 4.90i", RED),
        ("b = 10: double root \u22125", BLUE), ("b = 26: roots \u22121 and \u221225", GREEN),
        ("as b grows, complex roots follow the circle", BLUE),
        ("|r| = 5 (thin), real roots the axis (thick)", GREEN)]
for n, (row, colour) in enumerate(rows):
    text(410, cy + 52 + n * 17 + (8 if n >= 4 else 0), row, colour, 11, "start")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")

if __name__ == "__main__":
    for b in (0, 2, 10, 26):
        print(b, [round(solution(b)(t), 4) for t in (0, 0.5, 1, 2)])
