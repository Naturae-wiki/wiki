"""Isobars with A = 14. Left: atomic mass-energies relative to the ground state of nitrogen-14.
Right: the same states after removing the Coulomb energy and the neutron-hydrogen mass difference,
with the Coulomb energy taken as b Z(Z-1) and b fixed by the carbon-nitrogen pair.
Used by content/nuclear-physics/nuclear-force/nuclear-isospin.md.

Writes a small hand-built SVG next to this script.
Run: python figures/nuclear-physics/nuclear-force/isobar-triplet-a14.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 700, 330
# Atomic mass excesses in MeV (AME2020); 14N* is the 0+ level at 2.313 MeV.
C14, N14, O14, NX = 3.0199, 2.8634, 8.0078, 2.8634 + 2.3128
N_H = 8.0713 - 7.2890                      # neutron minus hydrogen atom
B = (NX - C14 + N_H) / 12                  # Z(Z-1) grows by 12 from Z = 6 to Z = 7


def strip(mass, z):
    """Remove the Coulomb energy and the n-H difference, relative to Z = 7."""
    return mass - B * (z * (z - 1) - 42) + N_H * (z - 7)


raw = [(C14, 6, 1), (N14, 7, 0), (NX, 7, 1), (O14, 8, 1)]
Y0, Y1, EMAX = 262, 44, 5.6


def y(en):
    return Y0 - en / EMAX * (Y0 - Y1)


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for left, title, f in ((56, "Measured", lambda m, z: m), (396, "Coulomb energy and n−p difference removed", strip)):
    o.append(f'<text x="{left - 6}" y="20" font-weight="bold">{title}</text>')
    o.append(f'<path d="M{left} {Y1 - 8}V{Y0 + 8}' + "".join(f"M{left} {y(v):.1f}h-4" for v in range(6))
             + f'" fill="none" stroke="{INK}"/>')
    for v in range(6):
        o.append(f'<text x="{left - 8}" y="{y(v) + 4:.1f}" text-anchor="end">{v}</text>')
    for m, z, t in raw:
        en = f(m, z) - f(N14, 7)
        xc = left + 50 + (z - 6) * 92
        col, dash = (RED, "") if t else (BLUE, ' stroke-dasharray="6 3"')
        o.append(f'<path d="M{xc - 32} {y(en):.1f}h64" stroke="{col}" stroke-width="3"{dash}/>')
        o.append(f'<text x="{xc}" y="{y(en) - 7:.1f}" text-anchor="middle" fill="{col}">{en:.2f}</text>')
        o.append(f'<text x="{xc}" y="{y(en) + 16:.1f}" text-anchor="middle" fill="{col}" font-size="11">'
                 f'{"0⁺, T = 1" if t else "1⁺, T = 0"}</text>')
        print(title, z, t, round(en, 3))
    for z, s in ((6, "¹⁴C"), (7, "¹⁴N"), (8, "¹⁴O")):
        o.append(f'<text x="{left + 50 + (z - 6) * 92}" y="{Y0 + 36}" text-anchor="middle" font-size="14">{s}</text>')
        o.append(f'<text x="{left + 50 + (z - 6) * 92}" y="{Y0 + 54}" text-anchor="middle" font-size="11">'
                 f'T₃ = {"−1" if z == 6 else z - 7 if z == 7 else "+1"}</text>')
o.append(f'<text transform="translate(18 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">energy above ¹⁴N (MeV)</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
