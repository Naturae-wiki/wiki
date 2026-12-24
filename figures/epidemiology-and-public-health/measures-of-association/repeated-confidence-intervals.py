"""Twenty simulated studies of the same true risk ratio, each with its 95 % confidence interval.

Every study draws 100 exposed and 100 unexposed people at random (true risks 0.30 and 0.15). The seed is fixed
in advance. The coverage of the interval is summed exactly over all possible results.

Used by content/epidemiology-and-public-health/measures-of-association/random-error-and-confidence-intervals.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/measures-of-association/repeated-confidence-intervals.py
"""
from math import exp, log, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 452
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{round(x)}" y="{round(y)}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="start"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def rect(x, y, w, h, fill="white", c=INK, sw=1.5, extra=""):
    o.append(f'<rect x="{round(x)}" y="{round(y)}" width="{round(w)}" height="{round(h)}" fill="{fill}" stroke="{c}" '
             f'stroke-width="{sw}"{extra}/>')


def circle(x, y, r, fill="white", c=INK, w=1.5):
    o.append(f'<circle cx="{round(x)}" cy="{round(y)}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')


import random
from math import comb

N, R1, R0, TRUE = 100, 0.30, 0.15, 2.0


def interval(a, c, n=N):
    """Risk ratio and its 95 % limits on the logarithmic scale."""
    rr, se = a / c, sqrt(1 / a - 1 / n + 1 / c - 1 / n)
    return rr, rr * exp(-1.96 * se), rr * exp(1.96 * se)


def pmf(k, p):
    return comb(N, k) * p**k * (1 - p)**(N - k)


coverage = sum(pmf(a, R1) * pmf(c, R0) for a in range(1, N + 1) for c in range(1, N + 1)
               if interval(a, c)[1] <= TRUE <= interval(a, c)[2])
print(f"exact coverage {100 * coverage:.1f} %")

random.seed(1)
studies = []
for _ in range(20):
    a, c = (sum(random.random() < p for _ in range(N)) for p in (R1, R0))
    studies.append(interval(a, c))
print("missed:", sum(not lo <= TRUE <= hi for _, lo, hi in studies), " include 1:", sum(lo <= 1 <= hi for _, lo, hi in studies))


def px(v):
    return 90 + round(430 * log(v / 0.5) / log(20))


title(20, 24, "Twenty studies of one population: estimate and 95 % confidence interval")
for v in (0.5, 1, 2, 5, 10):
    if v != 2:
        path(f"M{px(v)} 58V404", INK, 1.5 if v == 1 else 0.5, extra="" if v == 1 else ' stroke-dasharray="3 3"')
    text(px(v), 420, f"{v}", "middle")
path(f"M{px(2)} 58V404", GREEN, 2.5)
text(px(2), 50, "true value 2", "middle", GREEN, ' font-weight="bold"')
text(px(1) - 6, 50, "no association", "end")
text(305, 440, "risk ratio (logarithmic scale)", "middle")
for i, (rr, lo, hi) in enumerate(studies):
    y = 70 + 17 * i
    hit = lo <= TRUE <= hi
    c = BLUE if hit else RED
    text(60, y + 4, i + 1, "end")
    path(f"M{px(lo)} {y}H{px(hi)}M{px(lo)} {y - 4}V{y + 4}M{px(hi)} {y - 4}V{y + 4}", c, 1.5 if hit else 3)
    if hit:
        circle(px(rr), y, 4, c, c)
    else:
        rect(px(rr) - 5, y - 5, 10, 10, "white", c, 2.5)
        text(px(10) + 40, y + 4, "misses 2", c=c, extra=' font-weight="bold"')

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
