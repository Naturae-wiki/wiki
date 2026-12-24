"""Spin, parity and C-parity of a quark-antiquark pair, J^PC, for L = 0, 1, 2.

Grid with orbital angular momentum L across and total quark spin S down. Each cell lists the
values of J allowed by angular momentum addition with P = (-1)^(L+1) and C = (-1)^(L+S), as
computed below. The bottom line lists the J^PC with J <= 2 that no quark-antiquark state reaches
(the "exotic" combinations); these are found by the script, not typed in.
Used by content/particle-physics/symmetries/charge-conjugation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/particle-physics/symmetries/meson-jpc-states.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 290
LETTERS = "SPD"
X0, Y0, CW, CH = 110, 56, 176, 82
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
EXAMPLES = {(0, 0): "π⁰, η", (0, 1): "ρ⁰, ω, J/ψ"}  # neutral mesons of each L = 0 term


def sign(x):
    return "+" if x > 0 else "−"


def states(L, S):
    """(J, P, C) of the quark-antiquark states with orbital L and spin S."""
    return [(J, (-1) ** (L + 1), (-1) ** (L + S)) for J in range(abs(L - S), L + S + 1)]


reached = set()
for L in range(4):          # L up to 3 is enough to reach every J <= 2 that can be reached
    for S in (0, 1):
        reached.update(states(L, S))
exotic = [(J, P, C) for J in range(3) for P in (1, -1) for C in (1, -1)
          if (J, P, C) not in reached]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'text-anchor="middle">']
out.append(f'<text x="{W // 2}" y="20" font-size="13">Quark-antiquark states: '
           f'P = (−1)ᴸ⁺¹, C = (−1)ᴸ⁺ˢ</text>')
for L in range(3):
    out.append(f'<text x="{X0 + L * CW + CW // 2}" y="{Y0 - 8}">L = {L}</text>')
for S in (0, 1):
    out.append(f'<text x="{X0 - 40}" y="{Y0 + S * CH + CH // 2 + 4}">S = {S}</text>')
    for L in range(3):
        x, y = X0 + L * CW, Y0 + S * CH
        st = states(L, S)
        c = st[0][2]
        color, dash = (BLUE, "") if c > 0 else (RED, ' stroke-dasharray="6 3"')
        out.append(f'<rect x="{x + 4}" y="{y + 4}" width="{CW - 8}" height="{CH - 8}" '
                   f'fill="none" stroke="{color}" stroke-width="2"{dash}/>')
        terms = ", ".join(f"{str(2 * S + 1).translate(SUP)}{LETTERS[L]}{str(J).translate(SUB)}"
                          for J, _, _ in st)
        jpc = ", ".join(f"{J}{sign(P)}{sign(C)}" for J, P, C in st)
        out.append(f'<text x="{x + CW // 2}" y="{y + 26}">{terms}</text>')
        out.append(f'<text x="{x + CW // 2}" y="{y + 46}" font-weight="bold" fill="{color}">'
                   f'{jpc}</text>')
        if (L, S) in EXAMPLES:
            out.append(f'<text x="{x + CW // 2}" y="{y + 66}" font-size="11">'
                       f'{EXAMPLES[(L, S)]}</text>')

ly = Y0 + 2 * CH + 24
out.append(f'<g text-anchor="start"><rect x="110" y="{ly - 10}" width="24" height="13" '
           f'fill="none" stroke="{BLUE}" stroke-width="2"/><text x="142" y="{ly + 1}">C = +1</text>'
           f'<rect x="260" y="{ly - 10}" width="24" height="13" fill="none" stroke="{RED}" '
           f'stroke-width="2" stroke-dasharray="6 3"/><text x="292" y="{ly + 1}">C = −1</text>'
           f'<text x="410" y="{ly + 1}">entries are J, P, C</text></g>')
ex = ", ".join(f"{J}{sign(P)}{sign(C)}" for J, P, C in exotic)
out.append(f'<text x="{W // 2}" y="{ly + 30}" fill="{OCHRE}">never reached by a quark and an '
           f'antiquark (J ≤ 2): {ex}</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print("exotic:", exotic)
