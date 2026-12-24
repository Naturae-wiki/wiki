"""Funnel plot of 50 simulated trials of a useless treatment (true risk ratio 1).

Left: all trials. Right: small trials (standard error above 0.15) with a risk ratio above 0.9
have not been published. The pooled result is the fixed-effect mean.
Used by content/epidemiology-and-public-health/study-designs/systematic-reviews-and-meta-analysis.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/study-designs/funnel-plot-publication-bias.py
"""
from math import exp, log, sqrt
from pathlib import Path
from random import Random

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
rnd = Random(7)
trials = []
for i in range(50):
    se = .1 + .4 * (i / 49) ** .8
    trials.append((rnd.gauss(0, se), se))
hidden = [s > .15 and m > log(.9) for m, s in trials]


def pooled(ts):
    w = [1 / s ** 2 for _, s in ts]
    m = sum(a * t[0] for a, t in zip(w, ts)) / sum(w)
    s = 1 / sqrt(sum(w))
    return m, exp(m), exp(m - 1.96 * s), exp(m + 1.96 * s)


sets = [trials, [t for t, h in zip(trials, hidden) if not h]]
W, H = 680, 340
Y = lambda s: round(50 + 220 * s / .5)
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{c}"{extra}>{s}</text>')


for j, ts in enumerate(sets):
    x0 = 70 + 320 * j
    X = lambda m: round(x0 + 130 + 118 * m / log(3.2))
    m, r, lo, hi = pooled(ts)
    print(len(ts), r, lo, hi)
    text(x0 + 130, 20, ("All 50 trials" if j == 0 else f"The {len(ts)} published trials"), "middle", extra=' font-weight="bold"')
    text(x0 + 130, 38, f"pooled {r:.2f} ({lo:.2f} to {hi:.2f})", "middle", RED)
    o.append(f'<path d="M{x0} {Y(0)}H{x0 + 260}V{Y(.52)}H{x0}Z" fill="none" stroke="{INK}"/>')
    e = 1.96 * .5
    o.append(f'<path d="M{X(-e)} {Y(.5)}L{X(0)} {Y(0)}L{X(e)} {Y(.5)}" fill="none" stroke="#8a8378" stroke-dasharray="3 3"/>')
    o.append(f'<path d="M{X(0)} {Y(0)}V{Y(.52)}" stroke="{INK}"/>')
    o.append(f'<path d="M{X(m)} {Y(0)}V{Y(.52)}" stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"/>')
    for t, h in zip(trials, hidden):
        if j == 0 or not h:
            fill = "none" if h else BLUE
            o.append(f'<circle cx="{X(t[0])}" cy="{Y(t[1])}" r="4" fill="{fill}" stroke="{BLUE}"/>')
    for t in (1/3, .5, 1, 2, 3):
        o.append(f'<path d="M{X(log(t))} {Y(.52)}v5" stroke="{INK}"/>')
        text(X(log(t)), Y(.52) + 19, "⅓" if t < .4 else ("½" if t == .5 else t), "middle")
    text(x0 + 130, 318, "risk ratio", "middle")
    if j == 0:
        for s in (0, .1, .2, .3, .4, .5):
            text(x0 - 6, Y(s) + 4, s, "end")
text(20, 165, "standard error (small trials at the bottom)", "middle", extra=' transform="rotate(-90 20 165)"')
text(70, 336, "Open circles: small trials without a favourable result, never published.")
o.append("</svg>")
print(sum(hidden), max(abs(t[0]) for t in trials))
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
