"""Left: two phases exchanging energy, volume and matter inside an isolated container.
Right: chemical potential of liquid water and of its vapour at 100 C against pressure, both measured
from the common value at the vapour pressure p_s = 101.3 kPa. The vapour is treated as an ideal
gas, mu = R T ln(p / p_s); the liquid as incompressible, with v = 1.88e-5 m3/mol.
Used by content/thermodynamics/thermodynamic-phase-transitions/conditions-for-phase-equilibrium.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/thermodynamic-phase-transitions/chemical-potential-exchange.py
"""
from math import hypot, log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}/>')


def curve(points, color=INK, width=2, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def arrow(x0, y0, x1, y1, color=INK, width=1.5):
    """Straight arrow with a filled head at (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    u, v = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * u, y1 - 8 * v
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 3.5 * v:.1f} {by + 3.5 * u:.1f}'
               f'L{bx + 3.5 * v:.1f} {by - 3.5 * u:.1f}Z" fill="{color}"/>')


def dot(x, y, r=4, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def vtext(x, y, s):
    """Text turned a quarter turn, for vertical axes."""
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


# --- Left: the container ---
path("M22 44H262V250H22Z", INK, 4)
out.append(f'<rect x="24" y="46" width="236" height="101" fill="{OCHRE}" fill-opacity="0.15"/>')
out.append(f'<rect x="24" y="147" width="236" height="101" fill="{BLUE}" fill-opacity="0.25"/>')
path("M24 147H260", INK, 1.5, "5 3")
text(142, 30, "isolated: totals fixed", "middle")
text(142, 70, f'phase 2 (vapour): {it("T")}₂, {it("p")}₂, {it("μ")}₂', "middle")
text(142, 236, f'phase 1 (liquid): {it("T")}₁, {it("p")}₁, {it("μ")}₁', "middle")
for x, name, sym, color in ((62, "energy", "U", RED), (142, "volume", "V", GREEN), (222, "matter", "N", BLUE)):
    arrow(x - 5, 172, x - 5, 122, color, 2)
    arrow(x + 5, 122, x + 5, 172, color, 2)
    text(x, 112, name, "middle", color)
    text(x, 190, f'd{it(sym)}₁', "middle", color)
text(142, 274, "the interface lets all three pass", "middle")

# --- Right: mu against pressure ---
X0, X1, Y0, Y1 = 352, 640, 250, 34
RT, PS, VL = 8.314462618 * 373.15, 101.325e3, 1.88e-5


def px(r):
    return X0 + (r - 0.5) / 1.0 * (X1 - X0)


def py(mu):
    return Y0 - (mu + 2.4) / 4.2 * (Y0 - Y1)


path(f"M{X0} {Y1}V{Y0}H{X1}" + "".join(f"M{px(r):.1f} {Y0}v4" for r in (0.5, 0.75, 1, 1.25, 1.5))
     + "".join(f"M{X0} {py(m):.1f}h-4" for m in (-2, -1, 0, 1)))
path(f"M{px(1):.1f} {Y1 + 18}V{Y0}", INK, 1, "2 3")
grid = [0.5 + i / 30 for i in range(31)]
curve([(px(r), py(RT * log(r) / 1000)) for r in grid], OCHRE, 2.4, "8 4")
curve([(px(r), py(VL * PS * (r - 1) / 1000)) for r in (0.5, 1.5)], BLUE, 2.4)
dot(px(1), py(0), 5)
arrow(px(0.7), py(0) + 4, px(0.7), py(RT * log(0.7) / 1000) - 4, RED, 2)
arrow(px(1.35), py(RT * log(1.35) / 1000) + 4, px(1.35), py(0) - 4, RED, 2)
text(px(0.72), py(-1.5), "evaporation", "start", RED)
text(px(1.35) - 7, py(0) + 18, "condensation", "middle", RED)
text(px(0.53), py(0) - 8, "liquid", "start", BLUE)
text(px(1.3), py(1.15), "vapour", "middle", OCHRE)
text(px(1), Y1 + 11, "coexistence", "middle")
for r in (0.5, 0.75, 1, 1.25, 1.5):
    text(px(r), Y0 + 17, f"{r:g}", "middle")
for m in (-2, -1, 0, 1):
    text(X0 - 8, py(m) + 4, str(m).replace("-", "−"), "end")
text((X0 + X1) / 2, Y0 + 38, f'pressure / vapour pressure, {it("p")} / {it("p")}ₛ', "middle")
vtext(314, 142, f'{it("μ")} − {it("μ")} at coexistence (kJ/mol)')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
