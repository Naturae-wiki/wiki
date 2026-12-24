"""Accuracy and stability of one-step methods for ordinary differential equations.

Left: error at t = 1 for y' = -y, y(0) = 1, against the step h, for Euler, midpoint and RK4.
Right: explicit Euler on y' = -lambda y with h lambda = 0.5, 1.5 and 2.1 against the exact decay.
Used by content/numerical-analysis/differential-equations/numerical-integration-of-odes.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/numerical-analysis/differential-equations/ode-order-and-stability.py
"""
from math import exp, log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1.0, dash=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dash}/>')


def line(pts, color=INK, width=1.8, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


def dot(kind, x, y, color, r=3.5):
    if kind == "circle":
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')
    elif kind == "square":
        out.append(f'<rect x="{x - r:.1f}" y="{y - r:.1f}" width="{2 * r}" height="{2 * r}" fill="{color}"/>')
    else:
        out.append(f'<path d="M{x:.1f} {y - r - 1:.1f}l{r + 1} {2 * r}h-{2 * r + 2}z" fill="{color}"/>')


def scale(a, b, pa, pb):
    """Linear map sending the data interval [a, b] to the pixels [pa, pb]."""
    return lambda v: pa + (v - a) / (b - a) * (pb - pa)


def num(v):
    return f"{v:g}".replace("-", "−")


def axes(X, Y, xr, yr, xt, yt):
    """Frame at the left and bottom of a plot, with numbered ticks."""
    path(f"M{X(xr[0]):.1f} {Y(yr[1]):.1f}V{Y(yr[0]):.1f}H{X(xr[1]):.1f}"
         + "".join(f"M{X(v):.1f} {Y(yr[0]):.1f}v4" for v in xt)
         + "".join(f"M{X(xr[0]):.1f} {Y(v):.1f}h-4" for v in yt))
    for v in xt:
        text(X(v), Y(yr[0]) + 17, num(v), "middle")
    for v in yt:
        text(X(xr[0]) - 7, Y(v) + 4, num(v), "end")


def save(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([svg, *out, "</svg>"]) + "\n", encoding="utf-8")


def f(y):
    return -y


def euler(y, h):
    return y + h * f(y)


def midpoint(y, h):
    return y + h * f(y + h / 2 * f(y))


def rk4(y, h):
    k1 = f(y)
    k2 = f(y + h / 2 * k1)
    k3 = f(y + h / 2 * k2)
    k4 = f(y + h * k3)
    return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


# --- Left: error at t = 1 for y' = -y against the step, logarithmic axes ---
X, Y = scale(-2.2, 0, 70, 320), scale(-12, 0, 250, 34)
path(f"M70 34V250H320" + "".join(f"M{X(v):.1f} 250v4" for v in (-2, -1, 0))
     + "".join(f"M70 {Y(v):.1f}h-4" for v in range(-12, 1, 3)))
for v, s in ((-2, "0.01"), (-1, "0.1"), (0, "1")):
    text(X(v), 267, s, "middle")
for v in range(-12, 1, 3):
    if v == 0:
        text(63, Y(v) + 4, "1", "end")
    else:
        text(40, Y(v) + 5, "10", "end")
        text(41, Y(v) - 1, num(v), extra=' font-size="11"')
for step, color, kind, dash in ((euler, RED, "circle", ""), (midpoint, OCHRE, "triangle", "6 3"),
                                (rk4, BLUE, "square", "2 3")):
    pts = []
    for n in (1, 2, 4, 8, 16, 32, 64, 128):
        y = 1.0
        for _ in range(n):
            y = step(y, 1 / n)
        pts.append((X(log10(1 / n)), Y(log10(abs(y - exp(-1))))))
    line(pts, color, 1.4, dash)
    for x, y in pts:
        dot(kind, x, y, color, 3)
text(78, 58, "Euler, slope 1", color=RED)
text(105, 134, "midpoint, slope 2", color=OCHRE)
text(140, 212, "RK4, slope 4", color=BLUE)
text(195, 288, f"step {it('h')}", "middle")
vtext(10, 142, f"error at {it('t')} = 1")

# --- Right: explicit Euler on y' = -lambda y for three values of h lambda ---
X, Y = scale(0, 12, 395, 640), scale(-2.6, 2.6, 250, 34)
axes(X, Y, (0, 12), (-2.6, 2.6), range(0, 13, 3), (-2, -1, 0, 1, 2))
path(f"M395 {Y(0):.1f}H640", INK, 0.6)
line([(X(i / 4), Y(exp(-i / 4))) for i in range(49)], INK, 2.2)
for z, color, kind, dash in ((0.5, GREEN, "triangle", ""), (1.5, BLUE, "square", "2 3"),
                             (2.1, RED, "circle", "6 3")):
    pts = [(X(n * z), Y((1 - z) ** n)) for n in range(int(12 / z) + 1)]
    line(pts, color, 1.2, dash)
    for x, y in pts:
        dot(kind, x, y, color, 3)
for i, (s, c, k) in enumerate(((f"{it('hλ')} = 2.1", RED, "circle"), (f"{it('hλ')} = 1.5", BLUE, "square"),
                               (f"{it('hλ')} = 0.5", GREEN, "triangle"))):
    dot(k, 407 + 80 * i, 20, c, 3)
    text(415 + 80 * i, 24, s, color=c)
text(517, 288, f"{it('λt')}  (thick line: exact solution)", "middle")
vtext(360, 142, f"{it('y')}")
save(660, 300)
