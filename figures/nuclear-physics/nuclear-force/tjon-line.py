"""Binding energies of helium-4 against hydrogen-3 for several nuclear forces (Tjon line).

Open circles: two-nucleon forces only (AV18, Nijm II, Nijm 93, Nijm I, CD-Bonn). Filled squares: with a
three-nucleon force (AV18+TM', AV18+UIX, AV18+TM, CD-Bonn+TM). Star: experiment. Values in MeV from
Nogga, Kamada, Gloeckle and Barrett, arXiv nucl-th/0112026, tables I, II, IV and V. The line is a
least-squares fit to the open circles.
Used by content/nuclear-physics/nuclear-force/three-nucleon-forces.md.

Writes a small hand-built SVG next to this script.
Run: python figures/nuclear-physics/nuclear-force/tjon-line.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H, X0, X1, Y0, Y1 = 620, 360, 70, 590, 305, 25
TWO = [("AV18", 7.628, 24.25), ("Nijm II", 7.659, 24.56), ("Nijm 93", 7.668, 24.53),
       ("Nijm I", 7.741, 24.98), ("CD-Bonn", 8.013, 26.26)]
THREE = [("AV18+TM′", 8.448, 28.36), ("AV18+UIX", 8.484, 28.50), ("AV18+TM", 8.478, 28.84),
         ("CD-Bonn+TM", 8.478, 29.15)]
EXP = (8.482, 28.30)

px = lambda e: X0 + (e - 7.5) / 1.2 * (X1 - X0)
py = lambda e: Y0 - (e - 23.5) / 6.5 * (Y0 - Y1)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="start", colour=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{colour}"{extra}>{s}</text>')


xs = [7.6 + 0.2 * i for i in range(6)]
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}' + "".join(f"M{px(e):.1f} {Y0}v4" for e in xs)
           + "".join(f"M{X0} {py(e):.1f}h-4" for e in range(24, 31)) + f'" fill="none" stroke="{INK}"/>')
for e in xs:
    text(px(e), Y0 + 18, f"{e:.1f}", "middle")
for e in range(24, 31):
    text(X0 - 8, py(e) + 4, str(e), "end")
text((X0 + X1) / 2, Y0 + 40, "binding energy of hydrogen-3 (MeV)", "middle")
text(0, 0, "binding energy of helium-4 (MeV)", "middle",
     extra=f' transform="translate(28 {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
n = len(TWO)
mx, my = sum(p[1] for p in TWO) / n, sum(p[2] for p in TWO) / n
slope = sum((p[1] - mx) * (p[2] - my) for p in TWO) / sum((p[1] - mx) ** 2 for p in TWO)
line = lambda e: my + slope * (e - mx)
out.append(f'<path d="M{px(7.53):.1f} {py(line(7.53)):.1f}L{px(8.68):.1f} {py(line(8.68)):.1f}" '
           f'stroke="{INK}" stroke-dasharray="6 4"/>')
for name, a, b in TWO:
    out.append(f'<circle cx="{px(a):.1f}" cy="{py(b):.1f}" r="5" fill="white" stroke="{BLUE}" stroke-width="2"/>')
for name, a, b in THREE:
    out.append(f'<rect x="{px(a) - 4.5:.1f}" y="{py(b) - 4.5:.1f}" width="9" height="9" fill="{RED}"/>')
star = " ".join(f"{px(EXP[0]) + (9 if k % 2 == 0 else 3.8) * sin(k * pi / 5):.1f},"
                f"{py(EXP[1]) - (9 if k % 2 == 0 else 3.8) * cos(k * pi / 5):.1f}" for k in range(10))
out.append(f'<polygon points="{star}" fill="{INK}" stroke="white"/>')
text(px(7.628) + 9, py(24.25) + 13, "AV18", colour=BLUE)
text(px(7.741) + 10, py(24.98) + 12, "Nijm I", colour=BLUE)
text(px(8.013) + 10, py(26.26) + 12, "CD-Bonn", colour=BLUE)
text(px(8.484) + 12, py(28.50) + 0, "AV18+UIX", colour=RED)
text(px(8.478) - 11, py(29.15) + 4, "CD-Bonn+TM", "end", colour=RED)
text(px(8.482) + 13, py(28.30) + 15, "experiment")
ly = Y1 + 14
out.append(f'<circle cx="{X0 + 22}" cy="{ly}" r="5" fill="white" stroke="{BLUE}" stroke-width="2"/>')
text(X0 + 34, ly + 4, "two-nucleon forces only", colour=BLUE)
out.append(f'<rect x="{X0 + 17}" y="{ly + 17}" width="9" height="9" fill="{RED}"/>')
text(X0 + 34, ly + 26, "with a three-nucleon force", colour=RED)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(slope, line(8.482))
