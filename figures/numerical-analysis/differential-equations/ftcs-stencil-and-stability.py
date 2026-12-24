"""The explicit (FTCS) finite difference scheme for the heat equation.

Left: the stencil, with the weight of each old value in the new one.
Right: a unit spike after 6 steps with r = 0.4 (smooth spreading) and r = 0.6 (growing zigzag).
Used by content/numerical-analysis/differential-equations/finite-difference-methods.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/numerical-analysis/differential-equations/ftcs-stencil-and-stability.py
"""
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


# --- Left: the stencil of the explicit scheme on the space-time grid ---
gx, gy = (60, 130, 200, 270), (230, 160, 90)
for x in gx:
    path(f"M{x} 60V250", INK, 0.5)
for y in gy:
    path(f"M40 {y}H290", INK, 0.5)
for x in gx:
    for y in gy:
        dot("circle", x, y, "#b8b2aa", 3)
for x, s in ((60, f"{it('r')}"), (130, f"1 − 2{it('r')}"), (200, f"{it('r')}")):
    line([(x, 160), (130 + (x - 130) * 0.13, 101)], BLUE, 2)
    dot("circle", x, 160, BLUE, 6)
    text(x + 6, 180, s, "start", BLUE)
dot("square", 130, 90, RED, 6)
text(142, 80, "new value", color=RED)
for x, s in ((60, f"{it('i')} − 1"), (130, it("i")), (200, f"{it('i')} + 1")):
    text(x, 268, s, "middle")
text(296, 164, f"{it('n')}")
text(296, 94, f"{it('n')} + 1")
text(165, 288, "position", "middle")
vtext(26, 155, "time")

# --- Right: a spike after 6 steps, for r = 0.4 and r = 0.6 ---
X, Y = scale(-14, 14, 395, 645), scale(-1.5, 1.5, 250, 34)
axes(X, Y, (-14, 14), (-1.5, 1.5), range(-12, 13, 6), (-1.5, -1, -0.5, 0, 0.5, 1, 1.5))
path(f"M395 {Y(0):.1f}H645", INK, 0.6)
for r, color, kind, dash in ((0.6, RED, "circle", "4 3"), (0.4, BLUE, "square", "")):
    u = [0.0] * 41
    u[20] = 1.0
    for _ in range(6):
        u = [0.0] + [u[i] + r * (u[i + 1] - 2 * u[i] + u[i - 1]) for i in range(1, 40)] + [0.0]
    pts = [(X(i - 20), Y(u[i])) for i in range(6, 35)]
    line(pts, color, 1.3, dash)
    for x, y in pts:
        dot(kind, x, y, color, 2.6)
for i, (s, c, k) in enumerate((("0.4, stable", BLUE, "square"), ("0.6, unstable", RED, "circle"))):
    dot(k, 412 + 110 * i, 20, c, 3)
    text(420 + 110 * i, 24, f"{it('r')} = {s}", color=c)
text(520, 288, f"grid point {it('i')}", "middle")
vtext(346, 142, f"{it('u')} after 6 steps")
save(660, 300)
