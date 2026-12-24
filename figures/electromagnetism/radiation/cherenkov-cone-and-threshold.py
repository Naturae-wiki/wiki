"""Cherenkov radiation: the wake as envelope of wavelets, and the angle against kinetic energy.

Left: a charge at 0.95 c in water (n = 1.33); circles of radius (c/n) t around earlier positions, their
common tangents and the direction of the light. Right: arccos(1/(beta n)) for electron, muon, proton.
Used by content/electromagnetism/radiation/cherenkov-radiation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/radiation/cherenkov-cone-and-threshold.py
"""
from math import acos, atan2, cos, degrees, log10, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 700, 330
INDEX, BETA = 1.33, 0.95
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def line(d, color=INK, w=2.0, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" {extra}/>')


def arrow(x1, y1, x2, y2, color=INK, w=2.4):
    a = atan2(y2 - y1, x2 - x1)
    line(f"M{x1:.1f} {y1:.1f}L{x2 - 8 * cos(a):.1f} {y2 - 8 * sin(a):.1f}", color, w)
    p = [(x2, y2)] + [(x2 - 11 * cos(a + k), y2 - 11 * sin(a + k)) for k in (0.42, -0.42)]
    out.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="{color}"/>')


# --- Left: wavelets and wake. The charge is at QX; it was at QX - d a time d/v ago. ---
QX, QY, TH = 285, 180, acos(1 / (BETA * INDEX))
LONG = 140                                        # distance of the oldest wavelet drawn
for d in range(28, LONG + 1, 28):
    r = d * cos(TH)                               # (c/n) t = d / (beta n)
    out.append(f'<circle cx="{QX - d}" cy="{QY}" r="{r:.1f}" fill="none" stroke="{BLUE}" stroke-width="1.3"/>'
               f'<circle cx="{QX - d}" cy="{QY}" r="2.4" fill="{INK}"/>')
reach = LONG * sin(TH)                            # length of the tangent, from the charge
wx, wy = reach * sin(TH), reach * cos(TH)         # its components
line(f"M{QX - wx:.1f} {QY - wy:.1f}L{QX} {QY}L{QX - wx:.1f} {QY + wy:.1f}", RED, 2.8)
line(f"M20 {QY}H{QX}", w=1.2, extra='stroke-dasharray="4 4"')
arrow(QX, QY, QX + 52, QY)
out.append(f'<circle cx="{QX}" cy="{QY}" r="6" fill="{INK}"/>')
r = LONG * cos(TH) + 34
arrow(QX - LONG, QY, QX - LONG + r * cos(TH), QY - r * sin(TH), GREEN)
line(f"M{QX - LONG + 24} {QY}A24 24 0 0 0 {QX - LONG + 24 * cos(TH):.1f} {QY - 24 * sin(TH):.1f}", w=1.6)
text(QX - LONG + 32, QY - 7, "θ")
text(QX - LONG + r * cos(TH) + 6, QY - r * sin(TH), "light", "start", GREEN)
text(QX + 30, QY + 24, "charge")
text(QX - 40, QY + 78, "wake", "start", RED)
text(170, 20, "wavelets of a charge at 0.95 c in water")

# --- Right: angle against kinetic energy ---
X0, X1, Y0, Y1 = 420, 675, 262, 50                # energies 0.1 MeV to 10^4 MeV; angles 0 to 50 degrees


def px(k):
    return X0 + (log10(k) + 1) / 5 * (X1 - X0)


def py(a):
    return Y0 - a / 50 * (Y0 - Y1)


line(f"M{X0} {Y1}V{Y0}H{X1}" + "".join(f"M{px(10**j):.1f} {Y0}v5" for j in range(-1, 5))
     + "".join(f"M{X0} {py(a):.1f}h-5" for a in range(0, 51, 10)), w=1.4)
for j, s in ((-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "10³"), (4, "10⁴")):
    text(px(10**j), Y0 + 20, s)
for a in range(0, 51, 10):
    text(X0 - 9, py(a) + 5, f"{a}°", "end")
for mc2, col, dash, name, k0 in ((0.511, INK, "", "electron", 1.1), (105.66, BLUE, "8 4", "muon", 38),
                                 (938.27, RED, "2 4", "proton", 1900)):
    k_min = mc2 * (1 / sqrt(1 - 1 / INDEX**2) - 1)
    pts = []
    for i in range(61):
        k = k_min * (1e4 / k_min) ** ((i / 60) ** 2)   # denser near threshold, where the curve is steep
        beta = sqrt(1 - 1 / (1 + k / mc2) ** 2)
        pts.append(f"{px(k):.1f} {py(degrees(acos(min(1, 1 / (beta * INDEX))))):.1f}")
    line("M" + "L".join(pts), col, 2.5, f'stroke-dasharray="{dash}"')
    text(px(k0), {"electron": py(16), "muon": py(26), "proton": py(8)}[name], name,
         "end" if name == "muon" else "start", col)
text((X0 + X1) / 2, Y0 + 42, "kinetic energy (MeV)")
text((X0 + X1) / 2, 20, "angle of the light in water")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
