"""One-loop integral of phi^4 theory in three regularizations: each diverges, differences agree.

Plotted: 16 pi^2 I(P^2), with I the Euclidean loop integral of two propagators of mass m = 135 MeV,
at P = 0 and P = 1000 MeV. Left: momentum cutoff and Pauli-Villars against the regulator mass.
Right: dimensional regularization (mu = m) against epsilon = (4 - d)/2.
Used by content/quantum-field-theory/renormalization/regularization.md.

Run: python figures/quantum-field-theory/renormalization/three-regulators.py
"""
from math import gamma, log, log1p, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def txt(x, y, s, anchor="middle", size=12, fill=INK, box=0):
    """Label; box > 0 puts a white rectangle of that width behind it."""
    left = {"middle": x - box / 2, "start": x - 2, "end": x - box + 2}[anchor]
    rect = (f'<rect x="{left:.1f}" y="{y - size:.1f}" width="{box}" height="{size + 4}" '
            f'fill="#fff"/>' if box else "")
    return (f'{rect}<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
            f'fill="{fill}">{s}</text>')


def sup(n):
    """Superscript digit."""
    return "⁰¹²³⁴⁵⁶⁷⁸⁹"[n]


def line(pts, color, dash="", width=2):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" stroke="{color}" stroke-width="{width}"{extra}/>'


def save(w, h, lines, text):
    out = "\n".join([f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
                     f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}">',
                     '<g fill="none" stroke-linejoin="round">', *lines, "</g>", *text, "</svg>"])
    Path(__file__).with_suffix(".svg").write_text(out + "\n", encoding="utf-8")


M, P2 = 135.0, 1000.0 ** 2


def mean(f, n=400):
    """Integral over the Feynman parameter x from 0 to 1, midpoint rule."""
    return sum(f((i + 0.5) / n) for i in range(n)) / n


def delta(x, p2, mass=M):
    return mass * mass + x * (1 - x) * p2


def cutoff(p2, lam):
    return mean(lambda x: log1p(lam ** 2 / delta(x, p2)) - lam ** 2 / (lam ** 2 + delta(x, p2)))


def pauli_villars(p2, big):
    return mean(lambda x: log(delta(x, p2, big) / delta(x, p2)))


def dimensional(p2, eps):
    return mean(lambda x: gamma(eps) * (4 * pi * M ** 2 / delta(x, p2)) ** eps)


W, H, Y0, Y1 = 690, 340, 280, 30
L, T = [], []


def px(e):            # left plot: log10 of the regulator over 1 MeV, from 3 to 6
    return 55 + (e - 3) / 3 * 260


def py(v):            # left plot: 0 to 20
    return Y0 - v / 20 * (Y0 - Y1)


def qx(e):            # right plot: eps from 0 to 0.5
    return 415 + e / 0.5 * 260


def qy(v):            # right plot: 0 to 22
    return Y0 - v / 22 * (Y0 - Y1)


L.append(f'<path d="M{px(3)} {Y1}V{Y0}H{px(6)}M{qx(0)} {Y1}V{Y0}H{qx(.5)}" stroke="{INK}"/>')
ticks = "".join(f"M{px(e):.0f} {Y0}v5" for e in range(3, 7))
ticks += "".join(f"M{px(3):.0f} {py(v):.1f}h-5" for v in (0, 5, 10, 15, 20))
ticks += "".join(f"M{qx(e / 10):.0f} {Y0}v5" for e in range(6))
ticks += "".join(f"M{qx(0):.0f} {qy(v):.1f}h-5" for v in (0, 5, 10, 15, 20))
L.append(f'<path d="{ticks}" stroke="{INK}"/>')
grid = [3 + i / 12 for i in range(37)]
for p2 in (0.0, P2):
    L.append(line([(px(e), py(cutoff(p2, 10 ** e))) for e in grid], BLUE))
    L.append(line([(px(e), py(pauli_villars(p2, 10 ** e))) for e in grid], RED, "7 4"))
    eps = [0.047 + i * 0.453 / 60 for i in range(61)]
    L.append(line([(qx(e), qy(dimensional(p2, e))) for e in eps if dimensional(p2, e) < 22], GREEN,
                  "" if p2 else "2 3"))

for e in range(3, 7):
    T.append(txt(px(e), Y0 + 18, f"10{sup(e)}"))
for v in (0, 5, 10, 15, 20):
    T.append(txt(px(3) - 9, py(v) + 4, v, "end"))
    T.append(txt(qx(0) - 9, qy(v) + 4, v, "end"))
for e in range(6):
    T.append(txt(qx(e / 10), Y0 + 18, f"{e / 10:.1f}"))
T.append(txt((px(3) + px(6)) / 2, Y0 + 40, "regulator Λ or M in MeV"))
T.append(txt((qx(0) + qx(.5)) / 2, Y0 + 40, "ε = (4 − d) / 2"))
T.append(txt(px(3) - 40, 18, "16π²I", "start"))
T.append(txt(qx(0) - 40, 18, "16π²I", "start"))


def gap(x, a, b, label, side):
    """Vertical double arrow between rows a (top) and b (bottom)."""
    L.append(f'<path d="M{x:.1f} {a:.1f}V{b:.1f}M{x - 3:.1f} {a + 6:.1f}L{x:.1f} {a:.1f}l3 6'
             f'M{x - 3:.1f} {b - 6:.1f}L{x:.1f} {b:.1f}l3 -6" stroke="{INK}"/>')
    T.append(txt(x + side[0], (a + b) / 2 + side[1], label, side[2], 11))


e = 5.5
gap(px(e), py(cutoff(0, 10 ** e)), py(cutoff(P2, 10 ** e)), "2.185", (6, 28, "start"))
e = 0.1
gap(qx(e), qy(dimensional(0, e)), qy(dimensional(P2, e)), f"{dimensional(0, e) - dimensional(P2, e):.2f}",
    (8, -12, "start"))
e = 0.4
gap(qx(e), qy(dimensional(0, e)), qy(dimensional(P2, e)), f"{dimensional(0, e) - dimensional(P2, e):.2f}",
    (8, -26, "start"))
L.append(line([(75, 52), (105, 52)], BLUE))
L.append(line([(75, 72), (105, 72)], RED, "7 4"))
T.append(txt(112, 56, "momentum cutoff Λ", "start"))
T.append(txt(112, 76, "Pauli–Villars mass M", "start"))
T.append(txt(px(3.95), py(11.2), "P = 0", "end", 11))
T.append(txt(px(4.6), py(5.6), "P = 1000 MeV", "start", 11))
L.append(line([(520, 52), (550, 52)], GREEN, "2 3"))
L.append(line([(520, 72), (550, 72)], GREEN))
T.append(txt(557, 56, "P = 0", "start"))
T.append(txt(557, 76, "P = 1000 MeV", "start"))
save(W, H, L, T)
