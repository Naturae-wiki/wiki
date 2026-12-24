"""Why the same ten extra cases show up for a rare event and not for a common one, and what reporting does to the PRR.

Used by content/pharmacology/drug-development-and-safety/pharmacovigilance.md. All numbers invented.
Top: Poisson standard deviation around the expected number. Bottom: PRR when true ratio is 10.
Writes a small hand-built SVG next to this script.
Run: python figures/pharmacology/drug-development-and-safety/signal-and-background.py
"""
from math import atan2, cos, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 540
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">',
     f'<rect width="{W}" height="{H}" fill="white"/>']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{round(x)}" y="{round(y)}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="start", c=INK):
    text(x, y, s, anchor, c, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def rect(x, y, w, h, fill="white", c=INK, sw=1.5, rx=0, extra=""):
    o.append(f'<rect x="{round(x)}" y="{round(y)}" width="{round(w)}" height="{round(h)}" rx="{rx}" fill="{fill}" '
             f'stroke="{c}" stroke-width="{sw}"{extra}/>')


def circle(x, y, r, fill="white", c=INK, w=1.5):
    o.append(f'<circle cx="{round(x)}" cy="{round(y)}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8, extra=""):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w, "none", extra)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


DASH = ' stroke-dasharray="7 4"'
B = ' font-weight="bold"'


def save():
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


title(20, 24, "The same 10 extra cases among 100 000 users in a year")
for x0, head, e, hi in ((20, "Rare event: 1 expected", 1, 16), (360, "Common event: 500 expected", 500, 600)):
    lo = 0 if e == 1 else 400
    X = lambda v: x0 + 10 + 270 * (v - lo) / (hi - lo)
    title(x0, 50, head)
    sd = sqrt(e)
    a, b_ = max(lo, e - 2 * sd), e + 2 * sd
    rect(X(a), 86, X(b_) - X(a), 40, "#e8eef3", BLUE, 1.2)
    path(f"M{round(X(e))} 80V126", BLUE, 2.4)
    path(f"M{round(X(e + 10))} 80V126", RED, 2.4, "none", DASH)
    circle(X(e + 10), 80, 5, RED)
    text(X(e + 10) + 9, 78, f"{e + 10} observed", "start", RED, B)
    path(f"M{round(X(lo))} 126H{round(X(hi))}")
    for v in ((0, 5, 10, 15) if e == 1 else (400, 450, 500, 550, 600)):
        path(f"M{round(X(v))} 126v5")
        text(X(v), 144, str(v), "middle")
    text(x0 + 145, 162, "cases", "middle")
    text(x0 + 10, 184, "far outside chance: noticed" if e == 1 else "inside chance: invisible in the count", "start", RED if e == 1 else BLUE, B)
text(20, 206, "Blue line: expected without the drug. Pale box: two standard deviations (Poisson) either side.")
path("M20 220H660", INK, 1)
title(20, 244, "Reports only: the ratio depends on who writes them (true ratio 10)")
rows = ("9 of 10 cases unreported, all events alike", "news story: this pair reported 3 times as often",
        "the drug also doubles all other reports")


def prr(k_rep, k_pair, k_other):
    ay, ao = 10 * 1 * k_rep * k_pair, 1000 * k_rep * k_other
    return (ay / (ay + ao)) / (1 / 1001)


vals = (prr(0.1, 1, 1), prr(1, 3, 1), prr(1, 1, 2))
for i, (s, v) in enumerate(zip(rows, vals)):
    y = 262 + 42 * i
    text(20, y + 12, s)
    rect(330, y, 9.5 * v, 18, (GREEN, OCHRE, OCHRE)[i], INK, 1.2)
    text(334 + 9.5 * v, y + 14, f"PRR {v:.0f}", "start", INK, B)
path("M425 256V376", RED, 1.8, "none", DASH)
text(425, 392, "true ratio", "middle", RED)
path("M20 404H660", INK, 1)
title(20, 428, "From report to decision")
st = (("Reports", "one suspicion", "at a time"), ("Signal", "more than", "expected?"), ("Validation", "new? sound", "cases?"),
      ("Study", "risk, with a", "denominator"), ("Action", "warn, restrict,", "withdraw"))
for i, (t, a, b_) in enumerate(st):
    x = 20 + 132 * i
    rect(x, 440, 112, 66, "#f3ead9" if i == 4 else "#e8eef3", INK, 1.5, 8)
    title(x + 56, 460, t, "middle")
    text(x + 56, 478, a, "middle")
    text(x + 56, 494, b_, "middle")
    if i < 4:
        arrow(x + 112, 473, x + 130, 473)
path("M604 506V526H76V514", RED, 1.6, "none", DASH)
arrow(76, 520, 76, 508, RED)
save()
