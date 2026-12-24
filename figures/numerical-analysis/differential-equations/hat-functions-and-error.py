"""Linear finite elements for -u'' = 1 on (0, 1) with u(0) = u(1) = 0.

Left: the three hat functions scaled by the nodal values, their sum, and the exact solution.
Right: the error between the nodes for meshes of spacing 1/4 and 1/8.
Used by content/numerical-analysis/differential-equations/finite-element-methods.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/numerical-analysis/differential-equations/hat-functions-and-error.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript that ends with the baseline restored."""
    return f'<tspan dy="3" font-size="11">{s}</tspan><tspan dy="-3">\u200b</tspan>'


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


NODES = (0, 0.25, 0.5, 0.75, 1)


def u(x):
    """Exact solution of -u'' = 1 with u(0) = u(1) = 0."""
    return x * (1 - x) / 2


def uh(x, h):
    """Linear finite elements: exact at the nodes, straight in between."""
    a = min(int(x / h), round(1 / h) - 1) * h
    return u(a) + (x - a) / h * (u(a + h) - u(a))


# --- Left: scaled hats and their sum ---
X, Y = scale(0, 1, 62, 325), scale(0, 0.14, 250, 34)
axes(X, Y, (0, 1), (0, 0.14), NODES, (0, 0.05, 0.1))
for x, color, dash in ((0.25, OCHRE, "6 3"), (0.5, GREEN, "2 3"), (0.75, OCHRE, "6 3")):
    line([(X(x - 0.25), Y(0)), (X(x), Y(u(x))), (X(x + 0.25), Y(0))], color, 1.5, dash)
line([(X(i / 40), Y(u(i / 40))) for i in range(41)], RED, 1.4)
line([(X(x), Y(u(x))) for x in NODES], BLUE, 2.2)
for x in NODES:
    dot("circle", X(x), Y(u(x)), BLUE)
text(70, 22, "exact (thin curve)", color=RED)
text(190, 22, "finite elements", color=BLUE)
text(X(0.5), Y(0.062), f"{it('u')}{sub('2')}{it('φ')}{sub('2')}", "middle", GREEN)
text(X(0.17), Y(0.02), f"{it('u')}{sub('1')}{it('φ')}{sub('1')}", "middle", OCHRE)
text(X(0.83), Y(0.02), f"{it('u')}{sub('3')}{it('φ')}{sub('3')}", "middle", OCHRE)
text(X(0.5), 288, it("x"), "middle")
vtext(14, 142, it("u"))

# --- Right: error for two meshes ---
X, Y = scale(0, 1, 405, 645), scale(0, 0.009, 250, 34)
axes(X, Y, (0, 1), (0, 0.009), NODES, (0, 0.002, 0.004, 0.006, 0.008))
for h, color, dash in ((0.25, BLUE, ""), (0.125, RED, "5 2")):
    line([(X(i / 80), Y(u(i / 80) - uh(i / 80, h))) for i in range(81)], color, 1.6, dash)
text(X(0.02), 24, f"{it('h')} = 1/4 (solid)", color=BLUE)
text(X(0.5), 24, f"{it('h')} = 1/8 (dashed)", color=RED)
text(X(0.5), 288, it("x"), "middle")
vtext(350, 142, f"error {it('u')} − {it('u')}{sub('h')}")
save(660, 300)
