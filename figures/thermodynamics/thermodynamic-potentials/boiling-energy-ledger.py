"""Where the heat goes when 1 kg of water boils at 1 atm: Q = Delta U + p Delta V = Delta H.

Left: the water before and after, under a piston loaded by the atmosphere (volumes not to scale).
Right: the heat of vaporization split into internal energy and work.
Used by content/thermodynamics/thermodynamic-potentials/enthalpy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/thermodynamic-potentials/boiling-energy-ledger.py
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


def arrow(x1, y1, x2, y2, color=INK, width=2.0):
    """Straight arrow with a filled head at (x2, y2)."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    path(f"M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} '
               f'{bx + 4 * uy:.1f},{by - 4 * ux:.1f}" fill="{color}"/>')


P = 101.325                       # kPa
V_LIQ, V_VAP = 0.00104, 1.6732    # m3/kg at 100 C, 1 atm
Q = 2256.0                        # kJ/kg, latent heat
WORK = P * (V_VAP - V_LIQ)        # kJ/kg
DU = Q - WORK


def cylinder(x, top, label, color, fill):
    """Cylinder with its piston at pixel row top."""
    path(f"M{x} {top}H{x + 110}V230H{x}Z", "none", 0, fill=fill)
    path(f"M{x} 70V230H{x + 110}V70", INK, 2)
    path(f"M{x + 1} {top - 10}h108v10h-108z", INK, 1, fill="#cfc8bd")
    for k in (22, 55, 88):
        arrow(x + k, top - 38, x + k, top - 12, INK, 1.4)
    text(x + 55, top - 44, f'{it("p")} = 101.3 kPa', anchor="middle")
    text(x + 55, 250, label, color, "middle")


cylinder(22, 212, "liquid, 0.00104 m³", BLUE, "#b9cddb")
cylinder(212, 108, "vapour, 1.673 m³", OCHRE, "#f1e4cf")
arrow(142, 160, 202, 160, INK, 2)
text(172, 150, "boils", anchor="middle")
arrow(77, 290, 77, 262, RED, 2.4)
text(90, 284, f'heat {it("Q")} = {Q:.0f} kJ, at constant pressure, 100 °C', RED)


def bar_y(e):
    """Energy in kJ -> pixel row."""
    return 262 - e / 2500 * 226


text(533, 20, "energy for 1 kg (kJ)", anchor="middle")
path(f"M400 {bar_y(0):.1f}H650")
path(f"M420 {bar_y(Q):.1f}h72V{bar_y(0):.1f}h-72z", RED, 1.5, fill="#ecd5d0")
text(456, bar_y(Q / 2), f'{it("Q")} = Δ{it("H")}', RED, "middle")
text(456, bar_y(Q / 2) + 17, f"{Q:.0f}", RED, "middle")
path(f"M520 {bar_y(DU):.1f}h72V{bar_y(0):.1f}h-72z", BLUE, 1.5, fill="#cddbe5")
text(556, bar_y(DU / 2), f'Δ{it("U")}', BLUE, "middle")
text(556, bar_y(DU / 2) + 17, f"{DU:.0f}", BLUE, "middle")
path(f"M520 {bar_y(Q):.1f}h72V{bar_y(DU):.1f}h-72z", GREEN, 1.5, "4 2", "#dbe5cf")
text(598, bar_y(Q - WORK / 2) + 1, f'{it("p")}Δ{it("V")}', GREEN)
text(598, bar_y(Q - WORK / 2) + 16, f"{WORK:.0f}", GREEN)
path(f"M492 {bar_y(Q):.1f}H520", INK, 1, "3 3")
text(456, 279, "heat in", anchor="middle")
text(556, 279, "where it goes", anchor="middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
