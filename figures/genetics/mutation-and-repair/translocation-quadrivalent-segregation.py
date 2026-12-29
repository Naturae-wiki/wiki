"""Cross formed in meiosis by the four chromosomes of a reciprocal translocation carrier, and the
segregation classes observed in 10,846 human blastocysts (counts of Xie et al. 2022).
Used by genetics/mutation-and-repair/chromosomal-rearrangements.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, BLUE, OCHRE, GREEN, RED

COUNTS = [("alternate", "N1 + N2  or  T1 + T2", 5005, "balanced"),
          ("adjacent-1", "N1 + T2  or  N2 + T1", 3397, "unbalanced"),
          ("adjacent-2", "N1 + T1  or  N2 + T2", 1349, "unbalanced"),
          ("3:1", "three and one", 585, "unbalanced"),
          ("other", "4:0 or undetermined", 510, "")]
TOTAL = sum(c[2] for c in COUNTS)
assert TOTAL == 10846

fig = Svg(660, 330)
cx, cy, g = 150, 165, 6


def seg(x1, y1, x2, y2, chrom):
    fig.line(x1, y1, x2, y2, BLUE if chrom == 1 else OCHRE, 5, None if chrom == 1 else "9 7")


L, V = 110, 100
seg(cx - L, cy - g, cx - g, cy - g, 1), seg(cx - g, cy - g, cx - g, cy - V, 1)      # N1
seg(cx + L, cy + g, cx + g, cy + g, 2), seg(cx + g, cy + g, cx + g, cy + V, 2)      # N2
seg(cx - L, cy + g, cx - g, cy + g, 1), seg(cx - g, cy + g, cx - g, cy + V, 2)      # T1
seg(cx + L, cy - g, cx + g, cy - g, 2), seg(cx + g, cy - g, cx + g, cy - V, 1)      # T2
for x in (cx - 65, cx + 65):
    for y in (cy - g, cy + g):
        fig.circle(x, y, 6.5, fill=INK)
fig.text(cx - 50, cy - 40, "N1", 16, weight="bold")
fig.text(cx + 50, cy - 40, "T2", 16, weight="bold")
fig.text(cx - 50, cy + 52, "T1", 16, weight="bold")
fig.text(cx + 50, cy + 52, "N2", 16, weight="bold")
fig.text(cx, 24, "Pairing in prophase I", 15, weight="bold")
fig.line(30, 298, 62, 298, BLUE, 5)
fig.text(70, 303, "from chr. 1", 13, anchor="start")
fig.line(160, 298, 192, 298, OCHRE, 5, "9 7")
fig.text(200, 303, "from chr. 2", 13, anchor="start")

X0, S = 335, 5.6
fig.text(X0, 24, "What reaches one pole, and how often", 15, anchor="start", weight="bold")
for k, (name, gam, n, kind) in enumerate(COUNTS):
    y = 44 + 54 * k
    pc = 100 * n / TOTAL
    fig.text(X0, y + 12, f"{name}: {gam}" + (f" ({kind})" if kind else ""), 13, anchor="start")
    fig.rect(X0, y + 18, S * pc, 18, fill=GREEN if kind == "balanced" else RED if kind else "none", width=1.2)
    fig.text(X0 + S * pc + 7, y + 32, f"{pc:.1f}%", 13, anchor="start")
fig.save(__file__)
