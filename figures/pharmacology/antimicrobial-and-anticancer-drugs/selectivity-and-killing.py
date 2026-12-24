"""Selective toxicity as two binding curves, and bacteriostatic versus bactericidal action.

Left: f = C/(C + K) with K = 5 nM (bacterial) and 30,000 x 5 nM (mammalian enzyme).
Right: illustrative counts from 1e5 per mL: doubling every hour, constant, or falling tenfold every 2 h.
Used by content/pharmacology/antimicrobial-and-anticancer-drugs/selective-toxicity-of-antimicrobials.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/pharmacology/antimicrobial-and-anticancer-drugs/selectivity-and-killing.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 360
KB, KM, C = 5.0, 5.0 * 30000, 1000.0
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
     f'stroke-linejoin="round" stroke-linecap="round">']


def path(d, color=INK, w=1.6, extra=""):
    o.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"{extra}/>')


def text(x, y, s, anchor="start", bold=False, color=INK, size=11):
    b = ' font-weight="bold"' if bold else ""
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}"{b}>{s}</text>')


def ylabel(x, y, s):
    o.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle" font-size="12">{s}</text>')


T, B = 60, 290
# left panel
L, R = 62, 332


def px(lc):
    return round(L + (R - L) * (lc + 1) / 8)


def py(f):
    return round(B - (B - T) * f)


text(16, 22, "Selectivity: same drug, two enzymes", bold=True, size=13)
path(f"M{L} {T - 8}V{B}H{R}")
for e in range(-1, 8):
    path(f"M{px(e)} {B}v5", INK, 1.2)
    if e % 2 or e == -1:
        text(px(e), B + 19, "10" + str(e).translate(SUP), "middle")
for f in (0, 50, 100):
    path(f"M{L} {py(f / 100)}h-5", INK, 1.2)
    text(L - 8, py(f / 100) + 4, f"{f}", "end")
text((L + R) // 2, B + 40, "drug concentration (nM)", "middle", size=12)
ylabel(20, (T + B) // 2, "enzyme blocked (%)")
for K, col, dash in ((KB, BLUE, ""), (KM, RED, ' stroke-dasharray="8 5"')):
    path("M" + "L".join(f"{px(-1 + i / 6)} {py(1 / (1 + K / 10 ** (-1 + i / 6)))}" for i in range(49)), col, 2.6, dash)
xc = px(log10(C))
path(f"M{xc} {B}V{T - 8}", INK, 1.2, ' stroke-dasharray="3 4"')
for K, col, dy in ((KB, BLUE, 18), (KM, RED, -8)):
    f = C / (C + K)
    o.append(f'<circle cx="{xc}" cy="{py(f)}" r="4" fill="{col}"/>')
    text(xc + (7 if dy > 0 else -7), py(f) + dy, f"{100 * f:.1f} %", "start" if dy > 0 else "end", bold=True, color=col)
text(124, 204, "bacterial", "start", True, BLUE)
text(xc + 7, 132, "mammalian", "start", True, RED)
path("M350 14V346", "#b9b0a4", 1)

# right panel
L2, R2 = 412, 612


def qx(t):
    return round(L2 + (R2 - L2) * t / 8)


def qy(n):
    return round(B - (B - T) * log10(n) / 8)


text(366, 22, "Stopping or killing (model)", bold=True, size=13)
path(f"M{L2} {T - 8}V{B}H{R2}")
for t in range(0, 9, 2):
    path(f"M{qx(t)} {B}v5", INK, 1.2)
    text(qx(t), B + 19, t, "middle")
for e in range(0, 9, 2):
    path(f"M{L2} {qy(10 ** e)}h-5", INK, 1.2)
    text(L2 - 8, qy(10 ** e) + 4, "10" + str(e).translate(SUP) if e else "1", "end")
text((L2 + R2) // 2, B + 40, "time (hours)", "middle", size=12)
ylabel(374, (T + B) // 2, "living bacteria per mL")
N0 = 1e5
for end, col, dash, l1, l2 in ((N0 * 2 ** 8, INK, "", "no drug", ""),
                               (N0, OCHRE, ' stroke-dasharray="8 5"', "bacterio-", "static"),
                               (N0 * 10 ** -4, GREEN, ' stroke-dasharray="2 5"', "bactericidal", "")):
    path(f"M{qx(0)} {qy(N0)}L{qx(8)} {qy(end)}", col, 2.8, dash)
    text(R2 + 7, qy(end) + 4, l1, bold=True, color=col)
    if l2:
        text(R2 + 7, qy(end) + 18, l2, bold=True, color=col)
    print(l1, end)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
