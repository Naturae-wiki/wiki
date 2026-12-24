"""Normal force on a car at the top of a hill and at the bottom of a dip, against its speed.

Both have radius r = 40 m. N / mg = 1 - v^2/(g r) on the crest, until it reaches zero and the car
leaves the road, and 1 + v^2/(g r) in the dip.
Used by content/mechanics/newtonian-dynamics/normal-force.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/normal-force-crest.py
"""
from math import atan2, cos, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
G = 9.81
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def line(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def arrow(x0, y0, x1, y1, color=INK, width=2.2, dash="", head=9):
    """Arrow from (x0, y0) to its tip (x1, y1), in pixels."""
    a = atan2(y1 - y0, x1 - x0)
    bx, by = x1 - head * cos(a), y1 - head * sin(a)
    line(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width, dash)
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (
        (x1, y1), (bx - 4 * sin(a), by + 4 * cos(a)), (bx + 4 * sin(a), by - 4 * cos(a))))
    out.append(f'<polygon points="{pts}" fill="{color}"/>')


def save(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n",
                                                  encoding="utf-8")


R = 40.0
V_MAX, N_MAX = 25.0, 2.5
X0, X1, Y0, Y1 = 58, 400, 262, 20
VC = sqrt(G * R)


def px(v):
    return X0 + v / V_MAX * (X1 - X0)


def py(n):
    return Y0 - n / N_MAX * (Y0 - Y1)


def curve(sign, v_end):
    pts = [i / 24 * v_end for i in range(25)]
    return "M" + "L".join(f"{px(v):.1f} {py(1 + sign * v * v / (G * R)):.1f}" for v in pts)


line(f"M{X0} {Y1}V{Y0}H{X1}" + "".join(f"M{px(v):.1f} {Y0}v4" for v in range(0, 26, 5))
     + "".join(f"M{X0} {py(n / 2):.1f}h-4" for n in range(6)))
for v in range(0, 26, 5):
    text(px(v), Y0 + 17, v)
for n in range(6):
    text(X0 - 8, py(n / 2) + 4, f"{n / 2:.1f}", "end")
text((X0 + X1) / 2, Y0 + 36, f'speed {it("v")} (m/s)')
text(0, 0, f'normal force / weight, {it("N")} / {it("mg")}',
     extra=f' transform="translate(17 {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
line(f"M{X0} {py(1):.1f}H{X1}", INK, 1, "2 4")
text(X1 - 2, py(1) - 6, "level road", "end")
line(curve(1, V_MAX * 0.978), BLUE, 2.4, "8 4")
text(px(13.2), py(1.72), "bottom of a dip", "end", BLUE)
line(curve(-1, VC), RED, 2.4)
text(px(8.4), py(0.6), "top of a hill", "end", RED)
line(f"M{px(VC):.1f} {Y0}H{X1}", RED, 2.4)
out.append(f'<circle cx="{px(VC):.1f}" cy="{Y0}" r="4.5" fill="#fff" stroke="{RED}" stroke-width="2"/>')
text(px(VC) + 2, Y0 - 26, "contact lost at", "start", RED)
text(px(VC) + 2, Y0 - 11, f"{VC:.1f} m/s", "start", RED)
for sign in (-1, 1):  # the worked example, 15 m/s
    out.append(f'<circle cx="{px(15):.1f}" cy="{py(1 + sign * 225 / (G * R)):.1f}" r="4" fill="{INK}"/>')

# Sketches of the two situations at 15 m/s, arrows to scale (44 px = mg)
for yc, sign, title, col in ((96, -1, "hill, 15 m/s", RED), (222, 1, "dip, 15 m/s", BLUE)):
    xc, half, rad = 532, 92, 150
    sag = rad - sqrt(rad * rad - half * half)
    line(f"M{xc - half} {yc - sign * sag:.1f}A{rad} {rad} 0 0 {1 if sign < 0 else 0} "
         f"{xc + half} {yc - sign * sag:.1f}", INK, 2)
    line(f"M{xc - 17} {yc - 5}v-9h7l5 -7h11l5 7h7v9z", INK, 1, fill="#e8e0d5")
    for dx in (-10, 10):
        out.append(f'<circle cx="{xc + dx}" cy="{yc - 4}" r="4" fill="{INK}"/>')
    n = 1 + sign * 225 / (G * R)
    arrow(xc - 4, yc - 11, xc - 4, yc + 33, INK)
    arrow(xc + 4, yc - 11, xc + 4, yc - 11 - 44 * n, col)
    text(xc - 11, yc + 32, it("mg"), "end")
    text(xc + 12, yc - 32 if sign < 0 else yc - 60, f'{it("N")} = {n:.2f} {it("mg")}', "start", col)
    text(xc - 60, yc - 32 if sign < 0 else yc - 60, title)
save(660, 306)
