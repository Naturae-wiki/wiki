"""The same three worldlines in two frames related by a Galilean transformation.

Station S: a pole at rest, a train at 20 m/s and a car starting at 30 m/s and braking at 5 m/s^2.
Train frame S': x' = x - 20 t, the same instants. The change is a shear along lines t = const.
Used by content/mechanics/kinematics/galilean-transformations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/kinematics/galilean-worldlines.py
"""
from math import hypot
from pathlib import Path
from re import sub as sub_tags

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def path(d, color=INK, width=1.0, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def line(points, color=INK, width=1.0, dash="", fill="none", close=False):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + ("Z" if close else "")
    path(d, color, width, dash, fill)


def arrow(x, y, dx, dy, color, width=2.0, dash=""):
    """Arrow from the pixel (x, y) by (dx, dy), with a filled head."""
    n = hypot(dx, dy)
    ux, uy = dx / n, dy / n
    tx, ty = x + dx, y + dy
    bx, by = tx - 9 * ux, ty - 9 * uy
    line([(x, y), (bx, by)], color, width, dash)
    out.append(f'<polygon points="{tx:.1f},{ty:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} '
               f'{bx + 4 * uy:.1f},{by - 4 * ux:.1f}" fill="{color}"/>')


def dot(x, y, color=INK, r=4.5, fill=None):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" '
               f'stroke="{color}"/>')


def text(x, y, s, anchor="start", color=INK, size=12):
    if "<tspan" in s and anchor != "start":     # some renderers anchor each tspan separately
        width = 0.6 * size * len(sub_tags("<[^>]*>", "", s))
        x, anchor = x - (width / 2 if anchor == "middle" else width), "start"
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}">{s}</text>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


V, T_END, Y0, Y1 = 20.0, 4.0, 262, 52


def py(t):
    return Y0 - (Y0 - Y1) * t / T_END


def panel(left, right, x_min, x_max, u, title, xlabel):
    """Draw the worldlines as seen from a frame of velocity u."""
    def px(x):
        return left + (right - left) * (x - x_min) / (x_max - x_min)

    line([(left, Y0), (right, Y0)])
    for x in range(-80, 81, 20):
        if not x_min <= x <= x_max:
            continue
        line([(px(x), Y0), (px(x), Y0 + 4)])
        text(px(x), Y0 + 17, str(x).replace("-", "−"), "middle")
    for t in range(1, 5):
        line([(left, py(t)), (right, py(t))], INK, 0.4, "1 4")
    ts = [i / 5 for i in range(21)]
    line([(px(-u * t), py(t)) for t in (0, T_END)], OCHRE, 2, "2 4")
    line([(px((V - u) * t), py(t)) for t in (0, T_END)], BLUE, 2)
    line([(px((30 - u) * t - 2.5 * t * t), py(t)) for t in ts], RED, 2, "7 4")
    a, b, c = px(-u * 2), px((V - u) * 2), px((30 - u) * 2 - 10)
    arrow((a + b) / 2, py(2), (a - b) / 2 + 3, 0, INK, 1.2)
    arrow((a + b) / 2, py(2), (b - a) / 2 - 3, 0, INK, 1.2)
    text((a + b) / 2, py(2) - 6, "40 m", "middle", size=11)
    text(c + 7, py(2) + 13, "10 m", size=11)
    line([(b, py(2)), (c, py(2))], INK, 2.5)
    for x, color in ((a, OCHRE), (b, BLUE), (c, RED)):
        dot(x, py(2), color, 3.5)
    text((left + right) / 2, 18, title, "middle", size=13)
    text((left + right) / 2, Y0 + 38, xlabel, "middle")
    return px


pa = panel(50, 330, -12, 94, 0.0, "station frame " + it("S"), it("x") + " (m)")
pb = panel(370, 650, -84, 22, V, "train frame " + it("S′"), it("x′") + " (m)")
for t in range(5):
    text(40, py(t) + 4, str(t), "end")
out.append(f'<text transform="translate(18 {(Y0 + Y1) / 2:.0f}) rotate(-90)" '
           f'text-anchor="middle">time (s), the same in both frames</text>')
text(pa(0) - 2, 44, "pole", "middle", OCHRE)
text(pb(-80), 44, "pole", "middle", OCHRE)
text(pa(80), 44, "train", "middle", BLUE)
text(pb(0), 44, "train", "middle", BLUE)
text(pa(30) + 14, py(0.93), "car", color=RED)
text(pb(9) + 5, py(0.93), "car", color=RED)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
