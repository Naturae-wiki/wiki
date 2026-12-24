"""Dispersion of electromagnetic waves in a cold plasma with fixed ions.

Left: no magnetic field, omega^2 = omega_pe^2 + c^2 k^2, with the light line and the band of
frequencies that cannot propagate. Right: propagation along a magnetic field with
omega_c = 0.5 omega_pe: the R wave (two branches, the lower one being the whistler) and the L wave,
from N^2 = 1 - omega_pe^2 / (omega (omega -/+ omega_c)).
Used by content/plasma-physics/waves-and-instabilities/electromagnetic-waves-in-plasmas.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 360
WC = 0.5
K_MAX, W_MAX = 2.5, 2.7
SIDE, YB, YT = 235, 300, 40


def branch(sign, lo, hi, n=60):
    """(k, omega) along N^2 = 1 - 1/(w (w + sign*WC)), for frequencies between lo and hi."""
    out = []
    for i in range(n + 1):
        t = i / n
        w = lo + (hi - lo) * (t**2 if lo > 0.6 else t * (2 - t))  # dense where the curve is flat
        n2 = 1 - 1 / (w * (w + sign * WC))
        k = w * sqrt(max(n2, 0))
        if k <= K_MAX:
            out.append((k, w))
    return out


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def px(left, k):
    return left + k / K_MAX * SIDE


def py(w):
    return YB - w / W_MAX * (YB - YT)


def curve(left, pts, color, dash=""):
    s = " ".join(f"{px(left, k):.1f},{py(w):.1f}" for k, w in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<polyline points="{s}" fill="none" stroke="{color}" stroke-width="2.4"{d}/>')


def text(x, y, s, color=INK, anchor="start"):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>')


R_CUT = (WC + sqrt(WC**2 + 4)) / 2
L_CUT = (-WC + sqrt(WC**2 + 4)) / 2
for left, title in ((60, "no magnetic field"), (395, "along B, cyclotron frequency 0.5")):
    text(left + SIDE / 2, 22, title, anchor="middle")
    o.append(f'<path d="M{left} {YB}L{px(left, K_MAX):.1f} {py(K_MAX):.1f}" stroke="{INK}" '
             'stroke-dasharray="2 4"/>')
    ticks = "".join(f"M{px(left, t):.1f} {YB}v5M{left} {py(t):.1f}h-5" for t in range(3))
    o.append(f'<path d="M{left} {YT}V{YB}H{left + SIDE}{ticks}" fill="none" stroke="{INK}"/>')
    for t in range(3):
        text(px(left, t), YB + 21, t, anchor="middle")
        text(left - 9, py(t) + 5, t, anchor="end")
    text(left + SIDE / 2, YB + 44, "ck / plasma frequency", anchor="middle")
o.append(f'<text transform="translate(26 {(YB + YT) / 2}) rotate(-90)" text-anchor="middle">'
         'frequency ω / plasma frequency</text>')
# --- left panel ---
L = 60
o.append(f'<rect x="{L}" y="{py(1):.1f}" width="{SIDE}" height="{YB - py(1):.1f}" fill="{INK}" '
         'fill-opacity="0.08"/>')
curve(L, [(K_MAX * i / 40, sqrt(1 + (K_MAX * i / 40) ** 2)) for i in range(41)], BLUE)
text(L + 10, py(1.72), "wave in plasma", BLUE)
text(px(L, 1.32), py(1.12), "vacuum: ω = ck")
text(px(L, 0.95), py(0.3), "no propagation")
# --- right panel ---
L = 395
o.append(f'<path d="M{L} {py(WC):.1f}H{L + SIDE}" stroke="{INK}" stroke-width="0.9"/>')
curve(L, branch(-1, R_CUT, 2.75), RED)
curve(L, branch(1, L_CUT, 2.75), BLUE, "8 4")
curve(L, branch(-1, 0.001, WC - 0.001, 60), RED)
text(L + 10, py(1.68), "R wave", RED)
text(px(L, 1.12), py(0.8), "L wave (dashed)", BLUE)
text(px(L, 1.12), py(0.1), "R wave: whistler", RED)
text(L + SIDE, py(0.55), "cyclotron frequency", anchor="end")
o.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
