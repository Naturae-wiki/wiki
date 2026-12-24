"""Top: silicon-oxygen tetrahedra seen from above, joined into the main silicate anions.
Bottom left: bridging oxygens per silicon against the amount of metal oxide added to silica.
Bottom right: how sodium oxide opens one Si-O-Si bridge.
Used by content/inorganic-chemistry/solid-state-chemistry/silicates-and-glass.md"""
import sys
from math import cos, pi, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE, PAPER

fig = Svg(660, 530)
S = 15.0                                  # distance from the centre of a triangle to its corners


def dots(points, color, size):              # round dots as one path, to keep the file small
    if points:
        d = "".join(f"M{a} {b}h0" for a, b in points)
        fig.raw(f'<path d="{d}" stroke="{color}" stroke-width="{size}" stroke-linecap="round"/>')


def anion(sites, x0, y0, continues=()):
    """sites: (x, y, up) in units of S; corners shared by two triangles are bridging oxygens (filled)."""
    count, tri = {}, []
    for x, y, up in sites:
        c = [(x0 + S * (x + cos(a)), y0 - S * (y + sin(a)))
             for a in ((pi / 2 if up else -pi / 2) + 2 * pi * k / 3 for k in range(3))]
        tri.append(c)
        for p in c:
            k = (round(p[0]), round(p[1]))
            k = next((q for q in count if abs(q[0] - k[0]) + abs(q[1] - k[1]) < 4), k)
            count[k] = count.get(k, 0) + 1
    d = "".join("M" + "L".join(f"{a:.0f} {b:.0f}" for a, b in c) + "Z" for c in tri)
    fig.raw(f'<path d="{d}" fill="#e3dccd" stroke="{INK}" stroke-width="1.2"/>')
    red = [k for k, n in count.items() if n > 1
           or any(abs(k[0] - (x0 + S * u)) + abs(k[1] - (y0 - S * v)) < 5 for u, v in continues)]
    other = [k for k in count if k not in red] + [(round(x0 + S * x), round(y0 - S * y)) for x, y, _ in sites]
    dots(red + other, INK, 7.6)
    dots(red, RED, 5.2)
    dots(other, PAPER, 5.2)


h = sqrt(3)                               # neighbouring centres are 2 S apart
anion([(0, 0, True)], 60, 80)
anion([(0, 1, False), (0, -1, True)], 160, 72)
anion([(2 * sin(k * pi / 3), 2 * cos(k * pi / 3), k % 2 == 0) for k in range(6)], 285, 72)
chain = [(h * (i - 2.5), -0.5 if i % 2 else 0.5, i % 2 == 0) for i in range(6)]
end = [(h * -3, 0), (h * 3, 0)]
anion(chain, 500, 72, end)
fig.text(60, 142, "SiO_4^{4−}", 14)
fig.text(160, 142, "Si_2O_7^{6−}", 14)
fig.text(285, 142, "Si_6O_{18}^{12−}, ring", 14)
fig.text(500, 142, "SiO_3^{2−}, chain", 14)
double = [(h * (i - 2.5), 2 if i % 2 == 0 else 1, i % 2 == 0) for i in range(6)]
low = [(x, -y, not up) for x, y, up in double]
# both rows: triangles that point to the other row share that corner
anion(double + low, 165, 217, [(s * h * 3, t * 1.5) for s in (-1, 1) for t in (-1, 1)])
sheet = []
for r in (-1, 0, 1):
    for i in range(7):
        x, up = h * (i - 3), (i + r) % 2 == 0
        sheet.append((x, 3 * r + (0.5 if up else -0.5), up))
edge = [(h * 3.5 * s, 3 * r) for s in (-1, 1) for r in (-1, 0, 1)]
edge += [(h * (i - 3), t * 4.5) for i in range(7) for t in (-1, 1)]
anion(sheet, 480, 228, edge)
fig.text(165, 285, "Si_4O_{11}^{6−}, double chain", 14)
fig.text(480, 318, "Si_2O_5^{2−}, sheet", 14)

# bridges per silicon against mole fraction of modifier
X = lambda v: 60 + 3.9 * v
Y = lambda b: 490 - 38 * b
fig.text(38, 318, "bridging O per Si", 13, anchor="start")
fig.line(60, Y(0), X(70), Y(0))
fig.line(60, Y(0), 60, Y(4) - 4)
for b in range(5):
    fig.line(56, Y(b), 60, Y(b), width=1.2)
    fig.text(50, Y(b) + 4.5, str(b), 13, anchor="end")
for v in (0, 20, 40, 60):
    fig.line(X(v), Y(0), X(v), Y(0) + 4, width=1.2)
    fig.text(X(v), Y(0) + 18, str(v), 13)
fig.text(X(35), 524, "mol% of Na_2O + CaO + MgO", 13)
fig.path([(X(v), Y(4 - 2 * v / (100 - v))) for v in [200 / 3 * k / 60 for k in range(61)]], BLUE, 2.2)
for v, b, lab, dx, dy in ((0, 4, "silica", 10, -2), (100 / 3, 3, "sheet", 9, -4), (50, 2, "chain", 9, -2),
                          (200 / 3, 0, "single SiO_4", 6, -12)):
    fig.circle(X(v), Y(b), 4, fill=INK)
    fig.text(X(v) + dx, Y(b) + dy, lab, 13, anchor="start")
fig.circle(X(29.2), Y(3.17), 4.5, fill=PAPER, stroke=RED, width=2)
fig.text(X(27), Y(3.17) + 20, "window glass", 13, RED, "end")

# a bridge opened by sodium oxide
fig.text(515, 345, "a modifier opens a bridge", 13, weight="bold")
fig.text(515, 383, "≡Si−O−Si≡  +  Na_2O", 15)
fig.arrow(515, 396, 515, 424)
fig.text(515, 452, "≡Si−O^−  Na^+   Na^+  ^−O−Si≡", 15)
fig.text(515, 490, "red: O shared by two Si; open: other O", 13)
fig.text(515, 510, "(centre circle: O above the Si)", 13)
fig.save(__file__)
