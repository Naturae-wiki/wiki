"""Corrosion of iron as a short-circuited cell: a water drop on iron, and scratches through zinc and tin coatings.

Used by physical-chemistry/electrochemistry/corrosion. Schematic, not to scale.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

IRON, WATER = "#b9bcc0", "#dce9f0"
RUST = "#a8552a"
fig = Svg(660, 430)


def dome(cx, base, a, h, n=60):
    return [(cx - a + 2 * a * k / n, base - h * (1 - (2 * k / n - 1) ** 2) ** 0.6) for k in range(n + 1)]


# left: drop on iron
fig.text(165, 24, "Water drop on iron", 15, weight="bold")
fig.path(dome(165, 230, 135, 130), BLUE, 2, None, WATER, True)
fig.rect(10, 230, 310, 110, IRON, "none", 0)
fig.line(10, 230, 128, 230, INK, 1.5)
fig.line(202, 230, 320, 230, INK, 1.5)
fig.path([(128, 230), (140, 244), (165, 250), (190, 244), (202, 230)], INK, 1.5, None, WATER)
fig.line(130, 230, 200, 230, WATER, 4)
for x in (62, 232):
    fig.path([(x, 229), (x + 6, 218), (x + 18, 222), (x + 28, 216), (x + 36, 229)], RUST, 1, None, RUST, True)
fig.arrow(165, 238, 165, 190, INK, 1.8)
fig.text(165, 180, "Fe^{2+}", 15)
for s in (-1, 1):
    fig.arrow(165 + s * 28, 275, 165 + s * 112, 275, RED, 2)
    fig.text(165 + s * 70, 294, "e^−", 14, RED)
    fig.arrow(165 + s * 140, 128, 165 + s * 106, 162, BLUE, 1.8)
    fig.text(165 + s * 146, 118, "O_2", 14, BLUE)
    fig.text(165 + s * 80, 196, "OH^−", 14)
fig.text(165, 292, "iron", 14)
fig.text(165, 320, "anode in the middle", 13)
fig.text(165, 362, "Middle: Fe → Fe^{2+} + 2 e^−", 14)
fig.text(165, 388, "Rim: O_2 + 2 H_2O + 4 e^− → 4 OH^−", 14)
fig.text(165, 414, "Between them: rust", 14, RUST)

# right: scratched coatings
for y0, metal, color, title in ((36, "Zn", "#d5dbe6", "Scratch through zinc"), (252, "Sn", "#efe6c8", "Scratch through tin")):
    fig.text(495, y0 - 16, title, 15, weight="bold")
    fig.path(dome(495, y0 + 74, 105, 62), BLUE, 2, None, WATER, True)
    fig.rect(350, y0 + 74, 290, 22, color, INK, 1.2)
    fig.rect(350, y0 + 96, 290, 54, IRON, INK, 1.2)
    fig.rect(470, y0 + 71, 50, 26, WATER, "none", 0)
    fig.line(470, y0 + 74, 470, y0 + 96)
    fig.line(520, y0 + 74, 520, y0 + 96)
    fig.text(365, y0 + 90, metal, 14)
    fig.text(365, y0 + 128, "Fe", 14)
    if metal == "Zn":
        fig.arrow(438, y0 + 80, 438, y0 + 52, INK, 1.8)
        fig.text(440, y0 + 46, "Zn^{2+}", 14)
        fig.text(506, y0 + 34, "O_2", 14, BLUE)
        fig.arrow(506, y0 + 42, 500, y0 + 90, BLUE, 1.6)
        fig.arrow(430, y0 + 116, 492, y0 + 116, RED, 2)
        fig.text(461, y0 + 137, "e^−", 14, RED)
        fig.text(495, y0 + 168, "zinc dissolves, iron is protected", 13)
    else:
        fig.arrow(495, y0 + 104, 495, y0 + 56, INK, 1.8)
        fig.text(495, y0 + 49, "Fe^{2+}", 14)
        for s in (-1, 1):
            fig.arrow(495 + s * 14, y0 + 116, 495 + s * 76, y0 + 116, RED, 2)
            fig.text(495 + s * 45, y0 + 137, "e^−", 14, RED)
            fig.text(495 + s * 62, y0 + 48, "O_2", 14, BLUE)
            fig.arrow(495 + s * 62, y0 + 54, 495 + s * 62, y0 + 72, BLUE, 1.6)
        fig.text(495, y0 + 168, "iron dissolves, fast, in the scratch", 13)
fig.save(__file__)
