"""Insulin secretion against sensitivity, and the point at which glucose is lost in the urine.\n\nUsed by content/pathology/systemic-disease-mechanisms/diabetes-mellitus-pathogenesis.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/systemic-disease-mechanisms/diabetes-mellitus-pathogenesis.py
"""
from math import atan2, cos, sin
from pathlib import Path

W, H = 690, 350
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


# left: secretion against sensitivity
X0, Y0 = 60, 300


def lx(s):
    return round(X0 + s * 170)


def ly(q):
    return round(Y0 - q * 90)


title(190, 18, "Secretion must match sensitivity")
path(f"M{X0} 40V{Y0}H330", INK, 1.4)
for v in (0.5, 1, 1.5):
    path(f"M{lx(v)} {Y0}v5", INK, 1.2)
    text(lx(v), Y0 + 19, f"{v:g}", "middle")
for v in (1, 2):
    path(f"M{X0} {ly(v)}h-5", INK, 1.2)
    text(X0 - 10, ly(v) + 4, f"{v}", "end")
text(195, 338, "insulin sensitivity (normal = 1)", "middle")
text(20, 170, "insulin secretion (normal = 1)", "middle", INK, ' transform="rotate(-90 20 170)"')


def curve(di, c, w, extra=""):
    s, p = max(di / 2.75, 0.06), []
    while s <= 1.56:
        p.append(f"{lx(s)} {ly(di / s)}")
        s += 0.03 if s < 0.6 else 0.08
    path("M" + "L".join(p), c, w, "none", extra)


curve(1, INK, 2.2)
curve(0.4, OCHRE, 1.6, ' stroke-dasharray="6 4"')
text(lx(0.42), 52, "product = 1: glucose normal")
text(lx(1.1), ly(0.47), "product = 0.4", "start", OCHRE)
P = {"A": (1, 1, BLUE), "B": (0.5, 2, GREEN), "C": (0.4, 1, OCHRE), "D": (1, 0.1, RED)}
for a, b, c in (("A", "B", GREEN), ("B", "C", OCHRE), ("A", "D", RED)):
    x1, y1, x2, y2 = lx(P[a][0]), ly(P[a][1]), lx(P[b][0]), ly(P[b][1])
    if a == "A" and b == "B":
        path(f"M{x1 - 4} {y1 - 14}Q{x1 - 66} {y1 - 34} {x2 + 14} {y2 + 8}", c, 1.6)
        arrow(x2 + 15, y2 + 18, x2 + 13, y2 + 4, c, 1.6)
    else:
        n = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
        ux, uy = (x2 - x1) / n, (y2 - y1) / n
        arrow(round(x1 + 11 * ux), round(y1 + 11 * uy), round(x2 - 12 * ux), round(y2 - 12 * uy), c, 1.6)
for k, (s, q, c) in P.items():
    o.append(f'<circle cx="{lx(s)}" cy="{ly(q)}" r="9" fill="white" stroke="{c}" stroke-width="2"/>')
    text(lx(s), ly(q) + 4, k, "middle", c, ' font-weight="bold"')
text(lx(1) + 14, ly(1) - 8, "healthy", "start", BLUE)
text(lx(0.5) + 16, ly(2) - 4, "resistant, compensated", "start", GREEN)
text(lx(1) + 14, ly(0.1) - 2, "type 1", "start", RED)
text(lx(0.4) - 8, ly(1) + 24, "type 2", "middle", OCHRE)

# right: glucose in the kidney
GFR, TM, M = 180, 450, 0.18016
RX = 410


def kx(g):
    return round(RX + g * 10.4)


def ky(m):
    return round(Y0 - m * 0.3)


def filt(g):
    return GFR * M * g


T = TM / (GFR * M)
title(545, 18, "When glucose spills into the urine")
path(f"M{RX} 40V{Y0}H680", INK, 1.4)
for v in (5, 10, 15, 20, 25):
    path(f"M{kx(v)} {Y0}v5", INK, 1.2)
    text(kx(v), Y0 + 19, f"{v}", "middle")
for v in (200, 400, 600, 800):
    path(f"M{RX} {ky(v)}h-5", INK, 1.2)
    text(RX - 9, ky(v) + 4, f"{v}", "end")
text(545, 338, "blood glucose (mmol/L)", "middle")
text(366, 170, "glucose (g per day)", "middle", INK, ' transform="rotate(-90 366 170)"')
path(f"M{kx(0)} {ky(0)}L{kx(25)} {ky(filt(25))}", BLUE, 2.2)
path(f"M{kx(T)} {ky(TM)}H{kx(25)}", GREEN, 2, "none", ' stroke-dasharray="7 4"')
path(f"M{kx(0)} {ky(0)}H{kx(T)}L{kx(25)} {ky(filt(25) - TM)}", RED, 2.6)
path(f"M{kx(T)} {ky(TM)}V{Y0}", INK, 1, "none", ' stroke-dasharray="2 4"')
text(kx(14.5), ky(700), "filtered", "end", BLUE)
text(kx(25), ky(TM) + 17, "taken back", "end", GREEN)
text(kx(19.6), ky(60), "lost in urine", "start", RED, ' font-size="11"')
text(kx(T) - 5, ky(70), f"threshold {T:.0f}", "end")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
