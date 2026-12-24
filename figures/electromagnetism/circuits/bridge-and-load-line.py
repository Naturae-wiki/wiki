"""An unbalanced bridge and its Thevenin equivalent seen from the terminals A and B.

Left: the bridge with a 10 V source. Right: the line V = Vth - Rth I on which the terminals must lie,
computed from the resistors, with its intercepts (open and short circuit), and its crossing with
the line V = R I of a 50 ohm load.
Used by content/electromagnetism/circuits/network-theorems.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/circuits/bridge-and-load-line.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def text(x, y, s, anchor="middle", color=INK, size=13):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}">{s}</text>')


def line(points, color=INK, width=1.8, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


def arrow(x0, y0, x1, y1, color=INK, width=2, size=8):
    n = hypot(x1 - x0, y1 - y0)
    u, v = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - size * u, y1 - size * v
    line([(x0, y0), (bx, by)], color, width)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - size / 2 * v:.1f} {by + size / 2 * u:.1f}'
               f'L{bx + size / 2 * v:.1f} {by - size / 2 * u:.1f}z" fill="{color}"/>')


def circle(x, y, r, color=INK, width=1.8, fill="none", dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def save(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


E, R1, R2, R3, R4, LOAD = 10.0, 100.0, 300.0, 200.0, 150.0, 50.0
VTH = E * (R3 / (R1 + R3) - R4 / (R2 + R4))
RTH = R1 * R3 / (R1 + R3) + R2 * R4 / (R2 + R4)
I_LOAD = VTH / (RTH + LOAD)


def resistor(x, y, w, h, color=INK, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" fill="#fff" stroke="{color}" '
               f'stroke-width="2"{extra}/>')


# --- Left: the bridge ---
XA, XB, XS, YT, YM, YL = 145, 275, 45, 40, 150, 260
line([(XS, YM), (XS, YT), (XB, YT), (XB, YL), (XS, YL), (XS, YM)], INK, 2)
line([(XA, YT), (XA, YL)], INK, 2)
line([(XA, YM), (XB, YM)], RED, 2, "5 4")
circle(XS, YM, 17, INK, 2, "#fff")
text(XS, YM - 3, "+")
text(XS, YM + 11, "−")
text(XS + 8, YM + 36, "10 V", "start")
for x, y, name, value, anchor, dx in ((XA, 95, "R₁", R1, "end", -14), (XB, 95, "R₂", R2, "start", 14),
                                      (XA, 205, "R₃", R3, "end", -14), (XB, 205, "R₄", R4, "start", 14)):
    resistor(x, y, 16, 46)
    text(x + dx, y - 2, name, anchor)
    text(x + dx, y + 15, f"{value:.0f} Ω", anchor)
resistor((XA + XB) / 2, YM, 46, 16, RED)
text((XA + XB) / 2, YM - 15, "load", color=RED)
for x, s, dx in ((XA, "A", -12), (XB, "B", 12)):
    circle(x, YM, 4, INK, 1, INK)
    text(x + dx, YM + 5, s, size=15)

# --- Right: V against I at the terminals ---
X0, X1, Y0, Y1 = 385, 640, 255, 35


def px(i):
    return X0 + i / 24e-3 * (X1 - X0)


def py(v):
    return Y0 - v / 4 * (Y0 - Y1)


line([(X0, Y1 - 10), (X0, Y0), (X1 + 5, Y0)], INK, 1)
for i in range(0, 21, 5):
    line([(px(i * 1e-3), Y0), (px(i * 1e-3), Y0 + 5)], INK, 1)
    text(px(i * 1e-3), Y0 + 20, str(i))
for v in range(5):
    line([(X0 - 5, py(v)), (X0, py(v))], INK, 1)
    text(X0 - 9, py(v) + 5, str(v), "end")
line([(px(0), py(VTH)), (px(VTH / RTH), py(0))], BLUE, 2.6)
line([(px(0), py(0)), (px(23e-3), py(LOAD * 23e-3))], RED, 2.2, "7 4")
for i, v, color in ((0, VTH, BLUE), (VTH / RTH, 0, BLUE), (I_LOAD, LOAD * I_LOAD, INK)):
    circle(px(i), py(v), 4.5, color, 1, color)
text(px(0.8e-3), py(VTH) - 9, "open circuit, 3.33 V", "start", BLUE)
text(px(8.2e-3), py(2.15), "slope −167 Ω", "start", BLUE)
text(px(1.0e-3), py(0.62), "load, 50 Ω", "start", RED)
text(px(I_LOAD) + 4, py(LOAD * I_LOAD) - 44, "working point", "start")
text(px(I_LOAD) + 4, py(LOAD * I_LOAD) - 28, "15.4 mA", "start")
text((X0 + X1) / 2, Y0 + 42, "current from A to B, mA")
out.append(f'<text transform="translate(352 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle" font-size="13" '
           f'fill="{INK}">voltage between A and B, V</text>')

if __name__ == "__main__":
    print(VTH, RTH, VTH / RTH, I_LOAD)
    save(660, 308)
