"""A model of fibrosis: collagen made and removed, with production that rises as matrix accumulates.

Model: dC/dt = p(C) - C, p(C) = 0.95 + 4.3 C^4/(3^4 + C^4), plus 1 while the injury lasts. Illustrative.
Used by content/pathology/inflammation-and-repair/pathological-fibrosis.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/inflammation-and-repair/fibrosis-threshold.py
"""
from math import atan2, cos, sin
from pathlib import Path

W, H = 690, 380
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="middle", c=INK):
    text(x, y, s, anchor, c, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8, extra=""):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w, "none", extra)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def box(x, y, w, h, lines, c=INK, fill="white", dash=False):
    """Rounded box with centred lines of text."""
    d = ' stroke-dasharray="5 3"' if dash else ""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{c}" stroke-width="1.6"{d}/>')
    y0 = y + h // 2 + 4 - 15 * (len(lines) - 1) // 2
    for i, s in enumerate(lines):
        text(x + w // 2, y0 + 15 * i, s, "middle")


A0, B, K = 0.95, 4.3, 3.0  # basal production, extra production from myofibroblasts, half-activation
INJ = 1.0  # extra production while the injury lasts


def prod(c):
    return A0 + B * c**4 / (K**4 + c**4)


def root(lo, hi):
    f = lambda c: prod(c) - c
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(lo) * f(m) > 0 else (lo, m)
    return lo


R = [root(0.5, 1.5), root(2, 3.5), root(4, 6)]  # healthy, threshold, fibrotic
# --- left: production and removal
X0, Y0, S = 50, 330, 44
path(f"M{X0} {Y0 - 6 * S}V{Y0}H{X0 + 6 * S + 6}")
for v in range(0, 7):
    path(f"M{X0 + S * v} {Y0}v5")
    text(X0 + S * v, Y0 + 19, str(v), "middle")
    if v:
        path(f"M{X0} {Y0 - S * v}h-5")
        text(X0 - 9, Y0 - S * v + 4, str(v), "end")
title(X0 - 30, 22, "Making and removing collagen", "start")
text(X0 - 30, 42, "rate (1 = normal)")
text(X0 + 3 * S, Y0 + 38, "collagen in the tissue (1 = normal)", "middle")
path(f"M{X0} {Y0}L{X0 + 6 * S} {Y0 - 6 * S}", BLUE, 2.4, "none", ' stroke-dasharray="8 4"')
P = "L".join(f"{round(X0 + S * i / 8)} {round(Y0 - S * prod(i / 8))}" for i in range(0, 49, 2))
path("M" + P, RED, 2.8)
text(X0 + 62, 100, "removal", "start", BLUE)
text(X0 + 62, 115, "(dashed)", "start", BLUE)
path(f"M{X0 + 122} 104L{X0 + 210} 114", BLUE, 1)
text(X0 + 150, 262, "production", "start", RED)
text(X0 + 150, 277, "(solid)", "start", RED)
for c, full in zip(R, (1, 0, 1)):
    o.append(f'<circle cx="{round(X0 + S * c)}" cy="{round(Y0 - S * c)}" r="6" fill="{INK if full else "white"}" stroke="{INK}" stroke-width="2"/>')
text(X0 + 56, 309, "healthy", "start")
text(X0 + 10, 206, "threshold", "start")
path(f"M{X0 + 72} 202L{round(X0 + S * R[1]) - 8} 206", INK, 1)
text(X0 + 220, 152, "fibrosis", "start")
# --- right: two injuries
XT, YT, ST, SX = 390, 330, 44, 27
path(f"M{XT} {YT - 6 * ST}V{YT}H{XT + 10 * SX + 6}")
for v in range(0, 11, 2):
    path(f"M{XT + SX * v} {YT}v5")
    text(XT + SX * v, YT + 19, str(v), "middle")
for v in range(1, 7):
    path(f"M{XT} {YT - ST * v}h-5")
    text(XT - 9, YT - ST * v + 4, str(v), "end")
title(XT - 20, 22, "Short and long injury", "start")
text(XT - 20, 42, "collagen (1 = normal)")
text(XT + 5 * SX, YT + 38, "time (mean lifetimes of collagen)", "middle")


def run(stop):
    c, dt, out = R[0], 0.005, []
    for i in range(2001):
        if i % 50 == 0:
            out.append(c)
        c += dt * (prod(c) + (INJ if i * dt < stop else 0) - c)
    return out


SHORT, LONG = 1.5, 4
a, b = run(SHORT), run(LONG)
yth = round(YT - ST * R[1])
path(f"M{XT} {yth}h{10 * SX}", INK, 1.2, "none", ' stroke-dasharray="2 4"')
text(XT + 10 * SX, yth - 6, "threshold", "end")
for ser, c, d in ((a, GREEN, ' stroke-dasharray="8 4"'), (b, RED, "")):
    path("M" + "L".join(f"{round(XT + SX * i / 4)} {round(YT - ST * v)}" for i, v in enumerate(ser)), c, 2.8, "none", d)
for stop, y, c, s in ((SHORT, 64, GREEN, f"injury lasts {SHORT}"), (LONG, 86, RED, f"injury lasts {LONG}")):
    path(f"M{XT} {y}h{round(SX * stop)}", c, 6)
    text(XT + round(SX * stop) + 8, y + 4, s, "start", c)
text(XT + 262, 142, "goes on by itself", "end", RED)
text(XT + 262, 312, "falls back (dashed)", "end", GREEN)
print("fixed points", [round(r, 2) for r in R], "short peak", max(a), "at end", a[-1], "long at 4", b[16], "end", b[-1])

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
