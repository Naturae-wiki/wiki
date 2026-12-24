"""Iterating the Fibonacci matrix F = [[1, 1], [1, 0]] pushes vectors onto its dominant eigenline.

Left: the vectors F^k (1, 0) = (F_{k+1}, F_k) for k = 0..6 (dots, labelled by k) and the two
eigenlines of F, through (phi, 1) with eigenvalue phi = 1.618... (dashed) and through (psi, 1)
with eigenvalue psi = -0.618... (dotted). Right: the ratio F_{k+1} / F_k, which tends to phi from
alternate sides because the psi^k part of the vector changes sign at each step.
Used by content/algebra/linear-algebra/diagonalization.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/linear-algebra/fibonacci-eigendirections.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
PHI, PSI = (1 + sqrt(5)) / 2, (1 - sqrt(5)) / 2
W, H = 700, 330

# Fibonacci vectors F^k (1, 0) = (F_{k+1}, F_k)
vecs = [(1, 0)]
for _ in range(10):
    a, b = vecs[-1]
    vecs.append((a + b, a))

# --- left panel: plane, x from -3 to 14, y from -1.5 to 9 ---
S, X0, Y0 = 19, 150, 262


def lp(x, y):
    return round(X0 + S * x), round(Y0 - S * y)


# --- right panel: ratio against k ---
RX0, RX1, RY0, RY1 = 452, 680, 262, 40
R_MIN, R_MAX = 0.8, 2.2


def rp(k, r):
    return round(RX0 + (k - 1) / 9 * (RX1 - RX0)), round(RY0 - (r - R_MIN) / (R_MAX - R_MIN) * (RY0 - RY1))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# axes, left
out.append(f'<path d="M{lp(-3, 0)[0]} {Y0}H{lp(14, 0)[0]}M{X0} {lp(0, -1.5)[1]}V{lp(0, 9.5)[1]}'
           + "".join(f"M{lp(i, 0)[0]} {Y0}v4" for i in range(-2, 15, 2))
           + "".join(f"M{X0} {lp(0, j)[1]}h-4" for j in range(0, 10, 2))
           + f'" stroke="{INK}" fill="none"/>')
for i in range(-2, 15, 2):
    if i:
        out.append(f'<text x="{lp(i, 0)[0]}" y="{Y0 + 17}" text-anchor="middle" font-size="11">'
                   f'{str(i).replace("-", "−")}</text>')
for j in range(2, 10, 2):
    out.append(f'<text x="{X0 - 7}" y="{lp(0, j)[1] + 4}" text-anchor="end" font-size="11">{j}</text>')
# eigenlines: y = x / phi (dashed) and y = x / psi (dotted)
x1, y1 = lp(-2.4, -2.4 / PHI)
x2, y2 = lp(14, 14 / PHI)
out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{BLUE}" stroke-width="1.5" '
           f'stroke-dasharray="8 4"/>')
x1, y1 = lp(-1.5 * PSI, -1.5)   # the line through (psi, 1), from y = -1.5 up to x = -3.4
x2, y2 = lp(-3.4, -3.4 / PSI)
out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{OCHRE}" stroke-width="2" '
           f'stroke-dasharray="2 4"/>')
tx, ty = lp(6.0, 1.8)
out.append(f'<text x="{tx}" y="{ty}" fill="{BLUE}">eigenvalue φ ≈ {PHI:.3f}</text>')
out.append(f'<text x="8" y="{lp(0, 7.2)[1]}" fill="#8a5a14">eigenvalue</text>'
           f'<text x="8" y="{lp(0, 7.2)[1] + 16}" fill="#8a5a14">ψ ≈ −{-PSI:.3f}</text>')
# path through the iterates and the dots
pts = " ".join(f"{lp(*v)[0]},{lp(*v)[1]}" for v in vecs[:7])
out.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="1"/>')
for k, v in enumerate(vecs[:7]):
    x, y = lp(*v)
    out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{RED}"/>')
    dx, dy = ((0, 16) if k == 0 else (-6, -9))
    out.append(f'<text x="{x + dx}" y="{y + dy}" text-anchor="middle" font-size="11" '
               f'fill="{RED}">{k}</text>')
out.append(f'<text x="{lp(5.5, 0)[0]}" y="{Y0 + 40}" text-anchor="middle">'
           f'dots: the vector Fᵏ(1, 0), labelled by k</text>')

# right panel
out.append(f'<path d="M{RX0 - 8} {RY1}V{RY0}H{RX1 + 6}'
           + "".join(f"M{rp(k, R_MIN)[0]} {RY0}v4" for k in range(1, 11))
           + "".join(f"M{RX0 - 8} {rp(1, r)[1]}h-4" for r in (1.0, 1.5, 2.0))
           + f'" stroke="{INK}" fill="none"/>')
for k in range(1, 11):
    out.append(f'<text x="{rp(k, 0)[0]}" y="{RY0 + 17}" text-anchor="middle" font-size="11">{k}</text>')
for r in (1.0, 1.5, 2.0):
    out.append(f'<text x="{RX0 - 15}" y="{rp(1, r)[1] + 4}" text-anchor="end" font-size="11">{r:.1f}</text>')
y = rp(1, PHI)[1]
out.append(f'<line x1="{RX0 - 8}" y1="{y}" x2="{RX1 + 6}" y2="{y}" stroke="{BLUE}" stroke-width="1.5" '
           f'stroke-dasharray="8 4"/>')
out.append(f'<text x="{RX0 - 15}" y="{y + 4}" text-anchor="end" fill="{BLUE}">φ</text>')
ratios = [vecs[k][0] / vecs[k][1] for k in range(1, 11)]
pts = " ".join(f"{rp(k, r)[0]},{rp(k, r)[1]}" for k, r in zip(range(1, 11), ratios))
out.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="1"/>')
for k, r in zip(range(1, 11), ratios):
    x, y = rp(k, r)
    out.append(f'<rect x="{x - 4}" y="{y - 4}" width="8" height="8" fill="{RED}"/>')
out.append(f'<text x="{(RX0 + RX1) // 2}" y="{RY0 + 40}" text-anchor="middle">step k</text>')
out.append(f'<text x="{(RX0 + RX1) // 2}" y="22" text-anchor="middle">'
           f'ratio of consecutive Fibonacci numbers</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
