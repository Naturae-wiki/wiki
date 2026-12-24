"""Steady temperature profile through 20 cm of brick and 5 cm of foam, 15 K across the wall.
Used by content/thermodynamics/temperature-and-heat/thermal-conduction.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/temperature-and-heat/composite-wall-profile.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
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


T_IN, T_OUT, AREA = 20.0, 5.0, 10.0
LAYERS = [("brick", 0.20, 0.6, RED), ("foam", 0.05, 0.03, BLUE)]  # name, thickness (m), k, colour
X0, X1, Y0, Y1 = 110, 560, 236, 40
TOTAL = sum(d for _, d, _, _ in LAYERS)
resistance = [d / (k * AREA) for _, d, k, _ in LAYERS]
power = (T_IN - T_OUT) / sum(resistance)


def px(x):
    return X0 + x / TOTAL * (X1 - X0)


def py(T):
    return Y0 - T / 24 * (Y0 - Y1)


x, T = 0.0, T_IN
rect(px(0), Y1, px(0.20) - px(0), Y0 - Y1, RED, "none", 0.15)
rect(px(0.20), Y1, px(0.25) - px(0.20), Y0 - Y1, BLUE, "none", 0.15)
path(f"M{px(0.2):.1f} {Y1}V{Y0}M{px(0.25):.1f} {Y1}V{Y0}", INK, 1)
path(f"M62 {Y1}V{Y0}H610", INK, 1.2)
for t in range(0, 21, 5):
    path(f"M62 {py(t):.1f}h-4", INK, 1.2)
    text(54, py(t) + 4, str(t), "end")
text(0, 0, "temperature (°C)", "middle", INK, ' transform="translate(18 138) rotate(-90)"')
path(f"M62 {py(T_IN):.1f}H{X0}M{X1} {py(T_OUT):.1f}H610", INK, 2, "2 4")
for (name, d, k, color), r in zip(LAYERS, resistance):
    T2 = T - power * r
    path(f"M{px(x):.1f} {py(T):.1f}L{px(x + d):.1f} {py(T2):.1f}", color, 3)
    text(px(x + d / 2), Y1 - 22, name, "middle", color, ' font-weight="bold"')
    text(px(x + d / 2), Y1 - 7, f"k = {k} W/(m K)", "middle", color, ' font-size="11"')
    x, T = x + d, T2
    out.append(f'<circle cx="{px(x):.1f}" cy="{py(T):.1f}" r="4" fill="{INK}"/>')
out.append(f'<circle cx="{px(0):.1f}" cy="{py(T_IN):.1f}" r="4" fill="{INK}"/>')
T_MID = T_IN - power * resistance[0]
text(px(0.20) - 8, py(T_MID) + 20, f"{T_MID:.1f} °C", "end")
text(px(0) + 8, py(T_IN) - 9, "20 °C")
text(px(0.25) + 8, py(T_OUT) - 9, "5 °C")
for x in (0, 0.05, 0.10, 0.15, 0.20, 0.25):
    path(f"M{px(x):.1f} {Y0}v4", INK, 1.2)
    text(px(x), Y0 + 18, f"{100 * x:.0f}", "middle")
text(px(0.125), Y0 + 40, "position (cm)", "middle")
y = 190
path(f"M{px(0.02):.1f} {y}H{px(0.18):.1f}M{px(0.18) - 9:.1f} {y - 5}l9 5l-9 5", INK, 2)
text(px(0.10), y - 9, f"same P = {power:.0f} W through both layers", "middle")
text(px(0.10), Y0 + 62, "2.5 K across the brick", "middle", RED)
text(px(0.225), Y0 + 62, "12.5 K across the foam", "middle", BLUE)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
