"""Idealised one-step growth curve against bacterial doubling.

Model: 1 infected cell; no particle inside until the eclipse period E ends; then a linear rise to
the burst size B at the latent period L, when the cell lyses. Values reported for phage HY01 in
Shigella flexneri: E = 5 min, L = 15 min, B = 100 (Lee et al. 2016, PLoS One, CC BY 4.0). The
linear rise is an assumption. For comparison, one bacterium doubling every 20 min.
Used by content/microbiology/viruses/virus-structure-and-replication.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/microbiology/viruses/one-step-growth-curve.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 330
E, L, B, TD = 5, 15, 100, 20
X0, X1, Y0, Y1, TMAX, DEC = 70, 500, 270, 50, 30, 2.3


def X(t):
    return round(X0 + (X1 - X0) * t / TMAX)


def Y(n):
    return round(Y0 - (Y0 - Y1) * log10(n) / DEC)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">']
out.append(f'<path d="M{X0} {Y1 - 10}V{Y0}H{X1}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
for n in (1, 10, 100):
    out.append(f'<path d="M{X0} {Y(n)}h-5" stroke="{INK}"/><text x="{X0 - 9}" y="{Y(n) + 4}" text-anchor="end">{n}</text>')
for t in range(0, TMAX + 1, 5):
    out.append(f'<path d="M{X(t)} {Y0}v5" stroke="{INK}"/><text x="{X(t)}" y="{Y0 + 19}" text-anchor="middle">{t}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 42}" text-anchor="middle">time after infection (min)</text>')
out.append(f'<text x="18" y="{(Y0 + Y1) // 2}" text-anchor="middle" transform="rotate(-90 18 {(Y0 + Y1) // 2})">number per starting cell (log scale)</text>')
for t in (E, L):
    out.append(f'<path d="M{X(t)} {Y0}V{Y1 - 10}" stroke="{INK}" stroke-width="0.8" stroke-dasharray="3 4"/>')
out.append(f'<text x="{X(E / 2)}" y="{Y1 - 16}" text-anchor="middle">eclipse</text>')
out.append(f'<text x="{X((E + L) / 2)}" y="{Y1 - 16}" text-anchor="middle">particles build up</text>')
out.append(f'<text x="{X((L + TMAX) / 2)}" y="{Y1 - 16}" text-anchor="middle">after lysis</text>')


def line(pts, color, w, dash=""):
    d = "M" + "L".join(f"{x} {y}" for x, y in pts)
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"{dash}/>')


rise = [(E + (L - E) * k / 40, B * k / 40) for k in range(1, 41)]
inside = [(X(t), Y(n)) for t, n in rise if n >= 1]
line([(inside[0][0], Y0)] + inside, BLUE, 2.4, ' stroke-dasharray="7 4"')
line([(X(L), Y0), (X(L), Y(B)), (X(TMAX), Y(B))], RED, 2.6)
line([(X(t), Y(2 ** (t / TD))) for t in (0, TMAX)], GREEN, 2.2, ' stroke-dasharray="2 5"')
out.append(f'<circle cx="{X(L)}" cy="{Y(B)}" r="4.5" fill="{RED}"/>')
out.append(f'<text x="{X1 + 10}" y="{Y(B) - 4}" fill="{RED}">free particles</text>'
           f'<text x="{X1 + 10}" y="{Y(B) + 11}" fill="{RED}">(burst size {B})</text>')
out.append(f'<text x="{X(8)}" y="{Y(12)}" fill="{BLUE}">particles inside</text><text x="{X(8)}" y="{Y(12) + 15}" fill="{BLUE}">the cell</text>')
n = 2 ** (TMAX / TD)
out.append(f'<text x="{X1 + 10}" y="{Y(n) - 4}" fill="{GREEN}">one bacterium</text>'
           f'<text x="{X1 + 10}" y="{Y(n) + 11}" fill="{GREEN}">doubling every {TD} min</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
