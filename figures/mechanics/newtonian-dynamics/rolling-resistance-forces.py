"""Left: forces on a wheel pulled at constant velocity, with the normal force ahead of the axle.
Right: rolling resistance and air drag on a 1200 kg car against speed.

C_rr = 0.010, air density 1.2 kg/m^3, drag area 0.65 m^2.
Used by content/mechanics/newtonian-dynamics/rolling-resistance.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/rolling-resistance-forces.py
"""
from math import atan2, cos, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def line(d, color=INK, w=1.5, dash="", fill="none"):
    """SVG path."""
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}"{style}/>')


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def poly(points):
    """Path through a list of pixel points."""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Straight arrow from (x0, y0) to (x1, y1), in pixels."""
    a = atan2(y1 - y0, x1 - x0)
    c, s = cos(a), sin(a)
    line(f"M{x0:.1f} {y0:.1f}L{x1 - 7 * c:.1f} {y1 - 7 * s:.1f}", color, w, dash)
    out.append(f'<polygon points="{x1:.1f},{y1:.1f} {x1 - 9 * c + 4 * s:.1f},{y1 - 9 * s - 4 * c:.1f} '
               f'{x1 - 9 * c - 4 * s:.1f},{y1 - 9 * s + 4 * c:.1f}" fill="{color}"/>')

# --- Left: the wheel (the offset b is exaggerated) ---
CX, CY, R, B = 140, 150, 82, 26
GROUND = CY + R - 6                          # flattened contact
half = sqrt(R * R - (R - 6) ** 2)
line(f"M20 {GROUND}H285", INK, 1.5)
line(f"M{CX - half:.1f} {GROUND}A{R} {R} 0 1 1 {CX + half:.1f} {GROUND}Z", INK, 2, fill="#f3efe8")
line(f"M{CX} {CY}V{GROUND}", INK, 1, "3 3")
line(f"M{CX} {GROUND + 8}v10M{CX + B} {GROUND + 8}v10M{CX} {GROUND + 13}h{B}", INK, 1)
text(CX + B / 2, GROUND + 32, it("b"), INK, "middle")
arrow(CX, CY, CX, CY + 62, INK, 2.5)
text(CX - 8, CY + 45, it("mg"), INK, "end")
arrow(CX + B, GROUND, CX + B, GROUND - 62, BLUE, 2.5)
text(CX + B + 7, GROUND - 46, it("N"), BLUE)
arrow(CX, CY, CX + 112, CY, RED, 2.5)
text(CX + 116, CY + 4, it("F"), RED)
arrow(CX, GROUND, CX - 92, GROUND, GREEN, 2.5)
text(CX - 88, GROUND + 17, it("f"), GREEN)
out.append(f'<circle cx="{CX}" cy="{CY}" r="4" fill="{INK}"/>')
line(f"M{CX - 34} {CY - 88}h68", INK, 1.2)
arrow(CX + 20, CY - 88, CX + 44, CY - 88, INK, 1.2)
text(CX, CY - 97, f"rolls to the right at constant {it('v')}", INK, "middle")
line(f"M{CX} {CY}L{CX - R * 0.8:.1f} {CY - R * 0.6:.1f}", INK, 1, "3 3")
text(CX - 28, CY - 32, it("R"), INK)

# --- Right: rolling resistance against drag ---
MASS, CRR, G, RHO, AREA = 1200, 0.010, 9.81, 1.2, 0.65
X0, X1, Y0, Y1 = 370, 630, 250, 40
roll = CRR * MASS * G


def px(v):
    return X0 + v / 32 * (X1 - X0)


def py(f):
    return Y0 - f / 400 * (Y0 - Y1)


line(f"M{X0} {Y1}V{Y0}H{X1}")
for v in range(0, 31, 10):
    line(f"M{px(v):.1f} {Y0}v5")
    text(px(v), Y0 + 19, v, INK, "middle")
for f in range(0, 401, 100):
    line(f"M{X0} {py(f):.1f}h-5")
    text(X0 - 9, py(f) + 4, f, INK, "end")
text((X0 + X1) / 2, Y0 + 42, "speed (m/s)", INK, "middle")
text(0, 0, "resisting force (N)", INK, "middle", f' transform="translate(326 {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
line(f"M{X0} {py(roll):.1f}H{X1}", GREEN, 2.5)
line(poly([(px(v), py(0.5 * RHO * AREA * v * v)) for v in range(0, 32)]), BLUE, 2.2, "7 4")
equal = sqrt(2 * roll / (RHO * AREA))
out.append(f'<circle cx="{px(equal):.1f}" cy="{py(roll):.1f}" r="5" fill="{INK}"/>')
text(px(equal) - 6, py(roll) - 24, f"equal at {equal:.1f} m/s", INK, "end")
text(px(31.5), py(roll) + 17, "rolling resistance", GREEN, "end")
text(px(24), py(290), "air drag", BLUE, "end")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
