"""Left: sigma donation and pi back-donation in a linear M-C-O unit (schematic orbitals).
Right: infrared-active CO stretching wavenumbers of homoleptic carbonyls against charge.
Free CO and the two cations: Bistoni et al., Chem. Sci. 2016, 7, 1174. Tetrahedral series: rounded textbook values (t2 mode).
Used by content/inorganic-chemistry/transition-metals-and-organometallics/metal-carbonyls.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 400)


def lobe(x, y, rx, ry, angle, shade, color=INK):
    fig.raw(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({angle} {x} {y})" '
            f'fill="{shade}" stroke="{color}" stroke-width="1.4"/>')


POS, NEG, M, C, O = "#b9cfdd", "#fbf8f2", 60, 150, 225
# sigma: filled carbon lone pair toward an empty metal orbital
fig.text(145, 26, "σ donation", 15, RED, weight="bold")
lobe(M + 32, 95, 20, 11, 0, NEG)
lobe(M - 32, 95, 20, 11, 0, NEG)
lobe(C - 22, 95, 21, 14, 0, POS)
for x, s in ((M, "M"), (C + 8, "C"), (O, "O")):
    fig.text(x, 100, s, 16, weight="bold")
for dy in (-5, 0, 5):
    fig.line(C + 17, 95 + dy, O - 10, 95 + dy)
fig.curved(C - 20, 76, 112, 48, 80, 78)
fig.text(145, 138, "lone pair of C to empty metal orbital", 13)
# pi: filled metal d orbital toward empty CO pi*
fig.text(145, 196, "π back-donation", 15, BLUE, weight="bold")
y = 270
for sx, sy, a, shade in ((1, -1, -45, POS), (1, 1, 45, NEG), (-1, -1, 45, NEG), (-1, 1, -45, POS)):
    lobe(M + sx * 26, y + sy * 26, 22, 10, a, shade)
for x, s1, s2, r in ((C + 8, POS, NEG, 21), (O, NEG, POS, 14)):
    lobe(x, y - 7 - r, 11 if r > 20 else 9, r, 0, s1)
    lobe(x, y + 7 + r, 11 if r > 20 else 9, r, 0, s2)
for x, s in ((M, "M"), (C + 8, "C"), (O, "O")):
    fig.text(x, y + 6, s, 16, weight="bold")
fig.curved(M + 48, y - 44, 125, y - 68, C - 5, y - 38, BLUE)
fig.text(145, 345, "filled metal d orbital to empty π* of CO", 13)
fig.text(145, 366, "(shaded and open lobes: opposite signs)", 13)

X = lambda q: 480 - 44 * q
Y = lambda v: 330 - (v - 1700) * 0.45
fig.line(325, 330, 640, 330)
fig.line(325, 50, 325, 330)
for v in range(1700, 2301, 100):
    fig.line(320, Y(v), 325, Y(v))
    fig.text(316, Y(v) + 5, str(v), 13, anchor="end")
for q in (3, 2, 1, 0, -1, -2):
    fig.line(X(q), 330, X(q), 335)
    fig.text(X(q), 351, "0" if q == 0 else f"{'+' if q > 0 else '−'}{abs(q)}", 13)
fig.text(480, 374, "charge of the complex", 14)
fig.text(300, 26, "C–O stretching wavenumber (cm^{−1})", 14, anchor="start")
fig.line(325, Y(2143), 640, Y(2143), INK, 1.5, "6 4")
fig.text(638, Y(2143) - 7, "free CO, 2143", 13, anchor="end")
fig.path([(X(q), Y(v)) for q, v in ((0, 2060), (-1, 1890), (-2, 1790))], BLUE, 1.8)
for q, v, s, dx, dy, a in ((0, 2060, "[Ni(CO)_4]", -9, 20, "end"), (-1, 1890, "[Co(CO)_4]^−", -11, 8, "end"),
                           (-2, 1790, "[Fe(CO)_4]^{2−}", -12, 5, "end")):
    fig.circle(X(q), Y(v), 5, fill=BLUE, stroke=BLUE)
    fig.text(X(q) + dx, Y(v) + dy, s, 14, BLUE, a)
for q, v, s in ((3, 2254, "[Ir(CO)_6]^{3+}"), (2, 2279, "[Hg(CO)_2]^{2+}")):
    fig.rect(X(q) - 5, Y(v) - 5, 10, 10, fill=RED, stroke=RED)
    fig.text(X(q) + 12, Y(v) + (20 if q == 3 else 4), s, 14, RED, "start")
fig.save(__file__)
