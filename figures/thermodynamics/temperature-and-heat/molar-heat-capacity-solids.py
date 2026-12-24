"""Molar heat capacity of solids in the Einstein model, C = 3R x^2 e^x/(e^x - 1)^2 with x = theta/T.
The temperatures theta are illustrative values chosen to suit each solid; points are measured C_p near 25 C.
Used by content/thermodynamics/temperature-and-heat/heat-capacity.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/temperature-and-heat/molar-heat-capacity-solids.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1.5, dash="", fill="none"):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}/>')


def rect(x, y, w, h, fill, color="none", opacity=1):
    out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" '
               f'fill-opacity="{opacity}" stroke="{color}"/>')


R = 8.314
X0, X1, Y0, Y1 = 62, 520, 272, 24
T_MAX, C_MAX = 600, 30
# name, Einstein temperature (K), measured C_p at 25 C in J/(mol K), colour, dash, marker
SOLIDS = [("lead", 80, 26.65, RED, "", "circle"), ("copper", 240, 24.47, BLUE, "8 4", "square"),
          ("diamond", 1320, 6.115, GREEN, "2 4", "triangle")]


def heat_capacity(T, theta):
    x = theta / T
    return 3 * R * x * x * exp(-x) / (1 - exp(-x)) ** 2


def px(T):
    return X0 + T / T_MAX * (X1 - X0)


def py(c):
    return Y0 - c / C_MAX * (Y0 - Y1)


path(f"M{X0} {Y1}V{Y0}H{X1}", INK, 1.2)
for T in range(0, 601, 100):
    path(f"M{px(T):.1f} {Y0}v4", INK, 1.2)
    text(px(T), Y0 + 18, str(T), "middle")
for c in range(0, 31, 5):
    path(f"M{X0} {py(c):.1f}h-4", INK, 1.2)
    text(X0 - 8, py(c) + 4, str(c), "end")
text((X0 + X1) / 2, Y0 + 42, f"temperature T (K)", "middle")
text(0, 0, "molar heat capacity (J/(mol K))", "middle", INK, ' transform="translate(18 148) rotate(-90)"')
path(f"M{X0} {py(3 * R):.1f}H{X1}", INK, 1.2, "5 3")
text(X0 + 8, py(3 * R) - 7, f"3R (Dulong–Petit)")
path(f"M{px(298):.1f} {Y0}V{Y1 + 14}", INK, 0.8, "1 3")
text(px(298), Y1 + 8, "25 °C", "middle")
for name, theta, measured, color, dash, kind in SOLIDS:
    pts = [(T, heat_capacity(T, theta)) for T in list(range(4, 40, 3)) + list(range(40, 100, 8))]
    pts += [(T, heat_capacity(T, theta)) for T in range(100, 601, 20)]
    path("M" + "L".join(f"{px(T):.1f} {py(c):.1f}" for T, c in pts), color, 2.2, dash)
    x, y = px(298), py(measured)
    if kind == "circle":
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{color}"/>')
    elif kind == "square":
        rect(x - 4.5, y - 4.5, 9, 9, color)
    else:
        path(f"M{x:.1f} {y - 6:.1f}l5.5 10h-11z", color, 1, "", color)
path(f"M536 {py(27):.1f}h24", RED, 2.2)
path(f"M536 {py(24):.1f}h24", BLUE, 2.2, "8 4")
text(566, py(27) + 4, "lead", "start", RED)
text(566, py(24) + 4, "copper", "start", BLUE)
path(f"M536 {py(17.5):.1f}h24", GREEN, 2.2, "2 4")
text(566, py(17.5) + 4, "diamond", "start", GREEN)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
