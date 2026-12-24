"""Zero-, first- and second-order decays with the same initial half-life, and the ln test plot.

Left: [A]/[A]0 against t/t_half. Right: ln([A]/[A]0) for the same curves, straight only for order one.
Used by content/physical-chemistry/chemical-kinetics/integrated-rate-laws.md
"""
import sys
from math import log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

# fraction left at x = t / t_half(initial); order 0 stops at x = 2
ORDERS = [("order 0", GREEN, "2 5", lambda x: 1 - x / 2),
          ("order 1", RED, None, lambda x: 2 ** -x),
          ("order 2", BLUE, "9 5", lambda x: 1 / (1 + x))]
XMAX, Y0, Y1 = 5, 320, 45


def panel(fig, x0, x1, top, bottom, ticks, title):
    def px(x, y):
        return x0 + (x1 - x0) * x / XMAX, Y1 + (Y0 - Y1) * (top - y) / (top - bottom)
    fig.line(x0, Y0, x0, Y1)
    fig.line(x0, Y0, x1, Y0)
    for t in range(XMAX + 1):
        x, _ = px(t, top)
        fig.line(x, Y0, x, Y0 + 5)
        fig.text(x, Y0 + 20, str(t), 13)
    for v, lab in ticks:
        _, y = px(0, v)
        fig.line(x0 - 5, y, x0, y)
        fig.text(x0 - 9, y + 5, lab, 13, anchor="end")
    fig.text((x0 + x1) / 2, 24, title)
    fig.text((x0 + x1) / 2, 362, "time / initial half-life")
    return px


fig = Svg(660, 380)
L = panel(fig, 50, 310, 1, 0, [(0, "0"), (0.25, "0.25"), (0.5, "0.5"), (0.75, "0.75"), (1, "1")],
          "fraction left, [A]/[A]_0")
R = panel(fig, 390, 650, 0, -4, [(-i, f"−{i}" if i else "0") for i in range(5)], "ln([A]/[A]_0)")
for name, color, dash, f in ORDERS:
    end = 2 if name == "order 0" else XMAX
    pts = [end * i / 70 for i in range(71)]
    fig.path([L(x, f(x)) for x in pts], color, 2.3, dash)
    fig.path([R(x, log(f(x))) for x in pts if f(x) > 0.0183], color, 2.3, dash)
fig.circle(*L(1, 0.5), 4.5, fill=INK)
fig.circle(*R(1, log(0.5)), 4.5, fill=INK)
fig.text(*L(1.2, 0.53), "half left", 13, anchor="start")
fig.text(*L(1.62, 0.055), "order 0", 13, GREEN, "end", "bold")
fig.text(*L(3.75, 0.105), "order 1", 13, RED, "start", "bold")
fig.text(*L(3.4, 0.27), "order 2", 13, BLUE, "start", "bold")
fig.text(*R(1.75, -3.6), "order 0", 13, GREEN, "end", "bold")
fig.text(*R(3.75, -3.1), "order 1", 13, RED, "end", "bold")
fig.text(*R(3.5, -1.2), "order 2", 13, BLUE, "start", "bold")
fig.save(__file__)
