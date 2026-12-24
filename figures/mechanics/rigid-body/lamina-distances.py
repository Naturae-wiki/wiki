"""The perpendicular axis theorem: Pythagoras for one mass element, and its failure for thick bodies.

Right: (I_x + I_y) / I_z = 1 + (h/R)^2 / 3 for a uniform cylinder of radius R and height h, with
the origin at its centre and z along its axis. The theorem would give 1.
Used by content/mechanics/rigid-body/perpendicular-axis-theorem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/rigid-body/lamina-distances.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 290
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def it(s, sub=""):
    """Italic symbol with an optional subscript."""
    tail = f'<tspan font-size="9" dy="3">{sub}</tspan><tspan dy="-3">\u200b</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{tail}'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, w=1.5, dash="", fill="none", extra=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="{fill}"{da}{extra}/>')


def poly(pts):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Straight arrow from (x0, y0) to (x1, y1), in pixels."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, w, dash)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 4 * uy:.1f} {by + 4 * ux:.1f}'
               f'L{bx + 4 * uy:.1f} {by - 4 * ux:.1f}z" fill="{color}"/>')


# --- Left: a lamina in the plane of the page ---
OX, OY = 135, 170
path("M52 190C40 120 85 60 150 62C215 62 262 90 250 150C240 205 215 240 150 236C100 236 60 235 52 190z",
     INK, 1.5, "", OCHRE, ' fill-opacity="0.15"')
arrow(20, OY, 292, OY, INK, 1.4)
arrow(OX, 268, OX, 24, INK, 1.4)
text(288, OY + 18, it("x"), "middle")
text(OX - 13, 32, it("y"), "middle")
PX, PY = 208, 108
path(f"M{PX} {OY}V{PY}", RED, 2.2, "7 4")
path(f"M{OX} {PY}H{PX}", BLUE, 2.2, "2 3")
path(f"M{OX} {OY}L{PX} {PY}", INK, 2.2)
out.append(f'<rect x="{PX - 5}" y="{PY - 5}" width="10" height="10" fill="{INK}"/>')
text(PX + 4, PY - 11, f"d{it('m')}", "middle")
text(PX + 8, 145, it("y"), "start", RED)
text(168, PY - 8, it("x"), "middle", BLUE)
text(165, 134, it("R"), "end")
out.append(f'<circle cx="{OX}" cy="{OY}" r="7" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
           f'<circle cx="{OX}" cy="{OY}" r="2.2"/>')
text(OX - 12, OY + 20, it("z"), "end")
text(155, 285, f"{it('R')}² = {it('x')}² + {it('y')}²", "middle")

# --- Right: a cylinder that is not thin ---
X0, X1, Y0, Y1 = 380, 630, 230, 30


def px(h):
    return X0 + h / 2 * (X1 - X0)


def py(q):
    return Y0 - q / 2.5 * (Y0 - Y1)


path(f"M{X0} {Y1}V{Y0}H{X1}")
for k in range(5):
    path(f"M{px(k / 2):.1f} {Y0}v4", INK, 1)
    text(px(k / 2), Y0 + 17, f"{k / 2:g}", "middle")
for k in range(6):
    path(f"M{X0} {py(k / 2):.1f}h-4", INK, 1)
    text(X0 - 7, py(k / 2) + 4, f"{k / 2:g}", "end")
path(f"M{X0} {py(1):.1f}H{X1}", BLUE, 2, "7 4")
path(poly((px(h / 20), py(1 + (h / 20) ** 2 / 3)) for h in range(41)), RED, 2.2)
q = 1 + (1 / 6) ** 2 / 3
out.append(f'<circle cx="{px(1 / 6):.1f}" cy="{py(q):.1f}" r="4.5" fill="{INK}"/>')
text(px(1 / 6), py(q) - 12, "coin", "middle")
text(px(1.02), py(1) + 18, "theorem: exactly 1", "start", BLUE)
text(px(1.38), py(1.75), "cylinder", "end", RED)
text((X0 + X1) / 2, Y0 + 38, f"height / radius, {it('h')} / {it('R')}", "middle")
out.append(f'<text transform="translate(340 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">'
           f'({it("I", "x")} + {it("I", "y")}) / {it("I", "z")}</text>')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
