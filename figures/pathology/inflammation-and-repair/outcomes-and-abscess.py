"""Questions that decide how acute inflammation ends, and a section through an abscess.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/inflammation-and-repair/outcomes-and-abscess.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 476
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
title(12, 18, "What decides the outcome", "start")
box(12, 34, 118, 46, ["acute", "inflammation"], INK, PALE)
qs = [("Is the cause", "removed?"), ("Is pus walled off?", ""), ("Framework intact,", "cells can regrow?")]
box(180, 34, 138, 46, ["Is the cause", "removed?"], BLUE)
arrow(130, 57, 178, 57)
box(404, 34, 150, 46, ["Tissue framework", "intact, cells regrow?"], BLUE)
arrow(318, 57, 402, 57)
text(360, 50, "yes", "middle")
box(376, 122, 92, 40, ["resolution"], GREEN, "#eaf0e4")
box(490, 122, 92, 40, ["scar"], OCHRE, PALE)
arrow(430, 80, 422, 120)
text(416, 104, "yes", "end")
arrow(528, 80, 536, 120)
text(542, 104, "no")
box(180, 122, 138, 46, ["Pus walled off", "in one place?"], BLUE)
arrow(249, 80, 249, 120)
text(257, 104, "no")
box(12, 200, 118, 46, ["chronic", "inflammation"], RED, "#ecdcd9")
box(190, 200, 118, 46, ["abscess"], RED, "#ecdcd9")
arrow(180, 158, 100, 198)
text(116, 172, "no")
arrow(249, 168, 249, 198)
text(257, 187, "yes")
path("M308 234H536V166", INK, 1.5, "none", ' stroke-dasharray="5 4"')
path("M536 164l-4 9h8z", INK, 1, INK)
text(420, 228, "once emptied, it heals", "middle")
path("M12 262H668", INK, 1, "none", ' stroke-dasharray="4 4"')
title(12, 284, "Section through an abscess", "start")
cx, cy = 180, 380
for r, f, c, w in ((88, "#ecdcd9", RED, 1), (72, PALE, OCHRE, 5), (54, "#f7f3c9", INK, 1), (20, "#dfe8d6", GREEN, 1)):
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}" stroke="{c}" stroke-width="{w}"/>')
for k in range(5):
    a = 1.256 * k
    o.append(f'<circle cx="{cx + round(10 * cos(a))}" cy="{cy + round(10 * sin(a))}" r="3" fill="{GREEN}"/>')
for k in range(16):
    a = 6.283 * k / 16
    r = 32 + 12 * (k % 2)
    x, y = cx + round(r * cos(a)), cy + round(r * sin(a))
    path(f"M{x - 3} {y - 3}l6 6m0 -6l-6 6", BLUE, 1.5)
for k in range(18):
    a = 6.283 * k / 18
    o.append(f'<circle cx="{cx + round(63 * cos(a))}" cy="{cy + round(63 * sin(a))}" r="4" fill="{BLUE}"/>')
for k in range(9):
    a = 6.283 * k / 9 + 0.2
    o.append(f'<circle cx="{cx + round(81 * cos(a))}" cy="{cy + round(81 * sin(a))}" r="4" fill="white" stroke="{RED}" stroke-width="2"/>')
for y, dx, dy, s, t in ((312, 80, -33, "inflamed tissue with wide vessels", "red rings"),
                        (346, 70, -22, "capsule: fibrin first, then collagen", "thick line"),
                        (380, 63, 0, "living neutrophils", "blue dots"),
                        (414, 42, 18, "pus: dead neutrophils and debris", "crosses"),
                        (448, 12, 10, "bacteria, in very little oxygen", "green dots")):
    path(f"M{cx + dx} {cy + dy}L330 {y - 4}", INK, 1)
    text(336, y, f"{s} ({t})")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
