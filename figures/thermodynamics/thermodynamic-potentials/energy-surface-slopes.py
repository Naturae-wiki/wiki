"""Two cuts through U(S, V) for 1 mol of monatomic ideal gas, and their slopes.

Left: U against S at fixed volume; the slope is the temperature. Right: U against V at fixed
entropy; the slope is minus the pressure. Both tangents touch at the state 300 K, 24 L.
Used by content/thermodynamics/thermodynamic-potentials/fundamental-thermodynamic-relation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/thermodynamic-potentials/energy-surface-slopes.py
"""
from math import exp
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


R = 8.314                       # J/(mol K)
T0, V0 = 300.0, 24.0            # reference state: K, L
U0 = 1.5 * R * T0 / 1000        # kJ
P0 = R * T0 / V0 / 1000         # kJ per litre (1 kJ/L = 1 MPa)


def energy(s, v):
    """Internal energy in kJ; s is the entropy minus that of the reference state, in J/K."""
    return U0 * (V0 / v) ** (2 / 3) * exp(2 * s / (3 * R))


# --- Left: V fixed ---
at = plot((58, 34, 306, 246), (-12, 12), (0, 10), range(-10, 11, 5), range(0, 11, 2),
          f'{it("S")} − {it("S")}₀ (J/K)', f'{it("U")} (kJ)')
line([at(s, energy(s, V0)) for s in range(-12, 13)], BLUE, 2.4)
line([at(s, U0 + T0 * s / 1000) for s in (-11, 11)], RED, 1.6, "6 4")
dot(*at(0, U0))
text(182, 20, f'volume fixed, {it("V")} = 24 L', anchor="middle")
text(76, 66, f'slope = {it("T")} = 300 K', RED)
path("M150 72L%.1f %.1f" % at(-4, U0 - 0.004 * T0 - 0.0), RED, 0.8)
text(at(8, 0)[0] - 8, at(0, energy(8, V0))[1] - 6, f'{it("U")}({it("S")}, 24 L)', BLUE, "end")

# --- Right: S fixed ---
at = plot((400, 34, 648, 246), (8, 52), (0, 10), range(10, 51, 10), range(0, 11, 2),
          f'{it("V")} (L)', f'{it("U")} (kJ)')
line([at(v, energy(0, v)) for v in range(8, 53)], BLUE, 2.4)
line([at(v, U0 - P0 * (v - V0)) for v in (8, 52)], RED, 1.6, "6 4")
dot(*at(V0, U0))
text(524, 20, f'entropy fixed, {it("S")} = {it("S")}₀', anchor="middle")
text(492, 110, f'slope = −{it("p")} = −104 kPa', RED)
path("M530 116L%.1f %.1f" % at(30, U0 - P0 * 6), RED, 0.8)
text(at(12, 0)[0] + 6, at(0, energy(0, 12))[1] - 4, f'{it("U")}({it("S")}₀, {it("V")})', BLUE)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
