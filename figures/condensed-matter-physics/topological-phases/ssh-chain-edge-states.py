"""SSH chain: spectrum of an open chain, closed curve h(k), and the edge state.

Left: all 40 levels of an open chain of 20 cells against t1/t2, in units of t2. Upper right: the
curve t1 + t2 exp(-ika) in the complex plane for the two dimerizations. Lower right: probability
of the zero-energy state on the sites at the left end for t1 = 2.15 eV, t2 = 2.85 eV.
Used by content/condensed-matter-physics/topological-phases/ssh-model.md.
Run: python figures/condensed-matter-physics/topological-phases/ssh-chain-edge-states.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 680, 350
N, T1, T2 = 20, 2.15, 2.85
X0, X1, Y0, Y1 = 56, 330, 295, 30


def px(r):
    return X0 + r / 2 * (X1 - X0)


def py(e):
    return (Y0 + Y1) / 2 - e / 3.1 * (Y0 - Y1) / 2


def levels(r):
    t = np.array([r if i % 2 == 0 else 1.0 for i in range(2 * N - 1)])
    return np.linalg.eigvalsh(-np.diag(t, 1) - np.diag(t, -1))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">']
rs = np.linspace(0, 2, 21)
E = np.array([levels(r) for r in rs])
d = ""
for j in range(0, 2 * N):
    if j in (N - 1, N):
        continue
    d += "M" + " ".join(f"{px(r):.0f} {py(e):.1f}" for r, e in zip(rs, E[:, j]))
out.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width=".6"/>')
fine = np.linspace(0, 2, 41)
F = np.array([levels(r) for r in fine])
for j in (N - 1, N):
    pts = " ".join(f"{px(r):.1f},{py(e):.1f}" for r, e in zip(fine, F[:, j]))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2.6"/>')
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>'
           f'<path d="M{px(1):.1f} {Y1}V{Y0}" stroke="{BLUE}" stroke-dasharray="5 4"/>')
for r in (0, .5, 1, 1.5, 2):
    out.append(f'<path d="M{px(r):.1f} {Y0}v4" stroke="{INK}"/><text x="{px(r):.1f}" y="{Y0 + 18}">{r:g}</text>')
for e in range(-3, 4):
    out.append(f'<path d="M{X0} {py(e):.1f}h-4" stroke="{INK}"/>'
               f'<text x="{X0 - 7}" y="{py(e) + 4:.1f}" text-anchor="end">{str(e).replace("-", "−")}</text>')
t1, t2 = "t₁", "t₂"
out.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 40}">{t1} / {t2}</text>')
out.append(f'<text transform="translate(16 {(Y0 + Y1) / 2}) rotate(-90)">energy / {t2}</text>')
out.append(f'<text x="{px(.3):.1f}" y="{py(0) - 6:.1f}" fill="{RED}">edge states</text>')
out.append(f'<text x="{px(.5):.1f}" y="22">winding</text><text x="{px(1.5):.1f}" y="22">no winding</text>')

# loops of h(k)
S, OY = 13.5, 92
for cx, a, b, col, dash, lab in ((440, T1, T2, RED, "", "t1 &lt; t2"), (585, T2, T1, BLUE, ' stroke-dasharray="6 4"', "t1 &gt; t2")):
    out.append(f'<path d="M{cx - 38} {OY}H{cx + 85}M{cx} {OY - 50}V{OY + 50}" stroke="{INK}" stroke-width=".8"/>'
               f'<circle cx="{cx + S * a:.1f}" cy="{OY}" r="{S * b:.1f}" fill="none" stroke="{col}" stroke-width="2"{dash}/>'
               f'<circle cx="{cx}" cy="{OY}" r="4" fill="{INK}"/>')
    s = t1 + (" &lt; " if a < b else " &gt; ") + t2
    out.append(f'<text x="{cx + 25}" y="{OY + 68}">{s}</text>')
out.append('<text x="522" y="22">curve h(k) in the complex plane; dot: origin</text>')

# edge state
r = T1 / T2
BY, SH = 290, 150
out.append(f'<text x="522" y="195">probability on each site, left end of the chain</text>')
for i in range(12):
    x = 385 + i * 25
    if i < 11:
        w = 1.4 if i % 2 == 0 else 4
        out.append(f'<path d="M{x} {BY}h25" stroke="{INK}" stroke-width="{w}"/>')
    if i % 2 == 0:
        p = (1 - r * r) * r**i
        out.append(f'<rect x="{x - 6}" y="{BY - 7 - SH * p:.1f}" width="12" height="{SH * p:.1f}" fill="{RED}"/>'
                   f'<text x="{x}" y="{BY - 11 - SH * p:.1f}" font-size="10">{p:.2f}</text>')
for i in range(12):
    x = 385 + i * 25
    out.append(f'<circle cx="{x}" cy="{BY}" r="5" fill="{INK if i % 2 == 0 else "#fff"}" stroke="{INK}" stroke-width="1.4"/>'
               f'<text x="{x}" y="{BY + 20}">{"AB"[i % 2]}</text>')
out.append(f'<text x="522" y="{BY + 42}">thin bond {t1}, thick bond {t2}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
