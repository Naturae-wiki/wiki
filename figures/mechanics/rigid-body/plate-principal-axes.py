"""Principal axes of a rectangular plate at one of its corners.

Uniform plate, 0.40 m x 0.20 m, 1.2 kg. Right: moment of inertia about an in-plane axis through
the corner at angle theta to the long side. Its extremes are the principal axes.
Used by content/mechanics/rigid-body/principal-axes-of-inertia.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/rigid-body/plate-principal-axes.py
"""
from math import atan2, cos, degrees, hypot, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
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


M, A, B = 1.2, 0.40, 0.20
IXX, IYY, IXY = M * B * B / 3, M * A * A / 3, -M * A * B / 4
TH = degrees(atan2(-2 * IXY, IYY - IXX)) / 2  # direction of the smallest moment


def moment(deg):
    t = radians(deg)
    return IXX * cos(t) ** 2 + IYY * sin(t) ** 2 + 2 * IXY * sin(t) * cos(t)


# --- Left: the plate ---
OX, OY, S = 80, 235, 480
path(f"M{OX} {OY}h{S * A:.1f}v{-S * B:.1f}h{-S * A:.1f}z", INK, 1.5, "", OCHRE, ' fill-opacity="0.18"')
arrow(OX, OY, OX + 230, OY, INK, 1.2)
arrow(OX, OY, OX, 30, INK, 1.2)
text(OX + 226, OY + 18, it("x"), "middle")
text(OX - 13, 38, it("y"), "middle")
path(f"M{OX} {OY}L{OX + S * A:.1f} {OY - S * B:.1f}", INK, 1.3, "2 3")
for deg, length, color, dash in ((TH, 225, BLUE, ""), (TH + 90, 118, RED, "8 4")):
    t = radians(deg)
    arrow(OX, OY, OX + length * cos(t), OY - length * sin(t), color, 2.5, dash)
t = radians(TH)
path(f"M{OX + 95} {OY}A95 95 0 0 0 {OX + 95 * cos(t):.1f} {OY - 95 * sin(t):.1f}", BLUE, 1.2)
text(OX + 101, OY - 12, f"{TH:.1f}°", "start", BLUE)
text(OX + 225 * cos(t) + 4, OY - 225 * sin(t) + 14, "axis 1", "start", BLUE)
text(OX - 40, 110, "axis 2", "middle", RED)
text(OX + S * A, OY - S * B - 8, "diagonal", "end")
text(OX + S * A / 2, OY + 18, "0.40 m", "middle")
text(OX + S * A + 6, OY - 26, "0.20 m")

# --- Right: I against angle ---
X0, X1, Y0, Y1 = 400, 640, 235, 35


def px(deg):
    return X0 + deg / 180 * (X1 - X0)


def py(i):
    return Y0 - i / 0.08 * (Y0 - Y1)


path(f"M{X0} {Y1}V{Y0}H{X1}")
for k in range(5):
    path(f"M{px(45 * k):.1f} {Y0}v4M{X0} {py(0.02 * k):.1f}h-4", INK, 1)
    text(px(45 * k), Y0 + 17, f"{45 * k}°", "middle")
    text(X0 - 7, py(0.02 * k) + 4, f"{0.02 * k:.2f}", "end")
path(poly((px(d), py(moment(d))) for d in range(0, 181, 4)), INK, 2.2)
for deg, color, dash, name in ((TH, BLUE, "3 3", "axis 1"), (TH + 90, RED, "8 4", "axis 2")):
    x, y = px(deg), py(moment(deg))
    path(f"M{x:.1f} {Y0}V{y:.1f}", color, 1.4, dash)
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{color}"/>')
    if name == "axis 1":
        text(px(36), y + 9, f"{name}: {moment(deg):.4f}", "start", color)
    else:
        text(x, y - 9, f"{name}: {moment(deg):.4f}", "middle", color)
text((X0 + X1) / 2, Y0 + 40, "angle of the axis from the long side", "middle")
out.append(f'<text transform="translate(350 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">'
           f'moment of inertia {it("I")} (kg m²)</text>')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
