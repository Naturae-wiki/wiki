"""Adapter, strategy and observer in the greenhouse monitor, with the computed values of each step.
Used by software-engineering/designing-software/design-patterns."""
import sys
from pathlib import Path
from statistics import median
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, BLUE, PALE

d = Diagram(760, 400)
d.box(20, 90, 110, 44, "probe\nread_f()", fill=PALE["grey"], size=13)
d.box(200, 90, 120, 44, "adapter\ncelsius()", fill=PALE["ochre"], size=13)
d.box(390, 90, 120, 44, "monitor\nstep()", fill=PALE["blue"], size=13, lw=2.5)
d.box(390, 14, 120, 34, "smoothing rule", fill=PALE["green"], size=13)
d.box(620, 55, 110, 34, "log", size=13)
d.box(620, 135, 110, 34, "alarm", size=13)
d.line([(200, 112), (130, 112)], arrow=True)
d.line([(390, 112), (320, 112)], arrow=True)
d.line([(450, 90), (450, 48)], arrow=True)
d.line([(510, 105), (620, 72)], arrow=True, dash="5 3")
d.line([(510, 119), (620, 152)], arrow=True, dash="5 3")
d.text(260, 152, "ADAPTER", size=12, bold=True)
d.text(378, 31, "STRATEGY", size=12, bold=True, anchor="end")
d.text(675, 112, "OBSERVERS", size=12, bold=True)
d.text(380, 192, "solid arrow: calls a named interface; dashed arrow: calls whoever subscribed", size=12)

F = [68, 68, 104, 68, 86, 86]
C = [(f - 32) * 5 / 9 for f in F]
M = [median(C[max(0, i - 2):i + 1]) for i in range(6)]
rows = [("step", range(1, 7)), ("probe, °F", F), ("latest value, °C", C), ("median of last 3, °C", M)]
for r, (name, vals) in enumerate(rows):
    y = 222 + 36 * r
    d.text(230, y + 16, name, anchor="end", bold=r == 0)
    for i, v in enumerate(vals):
        hot = r >= 2 and v > 28
        d.box(245 + i * 78, y, 78, 32, f"{v:g}" + (" alarm" if hot else ""), fill=PALE["red"] if hot else
              (PALE["grey"] if r == 0 else "#ffffff"), bold=hot, size=13)
d.text(480, 382, "alarm: value above 28 °C", size=12, color=RED)
d.save(__file__)
