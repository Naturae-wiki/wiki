"""Continuous ramps converging to a step in the L2 norm but not uniformly.

Left: f_n(x) = nx clipped to [-1, 1], for n = 1, 3 and 10, and the step sgn(x). Right: the L2
distance on (-1, 1), sqrt(2 / (3n)), and the largest gap, which stays equal to 1.
Used by content/analysis/distributions-and-function-spaces/l2-spaces.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/distributions-and-function-spaces/l2-convergence-of-ramps.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 280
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


def lx(x):
    return 165 + 125 * x


def ly(v):
    return 135 - 85 * v


def rx(n):
    return 395 + 23.5 * n


def ry(d):
    return 230 - 170 * d


def ramp(n, x):
    return max(-1.0, min(1.0, n * x))


def distance(n, steps=20000):
    """L2 distance from the ramp to the step, by the midpoint rule on (0, 1), doubled by symmetry."""
    h = 1 / steps
    return sqrt(2 * h * sum((1 - ramp(n, (i + 0.5) * h)) ** 2 for i in range(steps)))


# --- Left: ramps and step ---
path(f"M{lx(-1)} {ly(0)}H{lx(1.12)}l-6 -3m6 3l-6 3M{lx(0)} {ly(-1.12):.1f}V{ly(1.12):.1f}")
path(f"M{lx(-1)} {ly(-1)}H{lx(0)}M{lx(0)} {ly(1)}H{lx(1)}", OCHRE, 5)
for n, color, dash in ((1, BLUE, "2 3"), (3, GREEN, "7 4"), (10, RED, "")):
    path(poly([(lx(x), ly(ramp(n, x))) for x in (-1, -1 / n, 1 / n, 1)]), color, 2, dash)
for i, (label, color, dash, width) in enumerate(((f"{it('n')} = 1", BLUE, "2 3", 2), (f"{it('n')} = 3", GREEN, "7 4", 2),
                                                 (f"{it('n')} = 10", RED, "", 2), (f"step sgn {it('x')}", OCHRE, "", 5))):
    path(f"M192 {152 + 17 * i}h26", color, width, dash)
    text(224, 156 + 17 * i, label, "start")
for x in (-1, 1):
    path(f"M{lx(x)} {ly(0) - 3}v6")
text(lx(-1) + 2, ly(0) - 8, "−1", extra="")
text(lx(1), ly(0) - 8, "1")
text(lx(1.12), ly(0) + 16, it("x"))
text(lx(0) - 8, ly(1) + 4, "1", "end")
text(lx(0) + 8, ly(-1) + 9, "−1", "start")
text(lx(0), 20, "ramps approaching a step")

# --- Right: two notions of distance ---
path(f"M{rx(0)} 45V230H{rx(10.6):.1f}")
for n in (1, 3, 5, 10):
    path(f"M{rx(n)} 230v4")
    text(rx(n), 247, str(n))
for d in (0, 0.5, 1):
    path(f"M{rx(0)} {ry(d)}h-4")
    text(rx(0) - 8, ry(d) + 4, f"{d:g}", "end")
path(poly([(rx(n), ry(sqrt(2 / (3 * n)))) for n in frange(1, 10, 45)]), RED, 1)
path(f"M{rx(1)} {ry(1)}H{rx(10)}", INK, 1, "4 3")
for n in range(1, 11):
    out.append(f'<circle cx="{rx(n):.1f}" cy="{ry(distance(n)):.1f}" r="4" fill="{RED}"/>')
    out.append(f'<rect x="{rx(n) - 3.5:.1f}" y="{ry(1) - 3.5:.1f}" width="7" height="7" fill="{INK}"/>')
text(rx(5.5), ry(1) - 12, "largest gap: always 1")
text(rx(4.6), ry(0.47), f"{it('L')}² distance √(2/(3{it('n')}))", "start", RED)
text(rx(5.5), 268, "ramp steepness n")
text(rx(5.5), 20, "distance from the step")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
