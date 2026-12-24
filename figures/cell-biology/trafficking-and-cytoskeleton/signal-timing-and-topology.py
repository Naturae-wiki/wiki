"""Time window for SRP during synthesis, and four topologies of proteins at the ER membrane.

Used by content/cell-biology/trafficking-and-cytoskeleton/protein-sorting.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

RATE, EXPOSED = 5, 30 + 40  # residues per second; residues made when the signal is outside
fig = Svg(660, 440, 13)
X = lambda t: 130 + 5.8 * t
fig.text(20, 24, "a  Synthesis at 5 residues per second", 14, anchor="start", weight="bold")
t0 = EXPOSED / RATE
for y, n in ((66, 400), (106, 60)):
    end = n / RATE
    fig.text(120, y + 15, f"{n} residues", anchor="end")
    fig.rect(X(0), y, X(min(end, t0)) - X(0), 22, "#ddd3bf")
    if end > t0:
        fig.rect(X(t0), y, X(end) - X(t0), 22, "#cfe0c0", GREEN)
        fig.text((X(t0) + X(end)) / 2, y + 16, f"signal exposed: {end - t0:.0f} s for SRP")
    else:
        fig.text(X(t0) + 10, y + 16, f"finished at {end:.0f} s, signal not fully exposed", anchor="start", color=RED)
fig.line(X(t0), 54, X(t0), 146, RED, 1.4, "5 4")
fig.text(X(t0), 47, "signal outside, 14 s", color=RED)
fig.line(X(0), 146, X(85), 146)
for t in range(0, 81, 20):
    fig.line(X(t), 146, X(t), 151)
    fig.text(X(t), 166, str(t))
fig.text(X(85) + 6, 166, "s", anchor="start")

fig.text(20, 206, "b  Topologies in the ER membrane", 14, anchor="start", weight="bold")
T, B = 290, 335
fig.rect(80, T, 565, B - T, "#eadfc8", "none")
fig.line(80, T, 645, T)
fig.line(80, B, 645, B)
fig.text(12, 262, "cytosol", anchor="start")
fig.text(12, 317, "membrane", anchor="start")
fig.text(12, 372, "lumen", anchor="start")
def helix(x, c):
    fig.rect(x - 9, T - 3, 18, B - T + 6, c, INK, rx=7)
def end(x, y, s):
    fig.text(x, y, s, weight="bold")
fig.path([(125, 365), (140, 352), (155, 372), (170, 355), (185, 365)], BLUE, 2.5)
end(114, 370, "N"); end(196, 370, "C")
for x, top, bot, c in ((290, "C", "N", GREEN), (430, "N", "C", RED)):
    fig.line(x, 256, x, 370, BLUE, 2.5)
    helix(x, c)
    end(x, 250, top); end(x, 385, bot)
fig.path([(545, 256), (545, 350), (555, 366), (585, 366), (595, 350), (595, 256)], BLUE, 2.5)
helix(545, RED); helix(595, GREEN)
end(545, 250, "N"); end(595, 250, "C")
for x, a, b in ((155, "cleaved signal", "only"), (290, "cleaved signal", "+ stop-transfer"),
                (430, "signal-anchor", ""), (570, "signal-anchor", "+ stop-transfer")):
    fig.text(x, 408, a); fig.text(x, 425, b)
fig.save(__file__)
