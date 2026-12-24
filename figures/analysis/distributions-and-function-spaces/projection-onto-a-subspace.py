"""The projection theorem, for f(x) = x and the span M of sin x and sin 2x in L2(-pi, pi).

Left: f, its projection and the error as a right triangle drawn to scale (the lengths are the
norms). Right: the same three functions as graphs.
Used by content/analysis/distributions-and-function-spaces/hilbert-spaces.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/distributions-and-function-spaces/projection-onto-a-subspace.py
"""
from math import pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 290
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none", opacity=""):
    """Stroked path; dash and opacity are optional."""
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    opacity = f' fill-opacity="{opacity}"' if opacity else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dash}{opacity}/>')


def poly(points):
    """Pixel points -> path data."""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)


def frange(a, b, n):
    return [a + (b - a) * i / n for i in range(n + 1)]


def num(v):
    """Number as a label, with a real minus sign."""
    return f"{v:g}".replace("-", "−")


NORM = sqrt(2 * pi ** 3 / 3)          # norm of f
PROJ = sqrt(5 * pi)                   # norm of 2 sin x - sin 2x
ERR = sqrt(NORM ** 2 - PROJ ** 2)     # norm of the difference
S = 48                                # pixels per unit of norm

# --- Left: geometry ---
ox, oy = 62, 205
tx, ty = ox + S * PROJ, oy - S * ERR
path("M22 235L72 172H308L272 235Z", BLUE, 1, fill=BLUE, opacity="0.12")
text(34, 229, it("M"), "start", BLUE, ' font-size="14"')
path(f"M{ox} {oy}L{tx:.1f} {ty:.1f}l-10.3 1.2m10.3 -1.2l-5.9 8.6", INK, 2.5)
path(f"M{ox} {oy}H{tx:.1f}l-9 -4.5m9 4.5l-9 4.5", BLUE, 2.5)
path(f"M{tx:.1f} {oy}V{ty:.1f}", RED, 2, "6 4")
path(f"M{tx - 11:.1f} {oy}v-11h11", INK, 1)
text(148, 130, f"f, length {NORM:.2f}", "end")
text(ox + S * PROJ / 2, oy + 18, f"projection, {PROJ:.2f}", "middle", BLUE)
text(tx + 8, oy - S * ERR / 2, "error,", "start", RED)
text(tx + 8, oy - S * ERR / 2 + 15, f"{ERR:.2f}", "start", RED)
text(165, 20, "as vectors")


# --- Right: the same functions ---
def rx(x):
    return 500 + 41 * x


def ry(v):
    return 140 - 32 * v


def proj(x):
    return 2 * sin(x) - sin(2 * x)


xs = frange(-pi, pi, 60)
path(poly([(rx(x), ry(x)) for x in xs] + [(rx(x), ry(proj(x))) for x in reversed(xs)]) + "Z", "none", 0,
     fill=RED, opacity="0.22")
path(f"M{rx(-pi):.1f} {ry(0)}H{rx(pi) + 14:.1f}l-6 -3m6 3l-6 3M{rx(0)} {ry(-3.2):.1f}V{ry(3.2):.1f}")
path(f"M{rx(-pi):.1f} {ry(-pi):.1f}L{rx(pi):.1f} {ry(pi):.1f}", INK, 2)
path(poly([(rx(x), ry(proj(x))) for x in xs]), BLUE, 2, "7 4")
path(f"M{rx(-pi):.1f} {ry(0) - 3}v6M{rx(pi):.1f} {ry(0) - 3}v6M{rx(0) - 3} {ry(2)}h6M{rx(0) - 3} {ry(-2)}h6")
text(rx(-pi), ry(0) - 8, f"−{it('π')}")
text(rx(pi), ry(0) + 17, it("π"))
text(rx(0) - 8, ry(2) + 4, "2", "end")
text(rx(0) + 8, ry(-2) + 4, "−2", "start")
text(500, 20, "as functions")
path("M392 262h26", INK, 2)
text(424, 266, f"{it('f')} = {it('x')}", "start")
path("M480 262h26", BLUE, 2, "7 4")
text(512, 266, f"2 sin {it('x')} − sin 2{it('x')}", "start")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
