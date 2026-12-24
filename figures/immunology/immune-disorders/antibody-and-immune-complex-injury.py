"""Type II mechanisms (left) and a toy model of the timing of a type III reaction (right).

Model, arbitrary units: antigen A = 100 * 2**(-t/5); antibody B = 2**(t - t0), t0 = 7 days at the first
exposure and 2 days at the second; complexes are limited by the scarcer partner, min(A, B).
Used by content/immunology/immune-disorders/immune-complex-hypersensitivity.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/immune-disorders/antibody-and-immune-complex-injury.py
"""
from math import log2
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 450
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}">',
     f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
     f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']


def text(x, y, s, c=INK, anchor="start", bold=False, size=11):
    o.append(f'<text x="{x}" y="{y}"' + (f' fill="{c}"' if c != INK else "")
             + (f' text-anchor="{anchor}"' if anchor != "start" else "")
             + (' font-weight="bold"' if bold else "") + (f' font-size="{size}"' if size != 11 else "") + f'>{s}</text>')


def path(d, c=INK, w=1.6, dash="", fill="none", arrow=False):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else "")
             + (' marker-end="url(#a)"' if arrow else "") + "/>")


def box(x, y, w, h, c, op=0.1):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{c}" fill-opacity="{op}" stroke="{c}" stroke-width="1.5"/>')


def cell(x, y, r, c, op=0.18):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity="{op}" stroke="{c}" stroke-width="1.6"/>')


def ab(x, y, c=BLUE, up=True, s=1):
    """A Y-shaped antibody; (x, y) is the foot of the stem, arms point up (or down)."""
    k = -s if up else s
    path(f"M{x} {y}V{y + 9 * k}M{x} {y + 9 * k}L{x - 7 * s} {y + 17 * k}M{x} {y + 9 * k}L{x + 7 * s} {y + 17 * k}", c, 2.2)


text(8, 20, "Type II: antigen fixed on a cell or matrix", RED, "start", True, 12)
rows = ((36, "Destroy", "complement or phagocytes remove the", "cell: autoimmune haemolytic anaemia"),
        (136, "Stimulate", "antibody acts like the hormone:", "Graves disease, TSH receptor"),
        (236, "Lose the receptor", "cross-linked, taken in, or destroyed by", "complement: myasthenia gravis"),
        (336, "Loosen", "antibody blocks the glue between", "skin cells: pemphigus"))
for y, a, b, c in rows:
    box(8, y, 324, 92, RED, 0.04)
    text(100, y + 34, a, INK, "start", True, 12)
    text(100, y + 52, b)
    text(100, y + 67, c)
cell(50, 98, 20, RED)
for x in (38, 62):
    ab(x, 64, BLUE, False)
path("M14 206H86", RED, 5)
path("M50 206V186M42 186H58", INK, 3)
ab(50, 166, BLUE, False)
path("M50 209V222", arrow=True)
path("M14 306H34Q50 332 66 306H86", RED, 5)
for x in (42, 58):
    path(f"M{x} {316}V{300}M{x - 5} {300}H{x + 5}", INK, 3)
ab(50, 280, BLUE, False, 1)
for x in (14, 58):
    o.append(f'<rect x="{x}" y="358" width="28" height="48" rx="6" fill="{RED}" fill-opacity="0.18" stroke="{RED}" stroke-width="1.6"/>')
ab(50, 372, BLUE, False, 1)
path("M42 400H46M54 400H58", INK, 3)
# type III
text(352, 20, "Type III: antigen dissolved, complexes lodge", BLUE, "start", True, 12)
L, R, T, B = 392, 668, 60, 262


def px(t):
    return L + (R - L) * t / 21


def py(v):
    return B - (B - T) * v / 100


def A(t):
    return 100 * 2 ** (-t / 5)


def Ab(t, t0):
    return 2 ** (t - t0) if t >= t0 else 0


text(352, 46, "Model of one dose of foreign protein (arbitrary units)")
path(f"M{L} {T - 6}V{B}H{R}")
for t in (0, 7, 14, 21):
    path(f"M{px(t):.0f} {B}v5")
    text(round(px(t)), B + 18, t, INK, "middle")
for v in (0, 50, 100):
    path(f"M{L - 5} {py(v):.0f}h5")
    text(L - 8, round(py(v)) + 4, v, INK, "end")
text((L + R) // 2, B + 33, "days after the dose", INK, "middle")
N = 84
path("M" + "L".join(f"{px(i / 4):.1f} {py(A(i / 4)):.1f}" for i in range(N + 1)), INK, 2, "3 3")
peaks = []
for t0, c, d in ((7, BLUE, ""), (2, RED, "8 4")):
    tp = (log2(100) + t0) / 1.2
    peaks.append((tp, A(tp)))
    ts = sorted([i / 4 for i in range(N + 1)] + [tp])
    path("M" + "L".join(f"{px(t):.1f} {py(min(A(t), Ab(t, t0))):.1f}" for t in ts if t > t0 - 1), c, 2.4, d)
text(424, 84, "antigen left")
(t1, v1), (t2, v2) = peaks
text(528, 146, "complexes, 1st dose:", BLUE, "start", True)
text(528, 160, f"peak day {t1:.1f}", BLUE)
path(f"M560 166L{px(t1) + 2:.0f} {py(v1) - 4:.0f}", BLUE, 1)
text(500, 104, "complexes, 2nd dose:", RED, "start", True)
text(500, 118, f"peak day {t2:.1f}, {v2 / v1:.1f} x higher", RED)
path(f"M510 124L{px(t2) + 3:.0f} {py(v2) - 3:.0f}", RED, 1)
box(352, 310, 316, 118, BLUE, 0.04)
path("M366 392H654", BLUE, 6)
for x in (402, 418, 440):
    ab(x, 384, BLUE)
    for dx in (-8, 8):
        o.append(f'<rect x="{x + dx - 4}" y="359" width="8" height="7" fill="{INK}"/>')
text(420, 330, "complexes in the wall", INK, "middle")
text(420, 344, "of a small vessel", INK, "middle")
path("M456 372H500", arrow=True)
text(478, 364, "C5a", INK, "middle", True)
cell(526, 368, 17, OCHRE)
text(526, 334, "neutrophil", INK, "middle")
path("M546 368H578", arrow=True)
text(584, 350, "enzymes and")
text(584, 364, "oxidants hurt")
text(584, 378, "the vessel")
text(510, 414, "vasculitis, arthritis, glomerulonephritis", INK, "middle")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
