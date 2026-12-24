"""Levels of chromatin packing in an interphase nucleus, and the elements a linear chromosome needs.

Top: double helix, nucleosomes on a string, a loop held by cohesin, territories in a nucleus.
Bottom: a linear chromosome with telomeres, origins and centromere, and the same chromosome
after replication, condensed. Schematic, each panel with its own scale (sizes written on it).
Used by content/cell-biology/cell-division/chromosomes-and-chromatin.md
"""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

f = Svg(660, 450, font=13)
heads = [(82, "DNA double helix", "2 nm wide"), (247, "Nucleosomes", "beads about 11 nm wide"),
         (412, "Loop held by cohesin", "up to about a million bp"), (577, "Territories", "nucleus: 5 to 10 µm")]
for x, a, b in heads:
    f.text(x, 22, a, weight="bold")
    f.text(x, 200, b)
for x in (165, 330, 495):
    f.line(x, 32, x, 185, "#c9c1b4", 1)

# 1 double helix (minor/major grooves ignored)
for ph, col in ((0, BLUE), (2.4, INK)):
    f.path([(22 + 120 * i / 70, 110 + 16 * sin(2 * pi * i / 70 * 2.5 + ph)) for i in range(0, 71, 2)], col, 2.4)

# 2 beads: DNA wraps the core, linker between; H1 at the entry
xs = [195, 247, 299]
f.path([(170, 100), (180, 100)], BLUE, 2.4)
for k, x in enumerate(xs):
    f.circle(x, 110, 14, fill="#e8d3a8", stroke=OCHRE)
    for dy in (-6, 5):
        f.path([(x - 15, 110 + dy - 3), (x, 110 + dy + 3), (x + 15, 110 + dy - 3)], BLUE, 2.4)
    if k < 2:
        f.path([(x + 15, 112), (x + 26, 116), (x + 37, 101)], BLUE, 2.4)
f.path([(314, 112), (325, 116)], BLUE, 2.4)
f.text(247, 72, "histone core", color=OCHRE)
f.line(247, 77, 247, 95, OCHRE, 1)
f.text(247, 160, "linker DNA", color=BLUE)
f.line(247, 146, 272, 119, BLUE, 1)

# 3 loop of beads with a cohesin ring at its base
pts = [(412 + 42 * sin(t) * (0.35 + 0.65 * sin(t / 2) ** 2), 148 - 45 * (1 - cos(t))) for t in [2 * pi * i / 80 for i in range(81)]]
f.path([(345, 158), (380, 156), (407, 150)] + pts[2:-2:3] + [(417, 150), (445, 156), (480, 158)], BLUE, 1.6)
for i in range(6, 78, 5):
    f.circle(*pts[i], 4, fill="#e8d3a8", stroke=OCHRE, width=1.2)
for x, y in ((352, 157.5), (368, 157), (384, 155.5), (440, 155.5), (456, 157), (472, 157.5)):
    f.circle(x, y, 4, fill="#e8d3a8", stroke=OCHRE, width=1.2)
f.raw(f'<ellipse cx="412" cy="145" rx="15" ry="7" fill="none" stroke="{RED}" stroke-width="3"/>')
f.text(412, 180, "cohesin ring", color=RED)

# 4 nucleus: Voronoi-like sectors as separate patches with different hatching/letters
cx, cy, R = 577, 110, 66
f.circle(cx, cy, R, stroke=INK, width=2.4)
cols = ["#d9e4ec", "#e8d3a8", "#dfe8d2", "#efd8d2", "#e6e0d6"]
for k in range(5):
    a0 = 2 * pi * k / 5
    px, py = cx + 39 * cos(a0), cy + 39 * sin(a0)
    f.path([(px + (19 + 3 * sin(3 * t + k)) * cos(t), py + (19 + 3 * cos(2 * t + k)) * sin(t))
            for t in [2 * pi * i / 12 for i in range(12)]], INK, 1, fill=cols[k], close=True)
    f.text(px, py + 5, "ABCDE"[k])
f.circle(cx, cy, 13, fill="#c9c1b4", stroke="none")

f.line(20, 218, 640, 218, "#c9c1b4", 1)
f.text(20, 242, "What a linear chromosome needs", anchor="start", weight="bold")

# unreplicated chromosome
y = 312
f.rect(40, y - 8, 350, 16, fill="#d9e4ec", stroke=BLUE, rx=8)
for x in (40, 368):
    f.rect(x, y - 8, 22, 16, fill=RED, stroke=RED, rx=7)
f.rect(158, y - 8, 30, 16, fill=OCHRE, stroke=OCHRE)
for x in (95, 230, 285, 338):
    f.path([(x, y - 7), (x + 6, y), (x, y + 7), (x - 6, y)], INK, 1.2, fill="#ffffff", close=True)
f.text(51, 280, "telomere", color=RED)
f.text(173, 280, "centromere", color=OCHRE)
f.text(379, 280, "telomere", color=RED)
f.text(285, 280, "origins")
for x in (240, 285, 330):
    f.line(285 + (x - 285) * 0.3, 285, x, y - 11, INK, 1)
f.text(215, 350, "before replication: one DNA molecule")
f.text(51, 380, "protects the end", color=RED, anchor="start")
f.text(51, 402, "carries the kinetochore, where the spindle pulls", color=OCHRE, anchor="start")
f.text(51, 424, "start replication; many per chromosome", anchor="start")
f.rect(34, 370, 10, 10, fill=RED, stroke=RED, rx=3)
f.rect(34, 392, 10, 10, fill=OCHRE, stroke=OCHRE)
f.path([(39, 412), (45, 419), (39, 426), (33, 419)], INK, 1.2, fill="#ffffff", close=True)

# replicated, condensed
for s in (-1, 1):
    def edge(t):  # inner edge approaches the axis at the centromere (t = 0.4)
        return 3 + 9 * min(1, abs(t - 0.4) / 0.35)
    y0, H = 250, 160
    ts = [0, 0.05, 0.2, 0.33, 0.35, 0.4, 0.45, 0.47, 0.6, 0.75, 0.95, 1]
    w = 20
    inner = [(520 + s * edge(t), y0 + H * t) for t in ts]
    outer = [(520 + s * (edge(t) + (w if abs(t - 0.4) > 0.06 else 12)), y0 + H * t) for t in reversed(ts)]
    f.path(inner + outer, BLUE, 1.5, fill="#d9e4ec", close=True)
    for t0, t1 in ((0, 0.06), (0.94, 1)):
        xa = 520 + s * edge(t0 if t0 else 0)
        f.rect(min(xa, xa + s * w), y0 + H * t0, w, H * 0.06, fill=RED, stroke=RED)
    f.circle(520 + s * 20, y0 + H * 0.4, 5, fill=OCHRE, stroke=INK, width=1)
f.text(565, 300, "kinetochore", anchor="start", size=13)
f.line(562, 300, 546, 311, INK, 1)
f.text(520, 430, "replicated and condensed:")
f.text(520, 445, "two sister chromatids")
f.save(__file__)
