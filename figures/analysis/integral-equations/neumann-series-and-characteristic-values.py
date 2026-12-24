"""Fredholm equation phi = x + lambda * integral of K phi, K(x,t) = min(x,t) (1 - max(x,t)) on [0,1].

The exact solution is sin(k x) / sin(k), k = sqrt(lambda). Left: partial sums of the Neumann
series at lambda = 4. Right: phi(1/4) against lambda, with poles at n^2 pi^2.
Used by content/analysis/integral-equations/fredholm-equations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/integral-equations/neumann-series-and-characteristic-values.py
"""
from math import pi, sin, sinh, sqrt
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


def phi(x, lam):
    k = sqrt(abs(lam))
    return x if k < 1e-6 else sin(k * x) / sin(k) if lam > 0 else sinh(k * x) / sinh(k)


def iterates(lam, count, n=200):
    """Neumann partial sums on a grid; the integral uses the trapezoidal rule."""
    xs = [i / n for i in range(n + 1)]
    sums = [xs]
    for _ in range(count):
        p = sums[-1]
        sums.append([x + lam / n * sum(min(x, t) * (1 - max(x, t)) * v for t, v in zip(xs, p)) for x in xs])
    return sums


# --- Left ---
def lx(x): return 46 + 232 * x
def ly(y): return 262 - 195 * y

path(f"M{lx(0)} 28V{ly(0)}H{lx(1.05):.1f}")
for v, s in ((0, "0"), (0.5, "0.5"), (1, "1")):
    path(f"M{lx(v)} {ly(0)}v4M{lx(0)} {ly(v)}h-4")
    text(lx(v), ly(0) + 18, s, "middle"); text(lx(0) - 8, ly(v) + 4, s, "end")
line([(lx(i / 40), ly(phi(i / 40, 4))) for i in range(41)], INK, 2.4)
sums = iterates(4, 2)
for p, color, dash in zip(sums, (RED, BLUE, GREEN), ("7 4", "2 4", "9 3 2 3")):
    line([(lx(i / 200), ly(p[i])) for i in range(0, 201, 8)], color, 1.8, dash)
for i, (s, color, dash) in enumerate((("exact", INK, ""), ("2 terms added", GREEN, "9 3 2 3"),
                                      ("1 term added", BLUE, "2 4"), (f'{it("φ")} = {it("f")} = {it("x")}', RED, "7 4"))):
    path(f"M150 {188 + 17 * i}h30", color, 2, dash); text(186, 192 + 17 * i, s, "start", color)
text(lx(0.5), 16, f'solution {it("φ")}({it("x")}) at {it("λ")} = 4', "middle"); text(lx(0.5), 298, it("x"), "middle")

# --- Right ---
LO, HI, TOP = -15.0, 100.0, 4.0
def rx(v): return 345 + (v - LO) / (HI - LO) * 300
def ry(y): return 145 - y / TOP * 117

path(f"M{rx(LO)} 28V262H{rx(HI) + 5}M{rx(LO)} {ry(0)}H{rx(HI) + 5}", INK, 0.9)
x0, x1 = rx(-pi * pi), rx(pi * pi)
out.append(f'<rect x="{x0:.1f}" y="28" width="{x1 - x0:.1f}" height="234" fill="{OCHRE}" fill-opacity="0.16"/>')
for v in (0, 25, 50, 75, 100):
    path(f"M{rx(v):.1f} 262v4"); text(rx(v), 280, v, "middle")
for v in (-4, -2, 0, 2, 4):
    path(f"M{rx(LO)} {ry(v)}h-4"); text(rx(LO) - 8, ry(v) + 4, str(v).replace("-", "−"), "end")
edges = [LO, pi ** 2, 4 * pi ** 2, 9 * pi ** 2, HI]
for a, b in zip(edges, edges[1:]):
    pts = [(a + (b - a) * i / 400) for i in range(1, 400)]
    pts = [(v, phi(0.25, v)) for v in pts]
    pts = [p for p in pts if abs(p[1]) <= TOP]
    step = max(1, len(pts) // 40)
    keep = pts[::step] + [pts[-1]]
    line([(rx(v), ry(y)) for v, y in keep], BLUE, 2)
for n, s in ((1, "π²"), (2, "4π²"), (3, "9π²")):
    path(f"M{rx(n * n * pi * pi):.1f} 28V262", RED, 1.3, "5 3")
    text(rx(n * n * pi * pi) + (-4 if n == 2 else 4), 38, s, "end" if n == 2 else "start", RED)
text(495, 16, f'{it("φ")}(1/4) against {it("λ")}', "middle"); text(495, 298, it("λ"), "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
