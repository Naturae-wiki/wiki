"""Massless charged fermions in a magnetic field, before and after an electric pulse.

Energies in units of sqrt(2|q|B), momentum p along the field: lowest level E = +p (right-handed) and
E = -p (left-handed), higher levels E = +-sqrt(p^2 + n). The pulse shifts every momentum by
DP = q E t. Circles are occupied states of the lowest level, sampled at equal steps of momentum.
Used by content/quantum-field-theory/symmetries-and-anomalies/chiral-anomalies.md.

Writes a small hand-built SVG next to this script.
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 660, 310
S = 62            # pixels per unit
CY = 150
STEP, DP = 0.2, 0.6


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for cx, shift, title in ((165, 0.0, "before the pulse"), (495, DP, "after the pulse")):
    X = lambda p: cx + S * p
    Y = lambda e: CY - S * e
    out.append(f'<g fill="none" stroke="{INK}"><path d="M{X(-2.2):.1f} {CY}H{X(2.3):.1f}l-6 -3m6 3l-6 3"/>'
               f'<path d="M{cx} {Y(-1.9):.1f}V{Y(1.95):.1f}l-3 6m3 -6l3 6"/>')
    for n, d in ((1, "2 3"),):
        for sg in (1, -1):
            pts = [i / 10 for i in range(-16, 17)]
            out.append('<polyline points="' + " ".join(f"{X(p):.1f},{Y(sg * sqrt(p * p + n)):.1f}" for p in pts)
                       + f'" stroke-dasharray="{d}"/>')
    out.append(f'<path d="M{X(-1.8):.1f} {Y(-1.8):.1f}L{X(1.8):.1f} {Y(1.8):.1f}" stroke="{RED}" stroke-width="1.8"/>')
    out.append(f'<path d="M{X(-1.8):.1f} {Y(1.8):.1f}L{X(1.8):.1f} {Y(-1.8):.1f}" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="7 4"/></g>')
    k = -9
    while (k + 0.5) * STEP + shift < 1.81:
        p = (k + 0.5) * STEP          # momentum before the pulse
        k += 1
        if p < 0 and p + shift > -1.8:             # right-handed state, filled when p < 0
            q = p + shift
            new = q > 0
            out.append(f'<circle cx="{X(q):.1f}" cy="{Y(q):.1f}" r="{5 if new else 4}" fill="{RED}"/>')
    for j in range(9):
        p = (j + 0.5) * STEP                       # left-handed, filled when p > 0
        q = p + shift
        if q < 1.8:
            out.append(f'<rect x="{X(q) - 3.6:.1f}" y="{Y(-q) - 3.6:.1f}" width="7.2" height="7.2" fill="{BLUE}"/>')
    if shift:
        j = 0
        while (j + 0.5) * STEP < shift:            # holes left behind
            q = (j + 0.5) * STEP
            out.append(f'<rect x="{X(q) - 3.6:.1f}" y="{Y(-q) - 3.6:.1f}" width="7.2" height="7.2" fill="white" stroke="{BLUE}" stroke-width="1.5"/>')
            j += 1
    out.append(f'<text x="{cx}" y="16" text-anchor="middle" font-size="13">{title}</text>')
    out.append(f'<text x="{X(2.28):.1f}" y="{CY + 17}" text-anchor="end">{it("p")}</text>')
    out.append(f'<text x="{cx + 7}" y="{Y(1.86):.1f}">{it("E")}</text>')
    out.append(f'<text x="{X(1.86):.1f}" y="{Y(1.62):.1f}" fill="{RED}">R</text>')
    out.append(f'<text x="{X(-1.86):.1f}" y="{Y(1.62):.1f}" fill="{BLUE}" text-anchor="end">L</text>')
out.append(f'<text x="{495 + 50}" y="{CY - 26}" fill="{RED}">3 new</text>')
out.append(f'<text x="{495 + 46}" y="{CY + 24}" fill="{BLUE}">3 holes</text>')
y = 298
out.append(f'<circle cx="60" cy="{y - 4}" r="4" fill="{RED}"/><text x="70" y="{y}">right-handed, filled</text>')
out.append(f'<rect x="222" y="{y - 8}" width="7.2" height="7.2" fill="{BLUE}"/><text x="235" y="{y}">left-handed, filled</text>')
out.append(f'<rect x="378" y="{y - 8}" width="7.2" height="7.2" fill="white" stroke="{BLUE}" stroke-width="1.5"/><text x="391" y="{y}">empty</text>')
out.append(f'<path d="M455 {y - 4}h28" stroke="{INK}" stroke-dasharray="2 3"/><text x="489" y="{y}">higher levels</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
