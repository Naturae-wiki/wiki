"""Volterra equation phi(x) = 1 - integral from 0 to x of (x - t) phi(t) dt, solution cos x.

Left: the part of the (t, x) square where a Volterra kernel acts. Right: partial sums of the
Neumann series, which follow the exact solution further out with every term.
Used by content/analysis/integral-equations/volterra-equations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/integral-equations/causal-domain-and-iterates.py
"""
from math import cos, factorial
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


# --- Left: domain of integration ---
def lx(t): return 46 + 205 * t
def ly(x): return 262 - 205 * x

out.append(f'<path d="M{lx(0)} {ly(0)}V{ly(1)}H{lx(1)}z" fill="{BLUE}" fill-opacity="0.18"/>')
path(f"M{lx(0)} {ly(1)}H{lx(1)}V{ly(0)}", INK, 1, "4 3")
path(f"M{lx(0)} 34V{ly(0)}H{lx(1.12):.1f}")
path(f"M{lx(0)} {ly(0)}L{lx(1)} {ly(1)}", BLUE, 2)
path(f"M{lx(0)} {ly(0.7)}H{lx(0.7)}", RED, 3)
marker("circle", lx(0.7), ly(0.7), RED)
path(f"M{lx(0.7)} {ly(0.7)}V{ly(0)}", RED, 1, "2 3")
text(lx(0.7), ly(0) + 18, f'{it("t")} = {it("x")}', "middle", RED); text(lx(0), ly(0) + 18, "0", "middle")
text(lx(0) - 8, ly(0.7) + 4, it("x"), "end", RED)
text(lx(0.06), ly(0.7) - 8, "past values used", "start", RED)
text(lx(0.86), ly(0.42), f'{it("K")} = 0', "middle"); text(lx(0.86), ly(0.42) + 16, "(future)", "middle")
text(lx(1.12) + 5, ly(0) + 4, it("t")); text(lx(0) - 8, 42, it("x"), "end")
text(lx(0.5), 16, "where the kernel acts", "middle")

# --- Right: Neumann partial sums ---
def rx(x): return 345 + 36.5 * x
def ry(y): return 145 - 58 * y

def partial(x, n):
    return sum((-1) ** k * x ** (2 * k) / factorial(2 * k) for k in range(n + 1))


path(f"M{rx(0)} 28V262M{rx(0)} {ry(0)}H{rx(8) + 6}")
for v in (2, 4, 6, 8):
    path(f"M{rx(v)} {ry(0)}v4"); text(rx(v) + (0 if v != 8 else -3), 280, v, "middle"); path(f"M{rx(v)} 262v4")
path(f"M{rx(0)} 262H{rx(8) + 6}", INK, 0.8)
for v in (-2, -1, 0, 1, 2):
    path(f"M{rx(0)} {ry(v)}h-4"); text(rx(0) - 8, ry(v) + 4, str(v).replace("-", "−"), "end")
line([(rx(i / 8), ry(cos(i / 8))) for i in range(65)], INK, 2.6)
for n, color, dash, dx, dy, anchor in ((1, RED, "7 4", 6, -2, "start"), (3, BLUE, "2 4", 5, -4, "start"),
                               (6, GREEN, "9 3 2 3", -7, 8, "end")):
    pts = [(i / 20, partial(i / 20, n)) for i in range(161)]
    end = next((i for i, p in enumerate(pts) if abs(p[1]) > 2), len(pts))
    pts = pts[:end:4] + [pts[end - 1]]
    line([(rx(x), ry(y)) for x, y in pts], color, 1.8, dash)
    text(rx(pts[-1][0]) + dx, ry(pts[-1][1]) + dy, f'{it("n")} = {n}', anchor, color)
text(rx(0.9), ry(1.25), f'exact, cos {it("x")}')
text(rx(4), 16, f'partial sums up to order {it("n")}', "middle"); text(rx(4), 298, it("x"), "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
