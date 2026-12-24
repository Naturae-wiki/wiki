"""Curves joining (0,0) and (1,1), and the length functional along a one-parameter family.

Left: the straight line y = x and its variations y = x + e sin(pi x). Right: the length J(e) of
each member of the family, an ordinary function of e whose graph is flat at e = 0.
Used by content/analysis/variational-and-asymptotic-methods/calculus-of-variations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/variational-and-asymptotic-methods/length-of-varied-curves.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def line(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def marker(kind, x, y, color):
    """Circle, square or triangle, so that colour is never the only cue."""
    if kind == "circle":
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{color}"/>')
    elif kind == "square":
        out.append(f'<rect x="{x - 3.8:.1f}" y="{y - 3.8:.1f}" width="7.6" height="7.6" fill="{color}"/>')
    else:
        path(f"M{x:.1f} {y - 5:.1f}l4.8 8.4h-9.6z", color, 1, "", color)


def length(e, n=2000):
    """Length of y = x + e sin(pi x) on [0, 1], midpoint rule."""
    return sum(sqrt(1 + (1 + e * pi * cos(pi * (i + 0.5) / n)) ** 2) for i in range(n)) / n


FAMILY = [(0.0, INK, "circle", "", "0"), (0.2, RED, "square", "7 4", "0.2"),
          (0.4, BLUE, "triangle", "2 4", "0.4"), (-0.2, GREEN, "square", "9 3 2 3", "−0.2")]

# --- Left: the curves ---
def lx(x): return 46 + 230 * x
def ly(y): return 262 - 195 * y

path(f"M{lx(0)} 28V{ly(0)}H{lx(1.1):.1f}M{lx(1)} {ly(0)}v4M{lx(0)} {ly(1)}h-4")
for e, color, kind, dash, label in FAMILY:
    line([(lx(i / 40), ly(i / 40 + e * sin(pi * i / 40))) for i in range(41)], color, 2.2, dash)
    marker(kind, lx(0.5), ly(0.5 + e), color)
for i, (e, color, kind, dash, label) in enumerate((FAMILY[2], FAMILY[1], FAMILY[0], FAMILY[3])):
    y = 203 + 16 * i
    path(f"M184 {y}h34", color, 2, dash); marker(kind, 201, y, color)
    text(224, y + 4, f'{it("ε")} = {label}', "start", color)
for x, y in ((0, 0), (1, 1)):
    out.append(f'<circle cx="{lx(x)}" cy="{ly(y)}" r="4.5" fill="white" stroke="{INK}" stroke-width="1.5"/>')
text(lx(0), ly(0) + 18, "0", "middle"); text(lx(1), ly(0) + 18, "1", "middle")
text(lx(0) - 8, ly(1) + 4, "1", "end")
text(lx(0.55), ly(0) + 36, it("x"), "middle"); text(lx(0) - 14, 34, it("y"), "end")
text(lx(0.55), 16, f'{it("y")} = {it("x")} + {it("ε")} sin(π{it("x")})', "middle")

# --- Right: J against e ---
def rx(e): return 505 + e / 0.5 * 130
def ry(j): return 262 - (j - 1.38) / 0.27 * 225

path(f"M{rx(-0.5)} 28V{ry(1.38)}H{rx(0.5) + 8}")
path("".join(f"M{rx(t / 10):.1f} 262v4" for t in (-4, -2, 0, 2, 4))
     + "".join(f"M{rx(-0.5)} {ry(j):.1f}h-4" for j in (1.4, 1.5, 1.6)))
line([(rx(-0.45 + 0.9 * i / 36), ry(length(-0.45 + 0.9 * i / 36))) for i in range(37)])
path(f"M{rx(-0.3)} {ry(sqrt(2)):.1f}H{rx(0.3)}", OCHRE, 1.5, "5 3")
for e, color, kind, _, _ in FAMILY:
    marker(kind, rx(e), ry(length(e)), color)
for t in (-4, -2, 0, 2, 4):
    text(rx(t / 10), 280, f"{t / 10:g}".replace("-", "−"), "middle")
for j in (1.4, 1.5, 1.6):
    text(rx(-0.5) - 8, ry(j) + 4, f"{j}", "end")
text(505, 298, it("ε"), "middle"); text(505, 16, f'length {it("J")}({it("ε")})', "middle")
text(505, 118, "flat at the bottom:", "middle", OCHRE); text(505, 134, "first variation is zero", "middle", OCHRE)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
