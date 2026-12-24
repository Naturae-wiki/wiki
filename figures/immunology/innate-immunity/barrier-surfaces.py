"""Three body surfaces as barriers: skin, airway and intestine, in schematic section.

Used by content/immunology/innate-immunity/barrier-defences.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/innate-immunity/barrier-surfaces.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 430
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}">']


def text(x, y, s, extra=""):
    o.append(f'<text x="{x}" y="{y}" {extra}>{s}</text>')


def path(d, c=INK, w=1.2, f="none", extra=""):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" {extra}/>')


def rect(x, y, w, h, f="white", c=INK, op=1, rx=0):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" fill-opacity="{op}" stroke="{c}"/>')


def microbes(pts, c=RED):
    for x, y in pts:
        o.append(f'<rect x="{x}" y="{y}" width="13" height="6" rx="3" fill="{c}"/>')


def friends(pts):
    for x, y in pts:
        o.append(f'<circle cx="{x}" cy="{y}" r="3.5" fill="{GREEN}"/>')


COLS = (15, 245, 475)
for x, t, s in zip(COLS, ("Skin", "Airway", "Intestine"),
                   ("dry, tough, shed", "mucus moved by cilia", "mucus, peptides, fast renewal")):
    text(x + 105, 18, t, 'text-anchor="middle" font-weight="bold" font-size="14"')
    text(x + 105, 34, s, 'text-anchor="middle" font-style="italic"')

BASE = 290  # basement membrane level
# --- skin: stratified epithelium with a dead cornified layer
x = COLS[0]
for i in range(4):
    for j in range(5):
        rect(x + 42 * j, 122 + 9 * i, 42, 9, OCHRE, INK, 0.35)
for i, (h, n) in enumerate(((22, 5), (26, 6), (40, 9), (44, 12))):
    y = 158 + sum((22, 26, 40, 44)[:i])
    w = 210 / n
    for j in range(n):
        rect(round(x + w * j), y, round(x + w * (j + 1)) - round(x + w * j), h, "white", INK, 1, 5)
        o.append(f'<ellipse cx="{round(x + w * (j + .5))}" cy="{y + h // 2}" rx="4" ry="3" fill="{BLUE}"/>')
path(f"M{x + 150} 117q12 -9 34 -12M{x + 40} 118q-10 -8 -26 -9", OCHRE, 4)
friends([(x + 60, 114), (x + 72, 115), (x + 100, 114), (x + 112, 115), (x + 124, 114)])
microbes([(x + 78, 92), (x + 28, 88)])

# --- airway: ciliated columnar cells with a goblet cell
x = COLS[1]
rect(x, 92, 210, 30, BLUE, BLUE, 0.18)
for j in range(6):
    cx = x + 35 * j
    rect(cx, 158, 35, 132, "white", INK, 1, 3)
    o.append(f'<ellipse cx="{cx + 17}" cy="255" rx="7" ry="10" fill="{BLUE}"/>')
    if j == 3:
        path(f"M{cx + 5} 160h25l-3 62q-9 10 -19 0z", BLUE, 1, BLUE, 'fill-opacity="0.3"')
        path(f"M{cx + 17} 156V126", BLUE, 5)
    else:
        path("".join(f"M{cx + 5 + 6 * k} 158q1 -18 7 -32" for k in range(5)), INK, 1.3)
microbes([(x + 30, 100), (x + 85, 108), (x + 150, 99)])
path(f"M{x + 40} 78H{x + 165}m-9 -6l9 6l-9 6", INK, 1.8)
text(x + 105, 70, "swept towards the throat", 'text-anchor="middle"')

# --- intestine: columnar cells, two-layer mucus (colon type), crypt
x = COLS[2]
rect(x, 62, 210, 48, BLUE, BLUE, 0.12)
rect(x, 110, 210, 34, BLUE, BLUE, 0.35)
friends([(x + 20, 75), (x + 48, 95), (x + 75, 72), (x + 110, 98), (x + 138, 78), (x + 185, 90)])
microbes([(x + 85, 88), (x + 158, 70)])
text(x + 105, 131, "inner mucus: few microbes", 'text-anchor="middle"')
for j in range(6):
    cx = x + 35 * j
    rect(cx, 158, 35, 132, "white", INK, 1, 3)
    path("".join(f"M{cx + 4 + 5 * k} 158v-7" for k in range(6)), INK, 1.2)
    o.append(f'<ellipse cx="{cx + 17}" cy="255" rx="7" ry="10" fill="{BLUE}"/>')
    if j == 2:
        path(f"M{cx + 5} 160h25l-3 62q-9 10 -19 0z", BLUE, 1, BLUE, 'fill-opacity="0.3"')
for j in range(1, 6):
    path(f"M{x + 35 * j} 160v14", RED, 5)
    path(f"M{COLS[1] + 35 * j} 160v14", RED, 5)

for x in COLS:
    path(f"M{x} {BASE + 3}H{x + 210}", INK, 3)
    text(x + 105, BASE + 20, "connective tissue, blood vessels", 'text-anchor="middle"')

# --- captions
CAP = (("Cornified layer (ochre): flat dead", "cells and lipids, shed with microbes", "Acid surface, antimicrobial peptides", "Resident microbes hold the space"),
       ("Mucus (blue) traps particles", "Beating cilia carry it away", "Goblet cell (cup) renews the mucus", "Tight junctions (red bars) seal cells"),
       ("Loose outer mucus holds residents", "Tight junctions (red bars) seal cells", "Peptides and IgA act in the mucus", "Lining replaced every few days"))
for x, lines in zip(COLS, CAP):
    for i, s in enumerate(lines):
        text(x, 335 + 16 * i, s)
o.append(f'<rect x="15" y="410" width="13" height="6" rx="3" fill="{RED}"/>')
text(34, 417, "unwanted microbe")
friends([(168, 413)])
text(178, 417, "resident microbe")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
