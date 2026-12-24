"""Enthalpy against temperature times entropy: the sign of Delta G = Delta H - T Delta S.

Left: melting of ice at 1 atm, with Delta H and Delta S taken as constant. Right: Delta G
against T for the four combinations of signs (schematic).
Used by content/thermodynamics/thermodynamic-potentials/gibbs-free-energy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/thermodynamic-potentials/gibbs-energy-competition.py
"""
from math import hypot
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


def arrow(x1, y1, x2, y2, color=INK, width=2.0):
    """Straight arrow with a filled head at (x2, y2)."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    path(f"M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} '
               f'{bx + 4 * uy:.1f},{by - 4 * ux:.1f}" fill="{color}"/>')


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


DH = 6.01                    # kJ/mol, enthalpy of fusion of ice
T_M = 273.15                 # K
DS = DH / T_M                # kJ/(mol K)

at = plot((58, 34, 306, 246), (253, 293), (5.4, 6.6), range(253, 294, 10), (5.4, 5.7, 6, 6.3, 6.6),
          f'temperature {it("T")} (K)', "kJ/mol", fy="{:.1f}")
line([at(t, DH) for t in (253, 293)], BLUE, 2.4)
line([at(t, t * DS) for t in (253, 293)], RED, 2.4, "7 4")
x_m, y_m = at(T_M, DH)
path(f"M{x_m:.1f} {y_m:.1f}V246", INK, 1, "2 3")
dot(x_m, y_m)
text(x_m + 5, 238, "273 K")
text(66, y_m - 7, f'Δ{it("H")}', BLUE)
text(at(287, 0)[0] - 6, at(0, 287 * DS)[1] - 4, f'{it("T")}Δ{it("S")}', RED, "end")
x1, x2 = at(258, 0)[0], at(289, 0)[0]
arrow(x1, at(0, 258 * DS)[1], x1, y_m + 1, INK, 1.4)
text(x1 + 7, y_m + 22, f'Δ{it("G")} > 0', INK)
arrow(x2, at(0, 289 * DS)[1], x2, y_m - 1, INK, 1.4)
text(x2 - 6, y_m + 18, f'Δ{it("G")} &lt; 0: melts', INK, "middle")
text(182, 20, "melting of ice", anchor="middle")

# --- Right: Delta G = a - b T, in arbitrary units, T from 0 to 1 ---
x0, x1, yc = 400, 560, 140


def row(g):
    return yc - 70 * g


path(f"M{x0} 34V246")
arrow(x0, yc, 648, yc, INK, 1)
text(648, yc + 17, it("T"), anchor="end")
text(x0 - 9, yc + 4, "0", anchor="end")
text(x0 - 26, yc, f'Δ{it("G")}', anchor="middle", rot=-90)
text(524, 20, "the four sign combinations", anchor="middle")
CASES = [(0.75, -0.6, INK, "2 3", "+", "−"), (0.75, 1.35, RED, "", "+", "+"),
         (-0.75, -1.35, BLUE, "8 4", "−", "−"), (-0.75, 0.6, GREEN, "8 3 2 3", "−", "+")]
for a, b, color, dashes, sign_h, sign_s in CASES:
    line([(x0, row(a)), (x1, row(a - b))], color, 2.2, dashes)
    text(x1 + 6, row(a - b) + 4, f'Δ{it("H")} {sign_h}, Δ{it("S")} {sign_s}', color)
text(x0 + 8, 46, "not spontaneous")
text(x0 + 8, 244, "spontaneous")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
