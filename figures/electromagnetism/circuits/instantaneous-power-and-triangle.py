"""Power taken by a motor of 2.0 kW with power factor 0.70 on 230 V, 50 Hz mains.

Left: instantaneous power over one period (solid) with its average (dashed), and voltage and current
divided by their peaks below it; shaded where the load returns energy. Right: the power triangle
before and after a capacitor in parallel raises the power factor to 0.95.
Used by content/electromagnetism/circuits/ac-power.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/circuits/instantaneous-power-and-triangle.py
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


P, PF, PF2 = 2.0, 0.70, 0.95            # kW and power factors
S = P / PF
TH = acos(PF)
QL, Q2 = P * tan(TH), P * tan(acos(PF2))

X0, X1 = 62, 340


def px(t):
    """t in units of the period."""
    return X0 + t * (X1 - X0)


def py(p):
    return 172 - p / 5 * 145


def power(t):
    return P + S * cos(4 * pi * t - TH)


# --- Left, top: instantaneous power, with V = cos(2 pi t) and I lagging by TH ---
zeros = sorted((s * (pi - acos(P / S)) + TH + 2 * pi * k) / (4 * pi) for s in (-1, 1) for k in range(-1, 3))
zeros = [z for z in zeros if 0 < z < 1]
for a, b in zip(zeros[::2], zeros[1::2]):
    pts = [(px(a + (b - a) * i / 12), py(power(a + (b - a) * i / 12))) for i in range(13)]
    out.append('<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f'z" fill="{RED}" fill-opacity=".35"/>')
line([(X0, 18), (X0, 208)], INK, 1)
line([(X0, py(0)), (X1, py(0))], INK, 1)
for v in range(-1, 6):
    line([(X0 - 5, py(v)), (X0, py(v))], INK, 1)
    text(X0 - 9, py(v) + 5, str(v).replace("-", "−"), "end")
line([(px(i / 80), py(power(i / 80))) for i in range(81)], RED, 2.4)
line([(X0, py(P)), (X1, py(P))], RED, 1.6, "7 4")
text(X1 + 6, py(P) + 5, "P", "start", RED)
text(px(0.36), py(4.35), "power, kW", "middle", RED)
text(px(0.345), 224, "shaded: energy returned", color=RED)
# --- Left, bottom: voltage and current ---
line([(X0, 280), (X1, 280)], INK, 1)
line([(px(i / 60), 280 - 38 * cos(2 * pi * i / 60)) for i in range(61)], INK, 2)
line([(px(i / 60), 280 - 38 * cos(2 * pi * i / 60 - TH)) for i in range(61)], BLUE, 2, "3 3")
text(px(0.2) - 14, 304, "V", "middle")
text(px(0.42), 262, "I", "middle", BLUE)
text((X0 + X1) / 2, 340, "one period, 20 ms")

# --- Right: triangles, 90 pixels per kW ---
OX, OY, U = 420, 292, 100


def tri(q, color, dash):
    line([(OX, OY), (OX + U * P, OY - U * q)], color, 2.4, dash)


arrow(OX, OY, OX + U * P, OY, RED, 2.6, 10)
tri(QL, INK, "")
tri(Q2, GREEN, "7 4")
line([(OX + U * P, OY), (OX + U * P, OY - U * Q2)], INK, 2)
arrow(OX + U * P, OY - U * QL, OX + U * P, OY - U * Q2, BLUE, 2.4, 10)
text(OX + U, OY + 20, "P = 2.0 kW", color=RED)
text(OX + 86, OY - U * QL * 0.5 - 16, f"S = {S:.2f} kVA", "end")
text(OX + 88, OY - 58, f"{P / PF2:.2f} kVA", "start", GREEN)
text(OX + U * P + 9, OY - U * (QL + Q2) / 2, "capacitor", "start", BLUE)
text(OX + U * P + 9, OY - U * (QL + Q2) / 2 + 17, f"{QL - Q2:.2f} kvar", "start", BLUE)
text(OX + U * P + 9, OY - U * Q2 / 2 + 5, f"{Q2:.2f} kvar", "start")
text(OX + U * P, OY - U * QL - 10, f"Q = {QL:.2f} kvar")

if __name__ == "__main__":
    print(S, QL, Q2, zeros)
    save(720, 350)
