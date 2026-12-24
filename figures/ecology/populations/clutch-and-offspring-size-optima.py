"""Two life-history optima. Left: recruits per brood and yearly factor against clutch size; right: offspring size.

Left: n s(n) / 2 with s = 0.3 (1 - n/16), and the same plus adult survival 0.6 - 0.03 n.
Right: (R/m)(1 - m0/m), R = 100, m0 = 2.  Used by content/ecology/populations/life-history-strategies.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 340, font=14)


def axes(x0, w, title, ylab, xlab, xmax, xt, ymax, yt):
    fig.text(x0 + w / 2, 24, title, weight="bold")
    fig.text(x0 - 40, 50, ylab, size=13, anchor="start")
    fig.line(x0, 280, x0 + w, 280)
    fig.line(x0, 280, x0, 70)
    X, Y = (lambda v: x0 + v / xmax * w), (lambda v: 280 - v / ymax * 210)
    for v in xt:
        fig.line(X(v), 280, X(v), 284)
        fig.text(X(v), 299, f"{v:g}", size=13)
    for v in yt:
        fig.line(x0 - 4, Y(v), x0, Y(v))
        fig.text(x0 - 8, Y(v) + 5, f"{v:g}", size=13, anchor="end")
    fig.text(x0 + w / 2, 322, xlab, size=13)
    return X, Y


X, Y = axes(62, 250, "How many eggs?", "per female per year", "clutch size n", 16, (0, 4, 8, 12, 16), 1.2, (0, 0.4, 0.8, 1.2))
rec = lambda n: 0.15 * n * (1 - n / 16)
lam = lambda n: rec(n) + 0.6 - 0.03 * n
for f, col, dash, best in ((rec, BLUE, None, 8), (lam, RED, "7 4", 6.4)):
    fig.path([(X(i / 5), Y(f(i / 5))) for i in range(81)], col, 2.3, dash)
    fig.circle(X(best), Y(f(best)), 4.5, fill=col, stroke=col)
fig.text(X(8), Y(0.3), "daughters recruited", size=13, color=BLUE)
fig.text(X(8.4), Y(1.07), "plus the mother's survival", size=13, color=RED)
X, Y = axes(400, 240, "How large an offspring?", "surviving offspring per brood", "investment per offspring m", 14, (0, 2, 4, 8, 12), 15, (0, 5, 10, 15))
f = lambda m: 100 / m * (1 - 2 / m)
fig.path([(X(2 + i * 0.15), Y(f(2 + i * 0.15))) for i in range(81)], GREEN, 2.3)
fig.line(X(4), 280, X(4), Y(12.5), INK, 1.3, "4 4")
fig.circle(X(4), Y(12.5), 4.5, fill=GREEN, stroke=GREEN)
fig.text(X(4), Y(13.3), "best: m = 4", size=13, color=GREEN)
fig.save(__file__)
