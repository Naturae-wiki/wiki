"""Which two-neutron states can the capture pi- d -> n n produce?

Grid of two-neutron states labelled by orbital angular momentum L (columns) and total spin S
(rows). Each cell gives the spectroscopic terms 2S+1 L_J and the sign of the state under exchange
of the two neutrons, (-1)^(L+S+1). Identical fermions need the sign -1 (cells with a solid green
frame); the capture starts with J = 1 (cells with a dot). Only 3P1 satisfies both, so the final
state has L = 1 and parity (-1)^1, which makes the intrinsic parity of the pion negative.
Used by content/particle-physics/symmetries/intrinsic-parity.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/particle-physics/symmetries/pion-parity-nn-states.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
LETTERS = "SPDF"
L_MAX = 3
J_START = 1                      # total angular momentum of the initial pi- d atom
X0, Y0, CW, CH = 120, 60, 128, 78  # grid origin and cell size in pixels


def exchange_sign(L, S):
    """Sign of a two-neutron state |L, S> under exchange of the two neutrons."""
    return (-1) ** (L + S + 1)


def j_values(L, S):
    return list(range(abs(L - S), L + S + 1))


cells = []
for S in (0, 1):
    for L in range(L_MAX + 1):
        pauli_ok = exchange_sign(L, S) == -1
        has_j = J_START in j_values(L, S)
        cells.append((L, S, pauli_ok, has_j))
winners = [(L, S) for L, S, ok, hj in cells if ok and hj]
assert winners == [(1, 1)], winners   # only 3P1
parity_final = (-1) ** winners[0][0]  # neutron intrinsic parities square to +1


SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def it(s):
    """Italic, for symbols in left-aligned text (cairosvg misplaces it in centred text)."""
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<text x="{W // 2}" y="22" text-anchor="middle" font-size="13">'
           f'Two-neutron states for π⁻ d → n n, which starts at total J = 1</text>')

for L, S, ok, hj in cells:
    x = X0 + L * CW
    y = Y0 + S * CH
    win = ok and hj
    if ok:
        stroke = f'stroke="{RED if win else GREEN}" stroke-width="{3 if win else 2}"'
    else:
        stroke = f'stroke="{INK}" stroke-width="1" stroke-dasharray="4 3"'
    out.append(f'<rect x="{x + 4}" y="{y + 4}" width="{CW - 8}" height="{CH - 8}" fill="none" '
               f'{stroke}/>')
    terms = ", ".join(f"{str(2 * S + 1).translate(SUP)}{LETTERS[L]}{str(j).translate(SUB)}"
                      for j in j_values(L, S))
    out.append(f'<text x="{x + CW // 2}" y="{y + 30}" text-anchor="middle">{terms}</text>')
    sign = "−" if exchange_sign(L, S) < 0 else "+"
    out.append(f'<text x="{x + CW // 2}" y="{y + 52}" text-anchor="middle" font-size="11">'
               f'exchange {sign}1</text>')
    if hj:
        out.append(f'<circle cx="{x + 16}" cy="{y + 16}" r="5" fill="{BLUE}"/>')

for L in range(L_MAX + 1):
    out.append(f'<text x="{X0 + L * CW + CW // 2}" y="{Y0 - 8}" text-anchor="middle">'
               f'L = {L}</text>')
for S in (0, 1):
    out.append(f'<text x="{X0 - 12}" y="{Y0 + S * CH + CH // 2 + 4}" text-anchor="end">'
               f'S = {S}</text>')

# Legend
ly = Y0 + 2 * CH + 22
out.append(f'<rect x="40" y="{ly - 10}" width="22" height="13" fill="none" stroke="{GREEN}" '
           f'stroke-width="2"/><text x="70" y="{ly + 1}">antisymmetric: allowed for two neutrons</text>')
out.append(f'<rect x="360" y="{ly - 10}" width="22" height="13" fill="none" stroke="{INK}" '
           f'stroke-dasharray="4 3"/><text x="390" y="{ly + 1}">symmetric: forbidden</text>')
out.append(f'<circle cx="51" cy="{ly + 21}" r="5" fill="{BLUE}"/>'
           f'<text x="70" y="{ly + 25}">contains {it("J")} = 1</text>')
out.append(f'<rect x="360" y="{ly + 14}" width="22" height="13" fill="none" stroke="{RED}" '
           f'stroke-width="3"/><text x="390" y="{ly + 25}">both: only ³P₁</text>')
sgn = "−" if parity_final < 0 else "+"
out.append(f'<text x="{W // 2}" y="{H - 12}" text-anchor="middle" fill="{RED}">'
           f'final L = {winners[0][0]}, parity (−1){str(winners[0][0]).translate(SUP)} = {sgn}1, '
           f'so the pion has intrinsic parity {sgn}1</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
