"""The first four sectors of the Fock space of a field with three modes.

Each column is the N-particle sector: it lists every occupation-number state |n1, n2, n3>
with n1 + n2 + n3 = N, so the column holds C(N + 2, 2) states for bosons. States in which no
mode holds more than one quantum (filled squares) are the only ones allowed for fermions:
C(3, N) of them. Arrows show the creation operator of mode 1 acting on |n, 0, 0>, which gives
sqrt(n + 1) |n + 1, 0, 0>.
Used by content/quantum-field-theory/canonical-quantization/fock-space.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/canonical-quantization/fock-space-sectors.py
"""
from itertools import product
from math import comb
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MODES, N_MAX = 3, 3
W, H = 640, 350
XC = [64, 214, 364, 514]      # left edge of each sector column
Y_TOP = 92                    # baseline of the first state in each column
DY = 21                       # line spacing


def sector(n):
    """Occupation tuples with total n, in decreasing lexicographic order."""
    states = [s for s in product(range(n + 1), repeat=MODES) if sum(s) == n]
    return sorted(states, reverse=True)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

for n, x in zip(range(N_MAX + 1), XC):
    states = sector(n)
    assert len(states) == comb(n + MODES - 1, MODES - 1)
    fermi = [s for s in states if max(s) <= 1]
    assert len(fermi) == comb(MODES, n)
    bottom = Y_TOP + DY * (len(states) - 1) + 10
    out.append(f'<rect x="{x - 14}" y="{Y_TOP - 20}" width="100" height="{bottom - Y_TOP + 26}" '
               f'fill="none" stroke="{INK}" stroke-dasharray="4 3" rx="6"/>')
    out.append(f'<text x="{x - 6}" y="28" font-weight="bold">{it("N")} = {n}</text>')
    out.append(f'<text x="{x - 6}" y="44" font-size="11">bosons: {len(states)}</text>')
    out.append(f'<text x="{x - 6}" y="58" font-size="11">fermions: {len(fermi)}</text>')
    for k, s in enumerate(states):
        y = Y_TOP + DY * k
        if s in fermi:
            out.append(f'<rect x="{x - 8}" y="{y - 8}" width="7" height="7" fill="{BLUE}"/>')
        else:
            out.append(f'<circle cx="{x - 5}" cy="{y - 4}" r="3" fill="none" stroke="{RED}"/>')
        colour = INK if s in fermi else RED
        out.append(f'<text x="{x + 6}" y="{y}" fill="{colour}">|{s[0]}, {s[1]}, {s[2]}&gt;</text>')

# creation operator of mode 1 between the top rows (|n,0,0> is the first state of each column)
for n in range(N_MAX):
    xa, xb = XC[n] + 70, XC[n + 1] - 16
    y = Y_TOP - 4
    out.append(f'<path d="M{xa} {y}H{xb}M{xb - 7} {y - 4}L{xb} {y}L{xb - 7} {y + 4}" '
               f'stroke="{GREEN}" stroke-width="1.5" fill="none"/>')
    out.append(f'<text x="{xa + 18}" y="{y + 16}" font-size="11" fill="{GREEN}">×√{n + 1}</text>')

y_leg = H - 20
out.append(f'<text x="{XC[0] - 14}" y="{y_leg}" font-size="11" fill="{GREEN}">→ creation operator '
           f'of mode 1</text>')
out.append(f'<rect x="{XC[0] - 13}" y="{y_leg - 48}" width="7" height="7" fill="{BLUE}"/>')
out.append(f'<text x="{XC[0]}" y="{y_leg - 40}" font-size="11">no mode occupied twice '
           f'(allowed for bosons and fermions)</text>')
out.append(f'<circle cx="{XC[0] - 9}" cy="{y_leg - 24}" r="3" fill="none" stroke="{RED}"/>')
out.append(f'<text x="{XC[0]}" y="{y_leg - 20}" font-size="11" fill="{RED}">a mode holds two or '
           f'more quanta (bosons only)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
