"""Spectral functions and the corresponding retarded Green's functions for three simple cases.

Rows: a free electron with energy -1 eV; the same level with a finite lifetime (Gamma = 0.2 eV);
an atomic level with repulsion U = 4 eV holding one electron. Left: A(E). Right: the real part
of i hbar G(t), which starts at 1 in every case because the total weight of A is 1.
Used by content/condensed-matter-physics/many-body-physics/many-body-greens-functions.md.

Writes a small hand-built SVG next to this script.
Run: python figures/condensed-matter-physics/many-body-physics/greens-function-spectra.py
"""
from math import cos, exp, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 370
HBAR = 0.6582120        # eV fs
EPS, GAM, U = -1.0, 0.2, 4.0
BASE = (110, 210, 310)   # pixel rows of the zero of A(E)
HT = 66


def px(e):
    return 40 + (e + 3) / 7.5 * 270


def qx(t):
    return 392 + t / 8 * 270


def poly(pts, color, w=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
            + f'" stroke="{color}" stroke-width="{w}"{d}/>')


def arrow(e, h, y, color):
    x = px(e)
    return f'<path d="M{x:.1f} {y}V{y - h:.1f}m-4 7l4 -7l4 7" stroke="{color}" stroke-width="2.4"/>'


def signals(t):
    w1, w2 = cos(EPS * t / HBAR), cos((EPS + U) * t / HBAR)
    return w1, exp(-GAM * t / HBAR) * w1, 0.5 * w1 + 0.5 * w2


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<g fill="none" stroke="{INK}">']
cols = (BLUE, RED, GREEN)
for r, y in enumerate(BASE):
    o.append(f'<path d="M{px(-3):.1f} {y}H{px(4.5):.1f}' + "".join(f"M{px(e):.1f} {y}v4" for e in range(-3, 5)) + '"/>')
    c = y - 33
    o.append(f'<path d="M{qx(0):.1f} {c - 34}V{c + 34}" /><path d="M{qx(0):.1f} {c}H{qx(8):.1f}" stroke-width=".6"/>')
    o.append(f'<path d="M{qx(0):.1f} {c - 30}h-4M{qx(0):.1f} {c}h-4M{qx(0):.1f} {c + 30}h-4"/>')
    n = 160 if r < 2 else 230
    o.append(poly([(qx(8 * i / n), c - 30 * signals(8 * i / n)[r]) for i in range(n + 1)], cols[r], 1.6))
o.append(f'<path d="M{px(0):.1f} 36V{BASE[2]}" stroke-dasharray="4 3"/>')
o.append(f'<path d="' + "".join(f"M{qx(t):.1f} {BASE[2] + 4}v4" for t in range(0, 9, 2)) + f'M{qx(0):.1f} {BASE[2] + 4}H{qx(8):.1f}"/>')
o.append(arrow(EPS, HT, BASE[0], BLUE))
pts = [-3 + 7.5 * i / 150 for i in range(151)]
o.append(poly([(px(e), BASE[1] - HT * GAM ** 2 / ((e - EPS) ** 2 + GAM ** 2)) for e in pts], RED))
o.append(arrow(EPS, HT / 2, BASE[2], GREEN))
o.append(arrow(EPS + U, HT / 2, BASE[2], GREEN))
o.append("</g>")
yb = BASE[1] - HT / 2
o.append('<g text-anchor="middle">')
for e in range(-3, 5):
    o.append(f'<text x="{px(e):.1f}" y="{BASE[2] + 18}">{str(e).replace("-", "−")}</text>')
for t in range(0, 9, 2):
    o.append(f'<text x="{qx(t):.1f}" y="{BASE[2] + 21}">{t}</text>')
o.append(f'<text x="{px(.75):.1f}" y="{BASE[2] + 42}">energy E from the chemical potential (eV)</text>')
o.append(f'<text x="{qx(4):.1f}" y="{BASE[2] + 42}">time t (fs)</text>')
o.append(f'<text x="{px(.75):.1f}" y="16">spectral function A(E)</text>')
o.append(f'<text x="{qx(4):.1f}" y="16">real part of iħG(t)</text>')
o.append(f'<text x="{px(0):.1f}" y="31" font-size="11">E = 0</text>')
o.append("</g>")
o.append(f'<g><text x="{px(.25):.1f}" y="{BASE[0] - 34}" fill="{BLUE}">free: one sharp level</text>')
o.append(f'<text x="{px(.25):.1f}" y="{BASE[1] - 34}" fill="{RED}">finite lifetime:</text>')
o.append(f'<text x="{px(.25):.1f}" y="{BASE[1] - 19}" fill="{RED}">half-width 0.2 eV</text>')
o.append(f'<text x="{px(.25):.1f}" y="{BASE[2] - 45}" fill="{GREEN}">atom with U = 4 eV</text>')
o.append(f'<text x="{px(-1) - 8:.1f}" y="{BASE[2] - 14}" text-anchor="end" fill="{GREEN}">½</text>')
o.append(f'<text x="{px(3) + 8:.1f}" y="{BASE[2] - 14}" fill="{GREEN}">½</text></g>')
o.append('<g text-anchor="end" font-size="10">')
for y in BASE:
    for v, s in ((1, "1"), (0, "0"), (-1, "−1")):
        o.append(f'<text x="{qx(0) - 7:.1f}" y="{y - 33 - 30 * v + 3.5:.1f}">{s}</text>')
o.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
