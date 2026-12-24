"""Top: hydrogenation of an alkene on a metal surface in three stages, both hydrogens arriving on the lower face.
Bottom: enthalpies of the butenes above butane and of ethyne and ethene above ethane, from enthalpies of formation
(kJ/mol, 298 K); trans to cis difference 4.6 kJ/mol.
Used by organic-chemistry/reaction-mechanisms/hydrogenation-of-alkenes."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

HF = {"butane": -126.0, "but-1-ene": 0.05, "trans-but-2-ene": -11.18, "cis-but-2-ene": -11.18 + 4.60,
      "ethane": -84.0, "ethene": 52.4, "ethyne": 227.4}
above = {k: HF[k] - HF["butane" if "but" in k else "ethane"] for k in HF}
print({k: round(v, 1) for k, v in above.items()})

fig = Svg(660, 500)


def metal(x, y):
    """Row of metal atoms under a surface line at height y."""
    for k in range(6):
        fig.circle(x - 75 + 30 * k, y + 15, 14, fill="#d9d3c8", stroke="#8a8378", width=1.2)


def carbon_groups(x, y, up, side):
    """Two groups on a carbon, one toward the reader (wedge) and one away (hash), both pointing up."""
    fig.raw(f'<polygon points="{x},{y} {x + side * 26 - 4},{y - up + 9} {x + side * 26 + 3},{y - up + 15}" fill="{INK}"/>')
    for k in range(1, 6):
        t = k / 5
        px, py, h = x + side * 10 * t, y - (up + 12) * t, 0.6 + 3 * t
        fig.line(px - h, py, px + h, py, width=1.3)
    fig.text(x + side * 35, y - up + 18, "a" if side < 0 else "a", 14, BLUE, weight="bold")
    fig.text(x + side * 13, y - up - 17, "b", 14, GREEN, weight="bold")


def h(x, y):
    fig.text(x, y + 5, "H", 15, RED, weight="bold")


YS = 158
for x, head in ((112, "1. both adsorbed"), (330, "2. first H added"), (548, "3. second H added, release")):
    metal(x, YS)
    fig.text(x, 20, head, 14, weight="bold")

# 1
fig.line(90, 112, 134, 112)
fig.line(90, 117, 134, 117)
carbon_groups(90, 112, 18, -1)
carbon_groups(134, 112, 18, 1)
for x in (90, 134):
    fig.line(x, 121, x, 154, BLUE, 1.4, "3 4")
for x in (42, 182):
    h(x, 138)
    fig.line(x, 147, x, 156, RED, 1.6)
# 2
fig.line(308, 112, 352, 112, width=1.8)
carbon_groups(308, 112, 18, -1)
carbon_groups(352, 112, 18, 1)
fig.line(308, 112, 308, 126, RED, 1.8)
h(308, 134)
fig.line(352, 112, 352, 156, width=1.8)
h(400, 138)
fig.line(400, 147, 400, 156, RED, 1.6)
# 3
fig.line(526, 98, 570, 98, width=1.8)
carbon_groups(526, 98, 18, -1)
carbon_groups(570, 98, 18, 1)
for x in (526, 570):
    fig.line(x, 98, x, 114, RED, 1.8)
    h(x, 122)
fig.arrow(206, 100, 246, 100)
fig.arrow(424, 100, 464, 100)
fig.text(330, 212, "The metal delivers both H atoms to the same face: syn addition", 13, italic=True)
fig.line(14, 226, 646, 226, "#d0c7ba", 1)


def level(x, y, w, name, value, color=INK):
    fig.line(x, y, x + w, y, color, 3)
    fig.text(x + w / 2, y - 8, name, 13, color)
    if value:
        fig.arrow(x + w / 2, y + 5, x + w / 2, 459, color, 1.5)
        fig.text(x + w / 2, 400, value, 14, color, weight="bold", box=True)


# butenes: axis from 90 to 130 kJ/mol, then a break
Y = lambda e: 380 - (e - 100) * 4.0
fig.text(190, 248, "C_4H_8 + H_2, relative to butane (axis broken)", 13)
for x, k, c in ((24, "but-1-ene", INK), (136, "cis-but-2-ene", BLUE), (248, "trans-but-2-ene", GREEN)):
    level(x, Y(above[k]), 100, k, f"−{above[k]:.0f}", c)
fig.line(24, 462, 348, 462, INK, 3)
fig.text(186, 482, "butane", 13)
for y in (436, 441):
    fig.line(14, y + 3, 358, y - 3, "#fbf8f2", 4)
for x in (74, 186, 298):
    for y in (433, 443):
        fig.line(x - 7, y + 3, x + 7, y - 3, width=1.2)

# ethyne, ethene, ethane: linear scale
Z = lambda e: 462 - e * 0.60
fig.line(378, 236, 378, 490, "#d0c7ba", 1)
fig.text(520, 248, "C_2 series, relative to ethane", 13)
for e, name, dx in ((above["ethyne"], "ethyne + 2 H_2", 0), (above["ethene"], "ethene + H_2", 0), (0, "ethane", 0)):
    fig.line(400, Z(e), 520, Z(e), INK, 3)
    fig.text(530, Z(e) + 5, name, 13, anchor="start")
for a, b in (("ethyne", "ethene"), ("ethene", "ethane")):
    fig.arrow(460, Z(above[a]) + 4, 460, Z(above[b]) - 3, RED, 1.6)
    fig.text(472, (Z(above[a]) + Z(above[b])) / 2 + 5, f"−{above[a] - above[b]:.0f}", 14, RED, "start", weight="bold")
fig.text(646, 494, "ΔH in kJ/mol", 13, anchor="end", italic=True)
fig.save(__file__)
