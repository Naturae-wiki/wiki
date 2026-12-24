"""One reversible cycle of 1 mol of monatomic ideal gas drawn in two planes.

Two isotherms (300 K and 330 K) and two isochores (20 L and 30 L). The area on the p-V plane is
the work done, the area on the T-S plane the net heat absorbed; they are equal, and in the limit
of a tiny cycle this equality is a Maxwell relation.
Used by content/thermodynamics/thermodynamic-potentials/maxwell-relations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/thermodynamic-potentials/cycle-areas.py
"""
from math import log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", rot=0):
    turn = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{turn}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def line(points, color=INK, width=2.0, dash="", fill="none"):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash, fill)


def dot(x, y, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{color}"/>')


def plot(box, xr, yr, xticks, yticks, xlabel, ylabel, fx="{:g}", fy="{:g}"):
    """Draw the axes of one panel; return the map from data to pixels."""
    x0, y0, x1, y1 = box

    def at(x, y):
        return (x0 + (x - xr[0]) / (xr[1] - xr[0]) * (x1 - x0),
                y1 - (y - yr[0]) / (yr[1] - yr[0]) * (y1 - y0))

    path(f"M{x0} {y0}V{y1}H{x1}")
    for t in xticks:
        path(f"M{at(t, yr[0])[0]:.1f} {y1}v4")
        text(at(t, yr[0])[0], y1 + 17, fx.format(t).replace("-", "−"), anchor="middle")
    for t in yticks:
        path(f"M{x0} {at(xr[0], t)[1]:.1f}h-4")
        text(x0 - 7, at(xr[0], t)[1] + 4, fy.format(t).replace("-", "−"), anchor="end")
    text((x0 + x1) / 2, y1 + 36, xlabel, anchor="middle")
    text(x0 - 40, (y0 + y1) / 2, ylabel, anchor="middle", rot=-90)
    return at


R = 8.314                    # J/(mol K)
T1, T2, V1, V2 = 300.0, 330.0, 20.0, 30.0
AREA = R * (T2 - T1) * log(V2 / V1)
N = 12


def pressure(t, v):
    """Pressure in kPa, v in litres."""
    return R * t / v


def entropy(t, v):
    """Entropy in J/K, relative to the corner (T1, V1)."""
    return 1.5 * R * log(t / T1) + R * log(v / V1)


def steps(a, b):
    return [a + (b - a) * i / N for i in range(N + 1)]


SIDES = [[(T2, v) for v in steps(V1, V2)], [(t, V2) for t in steps(T2, T1)],
         [(T1, v) for v in steps(V2, V1)], [(t, V1) for t in steps(T1, T2)]]
STYLE = [(RED, ""), (INK, "3 3"), (BLUE, "8 4"), (INK, "3 3")]
CORNERS = [(T2, V1, "a"), (T2, V2, "b"), (T1, V2, "c"), (T1, V1, "d")]


def cycle(to_pixel, shifts):
    line([to_pixel(*s) for side in SIDES for s in side], "none", 0, fill="#f1e4cf")
    for side, (color, dashes) in zip(SIDES, STYLE):
        line([to_pixel(*s) for s in side], color, 2.4, dashes)
    for (t, v, name), (dx, dy) in zip(CORNERS, shifts):
        x, y = to_pixel(t, v)
        dot(x, y)
        text(x + dx, y + dy, it(name), anchor="middle")


at = plot((62, 34, 306, 246), (17, 33), (70, 150), (20, 25, 30), range(80, 141, 20),
          f'{it("V")} (L)', f'{it("p")} (kPa)')
cycle(lambda t, v: at(v, pressure(t, v)), [(0, -10), (13, 0), (13, 10), (-13, 5)])
text(184, 20, f"area = work done = {AREA:.0f} J", anchor="middle")
text(at(26, 0)[0], at(0, pressure(T2, 26))[1] - 12, "330 K", RED)
text(at(22.5, 0)[0], at(0, pressure(T1, 22.5))[1] + 22, "300 K", BLUE, "end")

at = plot((404, 34, 648, 246), (-0.6, 5.4), (290, 340), range(0, 6), range(290, 341, 10),
          f'{it("S")} − {it("S")}<tspan font-size="11" font-style="italic" dy="3">d</tspan>'
          '<tspan dy="-3"> (J/K)</tspan>', f'{it("T")} (K)')
cycle(lambda t, v: at(entropy(t, v), t), [(-4, -10), (4, -10), (4, 19), (-4, 19)])
text(526, 20, f"area = net heat absorbed = {AREA:.0f} J", anchor="middle")
x, y = at(2.6, 330)
text(x + 10, y - 10, "330 K", RED, "middle")
text(at(1.8, 0)[0], at(0, 300)[1] + 19, "300 K", BLUE, "middle")
text(at(0.4, 0)[0] - 8, at(0, 316)[1], "20 L", anchor="end")
text(at(4.05, 0)[0] + 10, at(0, 314)[1], "30 L")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
