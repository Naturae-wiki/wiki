"""An invented cohort with losses to follow-up, and what the lost people could do to the risk ratio.

Top: 2000 exposed and 4000 unexposed people after ten years, drawn to scale. Bottom: the risk ratio under
four assumptions about the people who were lost.

Used by content/epidemiology-and-public-health/study-designs/cohort-studies.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/study-designs/cohort-losses.py
"""
from math import log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 420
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


N1, A, L1 = 2000, 120, 200     # exposed: people, observed cases, lost
N0, C, L0 = 4000, 90, 300      # unexposed

title(20, 24, "After ten years (bars to scale)")
X0, K = 150, 0.09
for y, name, n, k, lost, col in ((44, "exposed", N1, A, L1, RED), (110, "unexposed", N0, C, L0, BLUE)):
    text(20, y + 14, name, c=col, extra=' font-weight="bold"')
    text(20, y + 30, f"{n} at the start")
    free, x = n - k - lost, X0
    for m, fill in ((free, "white"), (lost, "url(#h)"), (k, col)):
        rect(x, y, m * K, 34, fill, col)
        x += m * K
    text(X0 + free * K / 2, y + 21, f"{free} free of disease", "middle")
    text(x + 8, y + 14, f"{lost} lost (hatched)")
    text(x + 8, y + 30, f"{k} cases (solid)")
o.insert(1, '<pattern id="h" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<path d="M0 0V5" stroke="{INK}" stroke-width="2"/></pattern>')

title(20, 188, "Risk ratio, by what is assumed about the lost")
rows = (("all lost exposed people became cases,", "no lost unexposed person did", (A + L1) / N1 / (C / N0)),
        ("the lost had the same risk as those kept", "(losses left out)", A / (N1 - L1) / (C / (N0 - L0))),
        ("none of the lost became a case", "", A / N1 / (C / N0)),
        ("all lost unexposed people became cases,", "no lost exposed person did", A / N1 / ((C + L0) / N0)))


def px(v):
    return 330 + round(300 * log(v / 0.5) / log(20))


for v in (0.5, 1, 2, 5, 10):
    path(f"M{px(v)} 200V372", INK, 1.6 if v == 1 else 0.5, extra="" if v == 1 else ' stroke-dasharray="3 3"')
    text(px(v), 388, f"{v}", "middle")
text(480, 406, "risk ratio (logarithmic scale); 1 = no association", "middle")
y = 222
for a, b, rr in rows:
    text(20, y if b else y + 7, a)
    if b:
        text(20, y + 15, b)
    c = BLUE if rr < 1 else RED
    path(f"M{px(1)} {y + 4}H{px(rr)}", c, 3)
    circle(px(rr), y + 4, 5, c, c)
    text(px(rr), y - 6, f"{rr:.2f}", "middle", extra=' font-weight="bold"')
    y += 42

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
