"""Left: transmitted fraction 10^(-A) through four equal slabs that each pass 60% of the light.
Right: measured against true absorbance for an ideal instrument, for 1% stray light, and for two wavelengths of
equal power whose absorption coefficients are 1.6 and 0.4 times their mean.

Used by content/analytical-chemistry/spectroscopic-analysis/beer-lambert-law.md
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

fig = Svg(660, 330)


def axes(x0, y0, w, h, xm, ym, xt, yt, xl, yl, title):
    def f(x, y):
        return x0 + w * x / xm, y0 - h * y / ym
    fig.line(x0, y0, x0 + w, y0)
    fig.line(x0, y0, x0, y0 - h)
    for t in xt:
        a = f(t, 0)[0]
        fig.line(a, y0, a, y0 + 5)
        fig.text(a, y0 + 20, str(t), 13)
    for t in yt:
        b = f(0, t)[1]
        fig.line(x0 - 5, b, x0, b)
        fig.text(x0 - 8, b + 5, str(t), 13, anchor="end")
    fig.text(x0 + w / 2, y0 + 40, xl, 13)
    fig.raw(f'<text transform="translate({x0 - 38} {y0 - h / 2}) rotate(-90)" font-size="13" '
            f'text-anchor="middle" fill="{INK}">{yl}</text>')
    fig.text(x0 + w / 2, 22, title, 15, weight="bold")
    return f


p = axes(55, 275, 260, 230, 4, 1, range(5), (0, 0.2, 0.4, 0.6, 0.8, 1),
         "number of slabs crossed", "transmitted fraction T", "Equal slabs, equal fractions")
for k in range(4):
    a, b = p(k, 1), p(k + 1, 0)
    fig.rect(a[0], a[1], b[0] - a[0], b[1] - a[1], fill="#efe6d2" if k % 2 else "#f7f1e2", stroke="none")
fig.path([p(i / 20, 0.6 ** (i / 20)) for i in range(81)], BLUE, 2.6)
for k in range(5):
    x, y = p(k, 0.6 ** k)
    fig.circle(x, y, 4, fill=BLUE, stroke=BLUE)
    if k:
        fig.text(x - (4 if k < 4 else 6), y - 14, f"{0.6 ** k:.3g}", 13, BLUE, "start" if k < 4 else "end")
        fig.text(p(k - 0.5, 0)[0], p(0, 0.93)[1], "× 0.6", 13)
fig.line(*p(0, 0), *p(4, 0))

q = axes(395, 275, 240, 230, 3, 3, (0, 1, 2, 3), (0, 1, 2, 3),
         "true absorbance (mean ε × ℓ × c)", "measured absorbance", "Two instrumental deviations")
fig.path([q(0, 0), q(3, 3)], INK, 1.8, "3 4")
fig.path([q(i / 25, -log10((10 ** (-i / 25) + 0.01) / 1.01)) for i in range(76)], RED, 2.6)
fig.path([q(i / 25, -log10((10 ** (-0.064 * i) + 10 ** (-0.016 * i)) / 2)) for i in range(76)], OCHRE, 2.4, "9 4")
fig.text(*q(1.95, 2.45), "ideal", 13, INK, "end")
fig.text(*q(2.98, 2.04), "1% stray", 13, RED, "end")
fig.text(*q(2.98, 0.85), "two wavelengths", 13, OCHRE, "end")
fig.save(__file__)
