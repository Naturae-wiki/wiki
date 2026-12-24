"""Two classical paths near a hard wall and their interference.

Left: from x' = 5 nm to x = 3 nm in 10 fs an electron can go straight or bounce off the wall at
x = 0. Right: |K|^2 divided by the free value, 4 sin^2(m x x' / hbar t), for an electron and for a
particle five times heavier; the dashed line is the sum of the two classical densities.
Used by content/quantum-mechanics/path-integral/semiclassical-limit-of-path-integral.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/path-integral/two-paths-near-a-wall.py
"""
from math import sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 330
D = 1.054571817e-34 / 9.1093837e-31 * 1e3  # hbar / electron mass in nm^2/fs
T, XS, XE, X_MAX = 10.0, 5.0, 3.0, 4.0
Y0, Y1 = 275, 40


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def lx(x):
    return 70 + x / 6 * 210


def ly(t):
    return Y0 - t / 11 * (Y0 - Y1)


def rx(x):
    return 370 + x / X_MAX * 290


def ry(v, base):
    return base - v / 4 * 95


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       '<g fill="none" stroke-linejoin="round">']
hatch = "".join(f"M60 {y + 9}l10 -9" for y in range(Y1, Y0 - 8, 12))
out.append(f'<path stroke="{INK}" d="M70 {Y0}H285{hatch}'
           + "".join(f"M{lx(x):.1f} {Y0}v4" for x in range(0, 7, 2)) + '"/>')
out.append(f'<path d="M70 {Y1}V{Y0}" stroke="{INK}" stroke-width="2.5"/>')
tb = T * XS / (XS + XE)
out.append(f'<path d="M{lx(XS):.1f} {ly(0):.1f}L{lx(XE):.1f} {ly(T):.1f}" stroke="{BLUE}" '
           'stroke-width="2.2"/>')
out.append(f'<path d="M{lx(XS):.1f} {ly(0):.1f}L{lx(0):.1f} {ly(tb):.1f}L{lx(XE):.1f} {ly(T):.1f}" '
           f'stroke="{GREEN}" stroke-width="2.2" stroke-dasharray="7 4"/>')
for mass, base, colour in ((1, 145, BLUE), (5, Y0, INK)):
    out.append(f'<path stroke="{INK}" d="M370 {base - 100}V{base}H660'
               + "".join(f"M{rx(x):.1f} {base}v4" for x in range(5))
               + "".join(f"M370 {ry(v, base):.1f}h-4" for v in (0, 2, 4)) + '"/>')
    n = 240 if mass == 1 else 700
    p = " ".join(f"{rx(X_MAX * i / n):.1f},"
                 f"{ry(4 * sin(mass * X_MAX * i / n * XS / (D * T)) ** 2, base):.1f}" for i in range(n + 1))
    out.append(f'<polyline points="{p}" stroke="{colour}" stroke-width="{1.7 if mass == 1 else 1}"/>')
    out.append(f'<path d="M370 {ry(2, base):.1f}H660" stroke="{RED}" stroke-width="2" '
               'stroke-dasharray="7 4"/>')
out.append("</g>")
for x, t in ((XS, 0), (XE, T)):
    out.append(f'<circle cx="{lx(x):.1f}" cy="{ly(t):.1f}" r="4.5" fill="{RED}"/>')


def text(x, y, s, anchor="start", colour=INK):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{colour}">{s}</text>')


for x in range(0, 7, 2):
    text(lx(x), Y0 + 18, str(x), "middle")
text(177, Y0 + 40, "distance from the wall (nm)", "middle")
out.append(f'<text transform="translate(40 {(Y0 + Y1) / 2:g}) rotate(-90)" text-anchor="middle">'
           'time (upwards, 0 to 10 fs)</text>')
text(70, 20, "two classical paths")
text(lx(4.2), ly(6), "direct", colour=BLUE)
text(lx(.75), ly(6.3), "reflected", colour=GREEN)
text(lx(XS) + 9, ly(0) - 8, "start")
text(lx(XE) + 9, ly(T) + 2, "end")
for x in range(5):
    text(rx(x), Y0 + 18, str(x), "middle")
for base in (145, Y0):
    for v in (0, 2, 4):
        text(362, ry(v, base) + 4, str(v), "end")
text(515, Y0 + 40, "end point x (nm)", "middle")
text(370, 20, f"|{it('K')}|² / free value (dashed: classical sum)")
text(660, 41, "electron", "end", BLUE)
text(660, 171, "five times heavier", "end")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
