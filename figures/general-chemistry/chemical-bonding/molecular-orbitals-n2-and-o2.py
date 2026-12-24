"""Valence molecular-orbital diagrams of the nitrogen and oxygen molecules (order of the levels, not to scale),
filled electron by electron. Used by
content/general-chemistry/chemical-bonding/molecular-orbitals-of-diatomic-molecules.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 400, font=13)
GREY = "#a79f93"


ARROWS = []


def electron(x, y, up):
    s = 1 if up else -1
    ARROWS.append(f"M{x:.0f},{y + 9 * s:.0f}v{-19 * s}m-3,{5 * s}l3,{-5 * s}l3,{5 * s}")


def box(x, y, n, color=INK, dash=None, half=15):
    fig.line(x - half, y, x + half, y, color, 2.4, dash)
    for i in range(n):
        electron(x + (-5 if i == 0 else 5) * (n == 2), y, i == 0)


def hund(n, boxes):
    """Electrons in each of the degenerate boxes: one each first, then pairs."""
    return [n // boxes + (i < n % boxes) for i in range(boxes)]


def diagram(x0, name, electrons_2p, levels, valence, s_y, p_y):
    fig.text(x0, 22, name, weight="bold")
    left, right = x0 - 118, x0 + 118
    for lab, deg, y, atom, _ in levels:
        ay = s_y if atom == "s" else p_y
        edge = 34 if deg == 2 else 15
        fig.line(left + (40 if atom == "p" else 15), ay, x0 - edge - 2, y, GREY, 0.9, "3 3")
        fig.line(right - (40 if atom == "p" else 15), ay, x0 + edge + 2, y, GREY, 0.9, "3 3")
    for side in (left, right):
        box(side, s_y, 2)
        for i, n in enumerate(hund(electrons_2p, 3)):
            box(side + (i - 1) * 27, p_y, n, half=11)
        fig.text(side, s_y + 26, "2s")
        fig.text(side, p_y + 26, "2p")
    left_over = valence
    for lab, deg, y, atom, anti in levels:
        n = min(left_over, 2 * deg)
        left_over -= n
        c = RED if anti else BLUE
        for i, k in enumerate(hund(n, deg)):
            box(x0 + (i - (deg - 1) / 2) * 36, y, k, c, "5 3" if anti else None)
        fig.text(x0, y + 24, lab, color=c, box=True)


# lowest level first: label, degeneracy, height, parent orbital, antibonding
N2 = [("σ_{2s}", 1, 345, "s", False), ("σ*_{2s}", 1, 278, "s", True), ("π_{2p}", 2, 224, "p", False),
      ("σ_{2p}", 1, 172, "p", False), ("π*_{2p}", 2, 102, "p", True), ("σ*_{2p}", 1, 50, "p", True)]
O2 = [("σ_{2s}", 1, 345, "s", False), ("σ*_{2s}", 1, 285, "s", True), ("σ_{2p}", 1, 226, "p", False),
      ("π_{2p}", 2, 174, "p", False), ("π*_{2p}", 2, 102, "p", True), ("σ*_{2p}", 1, 50, "p", True)]
diagram(168, "N_2: ten valence electrons", 3, N2, 10, 312, 150)
diagram(492, "O_2: twelve valence electrons", 4, O2, 12, 315, 150)
fig.line(330, 35, 330, 375, width=0.6, dash="2 4")
fig.text(168, 392, "bond order (8 − 2)/2 = 3")
fig.text(492, 392, "bond order (8 − 4)/2 = 2")
fig.raw(f'<path d="{"".join(ARROWS)}" fill="none" stroke="{INK}" stroke-width="1.4"/>')
fig.save(__file__)
