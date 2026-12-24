"""Left: the three idealised survivorship curves on a logarithmic scale. Right: l_x m_x of a life table.

Left: l = exp(-6.908 u^k), u = age / age reached by 1 in 1000, with k = 5 (type I), 1 (II), 0.3 (III).
Right: the invented life table of the page; the bars add up to R_0 and balance at the generation time T.
Used by content/ecology/populations/survivorship-and-life-tables.md.
"""
import sys
from math import exp, log, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

L = [1, 0.3, 0.18, 0.099, 0.045, 0.009]
M = [0, 1.5, 3, 3.75, 3, 1.5]

fig = Svg(660, 340, font=14)
x0, y0, w, h = 62, 280, 250, 220
fig.text(x0 + w / 2, 24, "Three idealised survivorship curves", weight="bold")
fig.text(x0 - 40, 48, "fraction surviving (log scale)", size=13, anchor="start")
fig.line(x0, y0, x0 + w, y0)
fig.line(x0, y0, x0, y0 - h)
for k, lab in enumerate(["1", "0.1", "0.01", "0.001"]):
    y = y0 - h + k * h / 3
    fig.line(x0 - 4, y, x0, y)
    fig.text(x0 - 8, y + 5, lab, size=13, anchor="end")
for t in (0, 0.5, 1):
    fig.line(x0 + t * w, y0, x0 + t * w, y0 + 4)
    fig.text(x0 + t * w, y0 + 19, f"{t:g}", size=13)
fig.text(x0 + w / 2, y0 + 42, "age / age reached by 1 in 1000", size=13)
for k, col, dash in ((5, BLUE, None), (1, INK, "8 4"), (0.3, RED, "2 4")):
    pts = [((i / 70) ** (3 if k < 1 else 1)) for i in range(71)]
    fig.path([(x0 + u * w, y0 + h / 3 * log10(exp(log(1000) * u ** k))  - h) for u in pts], col, 2.4, dash)
fig.text(x0 + 0.76 * w, y0 - 0.93 * h, "type I", color=BLUE)
fig.text(x0 + 0.58 * w, y0 - 0.56 * h, "type II", color=INK)
fig.text(x0 + 0.25 * w, y0 - 0.17 * h, "type III", color=RED)

x0, w = 400, 240
fig.text(x0 + w / 2, 24, "Daughters per newborn female", weight="bold")
fig.text(x0 - 40, 48, "l_x m_x", anchor="start", italic=True)
fig.line(x0, y0, x0 + w, y0)
fig.line(x0, y0, x0, y0 - h)
for t in (0, 0.2, 0.4, 0.6):
    y = y0 - t / 0.6 * h
    fig.line(x0 - 4, y, x0, y)
    fig.text(x0 - 8, y + 5, f"{t:g}", size=13, anchor="end")
R0 = sum(a * b for a, b in zip(L, M))
T = sum(x * a * b for x, (a, b) in enumerate(zip(L, M))) / R0
px = lambda x: x0 + 20 + x * 40
for x, (a, b) in enumerate(zip(L, M)):
    v = a * b
    if v:
        fig.rect(px(x) - 13, y0 - v / 0.6 * h, 26, v / 0.6 * h, fill="#d9c08f", stroke=OCHRE)
        fig.text(px(x) - (14 if x == 2 else 0), y0 - v / 0.6 * h - 6, f"{v:.4f}" if v < 0.1 else f"{v:.2f}", size=13)
    fig.text(px(x), y0 + 19, str(x), size=13)
fig.text(x0 + w / 2, y0 + 42, "age x (years)", size=13)
fig.line(px(T), y0, px(T), 70, GREEN, 2, "6 4")
fig.text(px(T) + 18, 80, f"T = {T:.2f} years", color=GREEN, anchor="start")
fig.text(px(T) + 18, 106, f"sum = R_0 = {R0:.2f}", anchor="start")
fig.save(__file__)
