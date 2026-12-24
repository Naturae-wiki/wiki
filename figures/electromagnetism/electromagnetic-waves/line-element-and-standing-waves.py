"""Circuit of a short piece of a transmission line, and the voltage pattern along a mismatched line.

Top: series inductance L' dz and shunt capacitance C' dz. Bottom: |1 + G exp(-2ikd)| against the distance
d from the load, for loads of 50, 100 and 0 ohm on a lossless 50 ohm line.
Used by content/electromagnetism/electromagnetic-waves/transmission-lines.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electromagnetic-waves/line-element-and-standing-waves.py
"""
from cmath import exp
from math import pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 460
Z0 = 50.0

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


# --- Top: one element ---
YT, YB, XA, XB = 50, 140, 150, 530
coil = "".join("a11 11 0 0 1 22 0" for _ in range(4))
out.append(f'<g fill="none" stroke="{INK}" stroke-width="2">'
           f'<path d="M{XA} {YT}H270{coil}H{XB}M{XA} {YB}H{XB}"/>'
           f'<path d="M440 {YT}V88M440 102V{YB}M422 88h36M422 102h36"/>'
           f'<path d="M{XA - 60} {YT}H{XA}M{XA - 60} {YB}H{XA}M{XB} {YT}h60M{XB} {YB}h60" stroke-dasharray="4 4"/></g>')
for x, y in ((XA, YT), (XA, YB), (XB, YT), (XB, YB)):
    out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{INK}"/>')
out.append(f'<path d="M{XA + 25} {YT}h28" stroke="{RED}" stroke-width="3"/>'
           f'<polygon points="{XA + 64},{YT} {XA + 52},{YT - 6} {XA + 52},{YT + 6}" fill="{RED}"/>'
           f'<path d="M{XB - 28} {YT}h16" stroke="{RED}" stroke-width="3"/>'
           f'<polygon points="{XB - 6},{YT} {XB - 18},{YT - 6} {XB - 18},{YT + 6}" fill="{RED}"/>')
text(XA + 45, YT - 14, "I(z)", color=RED)
text(XB + 4, YT - 14, "I(z + Δz)", color=RED)
text(314, YT - 20, "L′Δz")
text(468, 100, "C′Δz", "start")
text(XA, 100, "V(z)", color=BLUE)
text(XB + 14, 100, "V(z + Δz)", "start", BLUE)
out.append(f'<path d="M{XA} 164H{XB}M{XA} 159v10M{XB} 159v10" stroke="{INK}" fill="none"/>')
text((XA + XB) / 2, 182, "Δz")

# --- Bottom: voltage amplitude, load on the right ---
X0, X1, Y0, Y1, DMAX = 60, 590, 400, 225, 1.25


def px(d):
    return X1 - d / DMAX * (X1 - X0)


def py(v):
    return Y0 - v / 2.0 * (Y0 - Y1)


ticks = "".join(f"M{px(d / 4):.1f} {Y0}v5" for d in range(6)) + "".join(f"M{X0} {py(v / 2):.1f}h-5" for v in range(5))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
for zl, color, dash in ((50.0, INK, ""), (100.0, BLUE, ' stroke-dasharray="8 4"'), (0.0, RED, ' stroke-dasharray="2 4"')):
    g = (zl - Z0) / (zl + Z0)
    pts = [i * DMAX / 100 for i in range(101)]
    out.append('<polyline points="' + " ".join(f"{px(d):.1f},{py(abs(1 + g * exp(-4j * pi * d))):.1f}" for d in pts)
               + f'" fill="none" stroke="{color}" stroke-width="2.4"{dash}/>')
    text(X1 + 8, py(abs(1 + g)) + 4, "short" if zl == 0 else f"{zl:.0f} Ω", "start", color)
for d in range(6):
    text(px(d / 4), Y0 + 20, f"{d / 4:g}")
for v in range(5):
    text(X0 - 9, py(v / 2) + 4, f"{v / 2:g}", "end")
text((X0 + X1) / 2, Y0 + 42, "distance from the load, in wavelengths")
text(X0 - 30, Y1 - 12, "voltage amplitude / incident amplitude", "start")
text(X1 + 8, Y1 - 12, "load:", "start")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
