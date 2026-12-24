"""Two granulomas in section, two kinds of giant cell, and the oxygen pressure computed inside a nodule without vessels.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/inflammation-and-repair/granuloma-types.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 422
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


def box(x, y, w, h, lines, c=INK, fill="white"):
    """Rounded box with centred lines of text."""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{c}" stroke-width="1.6"/>')
    y0 = y + h // 2 + 4 - 15 * (len(lines) - 1) // 2
    for i, s in enumerate(lines):
        text(x + w // 2, y0 + 15 * i, s, "middle")


PALE = "#f3ead9"


def ring(cx, cy, r, n, s, c):
    o.append(f'<g fill="{c}">')
    for k in range(n):
        a = 6.283 * k / n
        x, y = cx + round(r * cos(a)), cy + round(r * sin(a))
        o.append(f'<circle cx="{x}" cy="{y}" r="{s}"/>')
    o.append("</g>")


def epithelioid(cx, cy, r, n):
    o.append(f'<g fill="#dfe8f0" stroke="{BLUE}">')
    for k in range(n):
        a = 6.283 * k / n
        x, y = cx + round(r * cos(a)), cy + round(r * sin(a))
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="11" ry="6" transform="rotate({round(a * 57.3) + 90} {x} {y})"/>')
    o.append("</g>")


def giant(cx, cy, r, pts):
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ecdcd9" stroke="{RED}" stroke-width="1.5"/>')
    path("".join(f"M{cx + x} {cy + y}h0" for x, y in pts), INK, 6, "none", ' stroke-linecap="round"')


def horseshoe(r, n):
    return [(round(r * cos(2.2 + 4.9 * k / (n - 1))), round(r * sin(2.2 + 4.9 * k / (n - 1)))) for k in range(n)]


title(110, 18, "With caseous centre")
title(570, 18, "Without necrosis")
for cx in (110, 570):
    o.append(f'<circle cx="{cx}" cy="124" r="92" fill="white" stroke="{OCHRE}" stroke-width="3"/>')
    ring(cx, 124, 82, 34, 4, INK)
    epithelioid(cx, 124, 65, 17)
o.append(f'<circle cx="110" cy="124" r="42" fill="{PALE}" stroke="{OCHRE}"/>')
deb = [(110 + round(7 * (k + 1) ** 0.5 * cos(2.4 * k)), 124 + round(7 * (k + 1) ** 0.5 * sin(2.4 * k))) for k in range(30)]
path("".join(f"M{x} {y}h0" for x, y in deb), INK, 2, "none", ' stroke-linecap="round"')
epithelioid(570, 124, 43, 11)
epithelioid(570, 124, 22, 5)
giant(150, 76, 14, horseshoe(10, 9))
giant(546, 112, 14, horseshoe(10, 9))
for y, s, xl, xr in ((52, "collagen and fibroblasts", 167, 513), (82, "lymphocytes (dots)", 180, 500),
                     (112, "epithelioid macrophages", 174, 506), (142, "Langhans giant cell", 158, 552)):
    text(340, y, s, "middle")
    w = round(len(s) * 3.5) + 6
    yl = {52: 52, 82: 82, 112: 122, 142: 88}[y]
    yr = {52: 52, 82: 84, 112: 122, 142: 126}[y]
    path(f"M{340 - w} {y - 4}L{xl} {yl}M{340 + w} {y - 4}L{xr} {yr}", INK, 1)
text(340, 172, "caseous debris", "middle")
path("M288 168L130 136", INK, 1)
path("M12 230H668", INK, 1, "none", ' stroke-dasharray="4 4"')

title(12, 252, "Giant cells", "start")
giant(70, 318, 40, horseshoe(31, 14))
giant(210, 318, 48, [(round(7.6 * k ** 0.5 * cos(2.4 * k)), round(7.6 * k ** 0.5 * sin(2.4 * k))) for k in range(1, 34)])
path("M196 282l34 66", INK, 4)
text(70, 386, "Langhans type:", "middle")
text(70, 402, "nuclei in a horseshoe", "middle")
text(210, 386, "foreign body type:", "middle")
text(210, 402, "nuclei scattered", "middle")

# oxygen: P0 at the surface, consumption Q, D and solubility as in the page
D, Q, C0, P0 = 2e-9, 0.02, 0.052, 40.0


def profile(R):
    """Pressure (mmHg) at r in micrometres; r0 is the radius of the core without oxygen."""
    R *= 1e-6
    k = Q / (6 * D)

    def top(r0):
        return k * (R * R - r0 * r0) + 2 * k * r0 ** 3 * (1 / R - 1 / r0) if r0 else k * R * R
    lo, hi = 0.0, R
    if top(0) > C0:
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if top(mid) > C0 else (lo, mid)
    r0 = lo

    def P(r):
        r *= 1e-6
        if r <= r0:
            return 0.0 if r0 else P0 * (C0 - k * R * R) / C0
        c = C0 - k * (R * R - r * r) + (2 * k * r0 ** 3 * (1 / r - 1 / R) if r0 else 0)
        return P0 * c / C0
    return P, r0 * 1e6


title(330, 252, "Oxygen in a nodule without vessels", "start")
X, Y = (lambda r: round(380 + 1.2 * r)), (lambda p: round(378 - 2.4 * p))
path(f"M{X(0)} {Y(42)}V{Y(0)}H{X(215)}", INK, 1.2)
for p in (0, 20, 40):
    text(X(0) - 6, Y(p) + 4, p, "end")
for r in (0, 100, 200):
    text(X(r), Y(0) + 16, r, "middle")
text(500, 410, "distance from the centre, µm", "middle")
text(380, 270, "oxygen pressure, mmHg", "middle")
for R, c, dash in ((100, BLUE, ""), (200, RED, ' stroke-dasharray="7 4"')):
    P, r0 = profile(R)
    print(R, "centre", round(P(0), 1), "core radius", round(r0))
    path("M" + "L".join(f"{X(r)} {Y(P(r))}" for r in range(0, R + 1, 10)), c, 2.2, "none", dash)
text(390, 330, "radius 100 µm", "start", BLUE)
text(566, 352, "radius 200 µm:", "start", RED)
text(566, 368, "core without O₂", "start", RED)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
