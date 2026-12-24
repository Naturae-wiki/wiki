"""Moment of inertia of a uniform rod as an area.

Rod of mass 2 kg and length 1.2 m, linear density 1.667 kg/m. The curve is density * r^2, the
contribution to I per unit length; the shaded area is I. Left: axis at the centre, 0.24 kg m^2.
Right: axis at one end, 0.96 kg m^2.
Used by content/mechanics/rigid-body/moment-of-inertia.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/rigid-body/rod-inertia-as-area.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 660, 290


def it(s, sub=""):
    """Italic symbol with an optional upright subscript."""
    tail = f'<tspan dy="4" font-size="11">{sub}</tspan><tspan dy="-4">&#8203;</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{tail}'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(x1, y1, x2, y2, color=INK, w=1.2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{color}" '
            f'stroke-width="{w}" fill="none"{d}/>')


def poly(pts, color=INK, w=2, dash="", fill="none", extra=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" stroke="{color}" stroke-width="{w}" fill="{fill}"{d}{extra}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

M, L = 2.0, 1.2
LAM = M / L
SX, SY = 205, 76                 # pixels per metre, pixels per kg m


def area(a):
    """Integral of LAM * r^2 along the rod, axis at distance a from its left end."""
    return LAM * ((L - a) ** 3 + a ** 3) / 3


for x0, a, title in ((62, L / 2, "axis through the centre"), (385, 0.0, "axis through one end")):
    y0 = 225

    def gx(s):
        return x0 + SX * s

    pts = [(gx(s), y0 - SY * LAM * (s - a) ** 2) for s in (L * i / 40 for i in range(41))]
    out.append(poly([(gx(0), y0)] + pts + [(gx(L), y0)], "none", 0, "", BLUE, ' fill-opacity="0.22"'))
    out.append(poly(pts, BLUE, 2.4))
    out.append(line(x0 - 8, y0, gx(L) + 8, y0) + line(x0 - 8, y0, x0 - 8, y0 - SY * 2.55))
    for v in (0, 1, 2):
        out.append(line(x0 - 12, y0 - SY * v, x0 - 8, y0 - SY * v) + text(x0 - 16, y0 - SY * v + 4, str(v), INK, "end"))
    out.append(f'<rect x="{x0}" y="{y0 + 14}" width="{SX * L:.0f}" height="10" fill="#d9cfbf" stroke="{INK}"/>')
    out.append(line(gx(a), 42, gx(a), y0 + 36, RED, 2, "8 3 2 3"))
    out.append(text(gx(L / 2), 18, title))
    out.append(text(gx(a) + 7, 54, "axis", RED, "start"))
    if a:
        out.append(text(gx(L / 2) + 10, y0 - 70, f"area = {area(a):.2f} kg m²", BLUE, "start"))
    else:
        out.append(text(gx(0.12), y0 - 98, f"area = {area(a):.2f} kg m²", BLUE, "start"))
    out.append(text(gx(0), y0 + 42, "0") + text(gx(L), y0 + 42, "1.2 m"))
out.append(text(340, 282, "position along the rod"))
out.append(text(0, 0, f'λ{it("r")}² (kg m)', INK, "middle", ' transform="translate(18 130) rotate(-90)"'))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
