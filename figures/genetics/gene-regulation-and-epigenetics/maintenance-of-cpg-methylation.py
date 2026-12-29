"""Copying of CpG methylation at replication, and the level predicted over 60 divisions.

Left: a parental duplex with three CpG sites, one hemimethylated daughter duplex, and the same after DNMT1.
Right: m' = m(1 + mu - d)/2 + d/2 for (mu, d) = (0, 0), (0.98, 0), (0.98, 0.06); steady state d/(1 - mu + d) = 0.75.
Used by genetics/gene-regulation-and-epigenetics/dna-methylation.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 370, font=13)
fig.text(150, 22, "One round of copying", 14, weight="bold")
SITES = (75, 150, 225)


def duplex(y, bottom, new):
    """Two strands; upper marks are 1 0 1, lower marks are given; new = lower strand newly made."""
    fig.line(35, y, 265, y, INK, 2.4)
    fig.line(35, y + 26, 265, y + 26, BLUE if new else INK, 2.4, "7 5" if new else None)
    for x, up, low in zip(SITES, (1, 0, 1), bottom):
        fig.circle(x - 7, y, 6, RED if up else "#fbf8f2", RED)
        fig.circle(x + 7, y + 26, 6, RED if low else "#fbf8f2", RED)


duplex(62, (1, 0, 1), False)
fig.text(150, 48, "before: both strands marked, or neither")
fig.arrow(150, 100, 150, 130)
fig.text(160, 120, "replication", anchor="start")
duplex(162, (0, 0, 0), True)
fig.text(150, 149, "one daughter: new strand (dashed) bare")
fig.arrow(150, 200, 150, 230)
fig.text(160, 220, "UHRF1 and DNMT1", anchor="start")
duplex(262, (1, 0, 1), True)
fig.text(150, 249, "pattern restored, bare site left bare")
fig.circle(60, 322, 6, RED, RED)
fig.text(72, 327, "methylated C", anchor="start")
fig.circle(172, 322, 6, "#fbf8f2", RED)
fig.text(184, 327, "unmethylated C", anchor="start")

X = lambda n: 350 + n * 4.75
Y = lambda m: 310 - m * 250
fig.text(490, 22, "Predicted methylation level", 14, weight="bold")
fig.line(350, 310, 640, 310)
fig.line(350, 310, 350, 50)
for n in range(0, 61, 10):
    fig.line(X(n), 310, X(n), 315)
    fig.text(X(n), 331, str(n))
for m in (0, 0.25, 0.5, 0.75, 1):
    fig.line(345, Y(m), 350, Y(m))
    fig.text(341, Y(m) + 5, f"{m:g}", anchor="end")
fig.text(495, 354, "cell divisions")


def run(m, mu, d, n=60):
    out = [(X(0), Y(m))]
    for k in range(1, n + 1):
        m = m * (1 + mu - d) / 2 + d / 2
        out.append((X(k), Y(m)))
    return out


fig.line(350, Y(0.75), 635, Y(0.75), INK, 1, "2 4")
fig.path(run(1, 0, 0), RED, 2.2, "7 4")
fig.path(run(1, 0.98, 0), OCHRE, 2.2, "2 4")
fig.path(run(1, 0.98, 0.06), BLUE, 2.4)
fig.path(run(0, 0.98, 0.06), BLUE, 2.4)
fig.text(384, Y(0.03), "no upkeep", color=RED, anchor="start")
fig.text(560, Y(0.50), "copying only", color=OCHRE, anchor="start")
fig.text(480, Y(0.93), "copying + de novo", color=BLUE, anchor="start")
fig.text(405, Y(0.14), "same, from zero", color=BLUE, anchor="start")
fig.save(__file__)
