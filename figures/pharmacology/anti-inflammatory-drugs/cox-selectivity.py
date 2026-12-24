"""How the channel of COX-1 and COX-2 admits NSAIDs, and what a selectivity ratio means.

Used by content/pharmacology/anti-inflammatory-drugs/cyclooxygenase-inhibitors.md.
Top: scheme, not to scale. Bottom: share of COX-1 inhibited when COX-2 is inhibited by 80 %,
from simple reversible binding, f1 = 4 / (4 + S), S = IC50(COX-1) / IC50(COX-2).
Writes a small hand-built SVG next to this script.
Run: python figures/pharmacology/anti-inflammatory-drugs/cox-selectivity.py
"""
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


DASH = ' stroke-dasharray="7 4"'
DOTS = ' stroke-dasharray="2 4"'
B = ' font-weight="bold"'


def save():
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


PALE = "#f3ead9"


def enzyme(x, two, coxib):
    """Enzyme body with a channel open at the bottom; COX-2 has a side pocket."""
    y = 48
    m = x + 62
    pocket = f"V{y + 84}H{m + 36}V{y + 62}H{m + 13}" if two else ""
    path(f"M{x} {y + 16}Q{x} {y} {x + 16} {y}H{x + 124}Q{x + 140} {y} {x + 140} {y + 16}V{y + 130}H{m + 13}{pocket}"
         f"V{y + 30}H{m - 13}V{y + 130}H{x}Z", INK, 2, PALE)
    text(m, y + 21, "active site", "middle", INK, ' font-size="11"')
    if not two:
        rect(m + 13, y + 60, 13, 26, RED, RED)
        text(m + 31, y + 77, "Ile", "start", RED, B)
    else:
        text(m + 41, y + 77, "Val", "start", GREEN, B)
    if not coxib:
        rect(m - 9, y + 38, 18, 62, BLUE, INK, 1.5, 6)
    elif two:
        path(f"M{m - 9} {y + 38}H{m + 9}V{y + 66}H{m + 31}V{y + 80}H{m + 9}V{y + 100}H{m - 9}Z", INK, 1.5, OCHRE)
    else:
        yy = y + 104
        path(f"M{m - 9} {yy}H{m + 9}V{yy + 28}H{m + 31}V{yy + 42}H{m + 9}V{yy + 62}H{m - 9}Z", INK, 1.5, OCHRE)


title(170, 20, "Classical NSAID: fits both", "middle", BLUE)
title(510, 20, "Coxib: needs the side pocket", "middle", "#8a5d1c")
for x, two, cx in ((20, 0, 0), (180, 1, 0), (360, 0, 1), (520, 1, 1)):
    text(x + 70, 40, "COX-2" if two else "COX-1", "middle", INK, B)
    enzyme(x, two, cx)
text(82, 196, "blocked", "middle")
text(242, 196, "blocked", "middle")
text(458, 196, "not admitted", "start")
text(458, 211, "easily", "start")
text(582, 196, "blocked", "middle")
path("M340 14V214", INK, 1, "none", DOTS)
path("M20 232H660", INK, 1)
title(20, 256, "COX-1 inhibited when COX-2 is inhibited by 80 %")
x0, scale = 290, 3.2
for i, (s, lab) in enumerate(((0.2, "S = 0.2, prefers COX-1"), (1, "S = 1, no preference"),
                              (5, "S = 5, limit for COX-2 selective"), (30, "S = 30, strongly selective"))):
    y = 276 + 36 * i
    f = 100 * 4 / (4 + s)
    text(x0 - 10, y + 16, lab, "end")
    rect(x0, y, f * scale, 22, BLUE if s < 5 else OCHRE, INK, 1)
    text(x0 + f * scale + 8, y + 16, f"{f:.0f} %")
path(f"M{x0} 270V418H{x0 + 320}", INK, 1.5)
for v in (0, 50, 100):
    path(f"M{x0 + v * 3.2:.0f} 418v5", INK, 1.5)
    text(x0 + v * scale, 437, f"{v} %", "middle")
path(f"M{x0 + 256} 270V418", RED, 1.5, "none", DASH)
text(x0 + 256, 437, "80 %", "middle", RED)
text(20, 460, "S = IC50 for COX-1 divided by IC50 for COX-2. A large S spares COX-1.")
save()
