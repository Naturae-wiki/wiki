"""What a trial of a given size can show: power for a benefit, and the chance of meeting a rare harm.

Used by content/pharmacology/drug-development-and-safety/drug-trial-phases.md.
Power: two arms of n, normal approximation, two-sided 5 % level. Harm: 1 - (1 - r)^n among n people on the drug.
Writes a small hand-built SVG next to this script.
Run: python figures/pharmacology/drug-development-and-safety/trial-size-power.py
"""
from math import atan2, cos, log10, sin, sqrt
from statistics import NormalDist
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 470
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


Z = NormalDist()
X = lambda n: 70 + 145 * (log10(n) - 1)
Y = lambda p: 390 - 260 * p


def power(p0, p1, n):
    d = abs(p0 - p1) / sqrt((p0 * (1 - p0) + p1 * (1 - p1)) / n)
    return Z.cdf(d - Z.inv_cdf(0.975)) + Z.cdf(-d - Z.inv_cdf(0.975))


def curve(f, c, extra=""):
    pts = [10 ** (1 + 0.1 * k) for k in range(41)]
    path("M" + "L".join(f"{round(X(n))} {round(Y(f(n)))}" for n in pts), c, 2.4, "none", extra)


title(20, 24, "What n people on the drug can reveal")
for lo, hi, y, s in ((20, 100, 40, "phase 1"), (100, 300, 40, "phase 2"), (300, 3000, 40, "phase 3")):
    rect(X(lo), y, X(hi) - X(lo), 24, "#e8eef3")
    text((X(lo) + X(hi)) / 2, y + 16, s, "middle")
rect(X(3000), 40, X(1e5) - X(3000), 24, "#f3ead9", INK, 1.5, 0, DASH)
text((X(3000) + X(1e5)) / 2, 56, "use after approval (phase 4)", "middle")
text(20, 82, "typical numbers of participants, all arms together")
text(20, 116, "probability")
for p in (0, 0.2, 0.4, 0.6, 0.8, 1):
    path(f"M70 {round(Y(p))}H{round(X(1e5))}", "#d9d3c7", 1)
    text(62, Y(p) + 4, f"{p:.1f}", "end")
path(f"M70 {round(Y(1))}V390H{round(X(1e5))}")
for e, s in enumerate(("10", "100", "1000", "10 000", "100 000"), 1):
    path(f"M{round(X(10**e))} 390v6")
    text(X(10**e), 410, s, "middle")
text(360, 430, "people receiving the drug, n (logarithmic; the comparison arm is as large)", "middle")
curve(lambda n: power(0.20, 0.10, n), BLUE, DASH)
curve(lambda n: power(0.20, 0.15, n), BLUE)
curve(lambda n: 1 - (1 - 1e-3) ** n, RED)
curve(lambda n: 1 - (1 - 1e-4) ** n, RED, DASH)
path(f"M{round(X(903))} {round(Y(0.8))}V390", INK, 1, "none", " stroke-dasharray=\"2 3\"")
circle(X(903), Y(0.8), 5, BLUE)
text(X(903) + 5, 384, "903", "start", INK, B)
for x, s, c, e in ((30, "benefit 20 to 15 %", BLUE, ""), (190, "benefit 20 to 10 %", BLUE, DASH), (350, "harm 1 in 1000", RED, ""),
                   (490, "harm 1 in 10 000", RED, DASH)):
    path(f"M{x} 448h28", c, 2.4, "none", e)
    text(x + 33, 452, s)
save()
