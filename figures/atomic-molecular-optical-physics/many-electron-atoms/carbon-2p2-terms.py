"""Levels of the ground configuration 2p^2 of carbon: configuration, terms and fine structure.

Left: the single energy the configuration would have in the central field. Middle: the three LS
terms split by the electrostatic repulsion. Right: the 3P term magnified, split by the magnetic
interactions into J = 0, 1, 2; dashed marks show the Lande interval rule for the same total width.
Energies from the NIST Atomic Spectra Database, in cm^-1.
Used by content/atomic-molecular-optical-physics/many-electron-atoms/ls-coupling.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/many-electron-atoms/carbon-2p2-terms.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
P0, P1, P2, D2, S0 = 0.0, 16.417, 43.413, 10192.657, 21648.030
P = (P0 + 3 * P1 + 5 * P2) / 9                  # centre of the 3P term, weights 2J + 1
MEAN = (9 * P + 5 * D2 + S0) / 15               # centre of the whole configuration
print(f"3P centre {P:.2f}, configuration centre {MEAN:.0f}, "
      f"ratio {(S0 - D2) / (D2 - P):.3f}, intervals {P1 - P0:.2f}, {P2 - P1:.2f}")
W, H, TOP, BOT = 680, 320, 40, 280


def y(e):
    return BOT - e / 23000 * (BOT - TOP)


def fy(e):
    return BOT - 14 - e / 46 * 190


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">', f'<path d="M58 {TOP - 8}V{BOT}']
out[-1] += "".join(f"M58 {y(e):.1f}h-4" for e in range(0, 20001, 5000)) + '"/>'
out.append(f'<path d="M76 {y(MEAN):.1f}h72" stroke-width="2.4"/>')
for e, c in ((P, RED), (D2, BLUE), (S0, GREEN)):
    out.append(f'<path d="M150 {y(MEAN):.1f}L196 {y(e):.1f}" stroke-dasharray="2 4"/>')
    out.append(f'<path d="M198 {y(e):.1f}h80" stroke="{c}" stroke-width="2.4"/>')
out.append(f'<path d="M354 {y(P):.1f}L440 {fy(P2):.1f}M354 {y(P):.1f}L440 {fy(P0):.1f}" '
           f'stroke-dasharray="2 4"/>')
for e in (P0, P1, P2):
    out.append(f'<path d="M444 {fy(e):.1f}h84" stroke="{RED}" stroke-width="2.4"/>')
out.append(f'<path d="M540 {fy(P2 / 3):.1f}h36" stroke="{INK}" stroke-dasharray="4 3" '
           f'stroke-width="2"/>')
out.append("</g>")
out.append('<g text-anchor="end">')
for e in range(0, 20001, 5000):
    out.append(f'<text x="51" y="{y(e) + 4:.1f}">{e}</text>')
out.append("</g>")
out.append(f'<text x="10" y="18">energy (cm⁻¹)</text>')
out.append(f'<text x="76" y="{y(MEAN) + 18:.1f}">2p² (15)</text>')
for e, lab, c in ((P, "³P  (9)", RED), (D2, "¹D  (5)", BLUE), (S0, "¹S  (1)", GREEN)):
    out.append(f'<text x="286" y="{y(e) + 4:.1f}" fill="{c}">{lab}</text>')
out.append(f'<text x="112" y="{BOT + 26}" text-anchor="middle">central field</text>'
           f'<text x="238" y="{BOT + 26}" text-anchor="middle">+ repulsion</text>'
           f'<text x="486" y="{BOT + 26}" text-anchor="middle">+ magnetic interactions</text>')
out.append(f'<text x="444" y="{fy(P2) - 28:.1f}">³P magnified</text>')
for e, j in ((P0, 0), (P1, 1), (P2, 2)):
    out.append(f'<text x="448" y="{fy(e) - 6:.1f}">{it("J")} = {j}</text>'
               f'<text x="{526}" y="{fy(e) - 6:.1f}" text-anchor="end">{e:.1f}</text>')
out.append(f'<text x="582" y="{fy(P2 / 3) + 4:.1f}">{it("J")} = 1 by the</text>'
           f'<text x="582" y="{fy(P2 / 3) + 19:.1f}">interval rule</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
