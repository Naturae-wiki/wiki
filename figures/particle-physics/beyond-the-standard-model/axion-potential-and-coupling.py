"""Axion potential and axion-photon coupling.

Left: vacuum energy of QCD against the angle theta, from the lowest-order formula with two light
quarks (solid, m_u/m_d = 0.47), and a pure cosine of the same curvature (dashed).
Right: coupling to photons against mass. The KSVZ and DFSZ lines use E/N = 0 and 8/3. Search
results: CAST 2024, ALPS II 2025, and ADMX, whose bars mark the mass ranges it has searched.
Used by content/particle-physics/beyond-the-standard-model/axions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/particle-physics/beyond-the-standard-model/axion-potential-and-coupling.py
"""
from math import cos, log10, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="start", color=INK, size=12, box=0):
    """A label; box > 0 puts a white rectangle of that width behind it."""
    if box:
        x0 = {"start": x, "middle": x - box / 2, "end": x - box}[anchor]
        out.append(f'<rect x="{x0 - 2:.1f}" y="{y - size:.1f}" width="{box + 4}" '
                   f'height="{size + 4}" fill="#fff"/>')
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}">{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


Y0, Y1 = 262, 40
Z = 0.47                      # m_u / m_d
BETA = 4 * Z / (1 + Z) ** 2


def lx(t):
    return 52 + (t + pi) / (2 * pi) * 244


def ly(v):
    return Y0 - v / 0.70 * (Y0 - Y1)


def pot(t):
    """V(theta) - V(0) in units of (m_pi f_pi)^2."""
    return 1 - sqrt(1 - BETA * sin(t / 2) ** 2)


ts = [-pi + i * pi / 40 for i in range(81)]
curve([(lx(t), ly(BETA / 4 * (1 - cos(t)))) for t in ts], INK, 1.3, "5 3")
curve([(lx(t), ly(pot(t))) for t in ts], BLUE)
t0 = 1.9
out.append(f'<circle cx="{lx(t0):.1f}" cy="{ly(pot(t0)) - 6:.1f}" r="5.5" fill="{RED}"/>')
tip = (lx(1.15) - 14, ly(pot(1.15)) - 8)
path(f"M{lx(1.75) - 14:.1f} {ly(pot(1.75)) - 8:.1f}L{tip[0]:.1f} {tip[1]:.1f}m-1 -10l1 10l8 -6", RED, 1.5)
text(lx(0), ly(0.36), "field rolls to", "middle", RED)
text(lx(0), ly(0.36) + 15, "zero angle", "middle", RED)
path(f"M52 {Y1 - 8}V{Y0}H296")
path("".join(f"M{lx(t):.1f} {Y0}v4" for t in (-pi, -pi / 2, 0, pi / 2, pi)) + "".join(f"M52 {ly(v / 10):.1f}h-4" for v in range(8)))
for t, s in ((-pi, "−π"), (-pi / 2, "−π/2"), (0, "0"), (pi / 2, "π/2"), (pi, "π")):
    text(lx(t), Y0 + 17, s, "middle")
for v in range(8):
    text(45, ly(v / 10) + 4, f"{v / 10:g}", "end")
text(174, Y0 + 38, "effective angle θ (rad)", "middle")
vtext(14, (Y0 + Y1) / 2, "energy density / (mπ fπ)²")
text(174, 18, "potential of the axion field", "middle")

ALPHA = 1 / 137.036


def coupling(m, en):
    """|g| in 1/GeV for a mass m in eV; f_a = 5.70e-6 eV * 1e12 GeV / m."""
    return ALPHA / (2 * pi) * abs(en - 1.92) * m / (5.70e-6 * 1e12)


def rx(m):
    return 404 + (log10(m) + 7) / 6 * 240


def ry(g):
    return Y0 - (log10(g) + 17) / 9 * (Y0 - Y1)


for en, color, dash, name in ((0, RED, "", "KSVZ"), (8 / 3, RED, "7 4", "DFSZ")):
    curve([(rx(m), ry(coupling(m, en))) for m in (1e-7, 1e-1)], color, 1.6, dash)
path(f"M{rx(1e-7):.1f} {ry(5.8e-11):.1f}H{rx(0.02):.1f}", BLUE, 2.2)
path(f"M{rx(1e-7):.1f} {ry(1.5e-9):.1f}H{rx(1e-4):.1f}", GREEN, 2.2, "2 4")
for lo, hi, en in ((2.7e-6, 4.2e-6, 8 / 3), (4.55e-6, 5.42e-6, 0)):
    a, b2 = rx(lo), rx(hi)
    path(f"M{a:.1f} {ry(coupling(lo, en)):.1f}V{Y1 + 82}H{b2:.1f}V{ry(coupling(hi, en)):.1f}Z", INK, 1, fill="#cfcac4")
text(rx(2.6e-7), ry(5.8e-11) + 16, "CAST 2024 (Sun)", "start", BLUE)
text(rx(1.3e-7), ry(1.5e-9) - 7, "ALPS II 2025 (laboratory)", "start", GREEN)
text(rx(7e-6), ry(3.5e-13), "ADMX", "start")
text(rx(1.6e-3), ry(3e-13) - 14, "KSVZ", "end", RED)
text(rx(2.5e-3), ry(2e-13) + 18, "DFSZ", "start", RED)
path(f"M404 {Y1 - 8}V{Y0}H644")
path("".join(f"M{rx(10.0 ** n):.1f} {Y0}v4" for n in range(-7, 0)) + "".join(f"M404 {ry(10.0 ** n):.1f}h-4" for n in range(-17, -7, 2)))
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
for n in range(-7, 0, 2):
    text(rx(10.0 ** n), Y0 + 17, "10" + str(n).translate(SUP), "middle")
for n in range(-17, -7, 2):
    text(397, ry(10.0 ** n) + 4, "10" + str(n).translate(SUP), "end")
text(524, Y0 + 38, "axion mass (eV)", "middle")
vtext(348, (Y0 + Y1) / 2, "coupling to photons (1/GeV)")
text(524, 18, "models and searches", "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
