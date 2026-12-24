"""Heavy symmetric top: the quantities on the top itself and its effective potential.

Used by content/mechanics/rigid-body/symmetric-top.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/rigid-body/symmetric-top-effective-potential.py
"""
from math import atan2, cos, hypot, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"


def it(s, sub=""):
    """Italic symbol, with an optional upright subscript."""
    low = f'<tspan font-size="9" dy="3">{sub}</tspan><tspan dy="-3">\u200b</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{low}'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, w=1.5, dash="", fill="none"):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}"{style}/>'


def arrow(a, b, color=INK, w=2, dash="", head=9):
    """Arrow from pixel a to pixel b, with a filled head."""
    t = atan2(b[1] - a[1], b[0] - a[0])
    h = min(head, 0.6 * hypot(b[0] - a[0], b[1] - a[1]))
    base = (b[0] - h * cos(t), b[1] - h * sin(t))
    s = 0.42 * h
    tri = (b, (base[0] - s * sin(t), base[1] + s * cos(t)), (base[0] + s * sin(t), base[1] - s * cos(t)))
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in tri)
    return line([a, base], color, w, dash) + f'<polygon points="{pts}" fill="{color}"/>'


def curve_arrow(pts, color=INK, w=1.5, dash=""):
    """Curve through pixel points, with a head on its last stretch."""
    return line(pts[:-1], color, w, dash) + arrow(pts[-2], pts[-1], color, w, head=1e-6) + arrow(
        pts[-4], pts[-1], color, 0.1, head=8)


def save(out, w, h):
    top = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([top, *out, "</svg>"]) + "\n", encoding="utf-8")


W, H = 660, 310
G, I3, I1, W3, TH0 = 0.1 * 9.81 * 0.05, 8e-5, 3e-4, 120, radians(30)   # G = M g l, SI units
PPSI = I3 * W3
PPHI = PPSI * cos(TH0)      # released at rest


def veff(t):
    """Effective potential in millijoules."""
    return 1e3 * ((PPHI - PPSI * cos(t)) ** 2 / (2 * I1 * sin(t) ** 2) + G * cos(t))


a = PPSI ** 2 / (2 * I1 * G)
TH2 = atan2(sqrt(1 - (u := (a - sqrt(a * a - 4 * (a * cos(TH0) - 1))) / 2) ** 2), u)
E = 1e3 * G * cos(TH0)

out = []
# --- Left: the top ---
O, TILT = (95, 262), radians(33)


def along(d, side=0):
    return O[0] + d * sin(TILT) + side * cos(TILT), O[1] - d * cos(TILT) + side * sin(TILT)


out.append(line([(30, 262), (190, 262)]))
out.append(line([O, (95, 40)], w=1.2, dash="5 4"))
out.append(text(95, 32, f"{it('z')}, vertical", anchor="middle"))
out.append(line([O, along(80, -40), along(108, -40), along(128, 0), along(108, 40), along(80, 40), O], INK, 1.5, fill="#e6e1d8"))
out.append(line([O, along(205)], INK, 1.2, "8 3 2 3"))
out.append(text(along(205)[0] + 4, along(205)[1] - 5, "figure axis"))
cm = along(92)
out.append(f'<circle cx="{cm[0]:.1f}" cy="{cm[1]:.1f}" r="4" fill="{RED}"/>')
out.append(arrow(cm, (cm[0], cm[1] + 70), RED, 2.5))
out.append(text(cm[0] + 7, cm[1] + 66, f"{it('Mg')}", RED))
out.append(text(along(45, 6)[0] + 1, along(45, 6)[1] + 1, it("l")))
arc = [(95 + 165 * sin(TILT * t / 8), 262 - 165 * cos(TILT * t / 8)) for t in range(9)]
out.append(line(arc, OCHRE, 1.8))
out.append(text(95 + 176 * sin(TILT / 2) - 3, 262 - 176 * cos(TILT / 2), it("θ"), OCHRE, "middle"))
ring = [(95 + 24 * cos(radians(t)), 58 - 8 * sin(radians(t))) for t in range(150, 391, 20)]
out.append(curve_arrow(ring, BLUE, 1.8))
out.append(text(64, 62, it("φ") + "\u0307", BLUE, "end"))
ring = [along(172 + 7 * sin(radians(-t)) * -1, 20 * cos(radians(t))) for t in range(150, 391, 20)]
out.append(curve_arrow(ring, GREEN, 1.8))
out.append(text(along(160, 30)[0] + 2, along(160, 30)[1] + 4, it("ψ") + "\u0307", GREEN))

# --- Right: effective potential ---
X0, X1, Y0, Y1, TA, TB, VA, VB = 330, 640, 255, 30, 20, 60, 20, 56


def px(t):
    return X0 + (t * 180 / pi - TA) / (TB - TA) * (X1 - X0)


def py(v):
    return Y0 - (v - VA) / (VB - VA) * (Y0 - Y1)


out.append(line([(X0, Y1), (X0, Y0), (X1, Y0)]))
for t in range(20, 61, 10):
    out.append(line([(px(radians(t)), Y0), (px(radians(t)), Y0 + 4)]))
    out.append(text(px(radians(t)), Y0 + 17, f"{t}°", anchor="middle"))
for v in range(20, 51, 10):
    out.append(line([(X0, py(v)), (X0 - 4, py(v))]))
    out.append(text(X0 - 7, py(v) + 4, str(v), anchor="end"))
out.append(text((X0 + X1) / 2, Y0 + 37, f"tilt {it('θ')}", anchor="middle"))
out.append(f'<text transform="translate({X0 - 32} 142) rotate(-90)" text-anchor="middle">energy (mJ)</text>')
ts = [radians(20 + 0.8 * i) for i in range(51)]
out.append(line([(px(t), py(1e3 * G * cos(t))) for t in ts[::5]], GREEN, 1.6, "2 4"))
out.append(text(px(radians(46.5)), py(23), f"{it('Mgl')} cos {it('θ')} alone", GREEN))
out.append(line([(px(t), py(veff(t))) for t in ts if veff(t) <= VB], BLUE, 2.4))
out.append(text(px(radians(57)) - 14, py(53), it("V", "eff"), BLUE, "end"))
out.append(line([(X0, py(E)), (X1, py(E))], RED, 1.4, "7 4"))
out.append(text(X1, py(E) + 15, f"{it('E')}<tspan dx=\"3\">′</tspan>", RED, "end"))
for t, lab in ((TH0, "30°"), (TH2, "45.1°")):
    out.append(line([(px(t), py(E)), (px(t), Y0)], INK, 1, "3 3"))
    out.append(f'<circle cx="{px(t):.1f}" cy="{py(E):.1f}" r="4.5" fill="{INK}"/>')
    out.append(text(px(t), py(E) - 10, lab, anchor="middle"))
mid = (px(TH0) + px(TH2)) / 2
out.append(arrow((mid, Y0 - 14), (px(TH2) - 1, Y0 - 14), INK, 1.5, head=7) + arrow((mid, Y0 - 14), (px(TH0) + 1, Y0 - 14), INK, 1.5, head=7))
out.append(text(mid, Y0 - 20, "range of the tilt", anchor="middle"))
save(out, W, H)
