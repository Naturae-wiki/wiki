"""Masses of the elementary particles of the Standard Model, on a logarithmic scale.

Each row is a family of particles; the marker shape gives the generation (circle first, square
second, triangle third), so the plot does not rely on colour. Masses are rounded values from the
Wikipedia articles "Standard Model" and "W and Z bosons". Neutrino masses are not known: they are
below about 1 eV, off the left edge, and are shown only by an arrow. Photon and gluons are massless.
Used by content/particle-physics/overview/particles-and-interactions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/particle-physics/overview/standard-model-masses.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 680, 260
# (row label, colour, [(symbol, mass in MeV, generation 1-3 or 0 for bosons)]).
ROWS = [("charged leptons", GREEN, [("e", 0.511, 1), ("μ", 105.7, 2), ("τ", 1780, 3)]),
        ("up-type quarks", RED, [("u", 1.9, 1), ("c", 1320, 2), ("t", 173500, 3)]),
        ("down-type quarks", OCHRE, [("d", 4.4, 1), ("s", 87, 2), ("b", 4240, 3)]),
        ("bosons", BLUE, [("W", 80370, 0), ("Z", 91190, 0), ("H", 125100, 0)])]
X0, X1 = 150, 660
LMIN, LMAX = -1, 6  # log10 of mass in MeV: 0.1 MeV to 1 TeV


def xpos(mev):
    return X0 + (math.log10(mev) - LMIN) / (LMAX - LMIN) * (X1 - X0)


def marker(x, y, gen, color):
    if gen == 1:
        return f'<circle cx="{x:.1f}" cy="{y}" r="6" fill="{color}"/>'
    if gen == 2:
        return f'<rect x="{x - 5.5:.1f}" y="{y - 5.5}" width="11" height="11" fill="{color}"/>'
    if gen == 3:
        return f'<path d="M{x:.1f} {y - 7}l6.5 11.5h-13z" fill="{color}"/>'
    return f'<path d="M{x:.1f} {y - 7}l7 7l-7 7l-7 -7z" fill="{color}"/>'


def main():
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    top, row = 40, 38
    yb = top + len(ROWS) * row
    for k in range(LMIN, LMAX + 1):
        x = X0 + (k - LMIN) / (LMAX - LMIN) * (X1 - X0)
        label = ["0.1 MeV", "1 MeV", "10 MeV", "100 MeV", "1 GeV", "10 GeV", "100 GeV", "1 TeV"][k - LMIN]
        svg.append(f'<path d="M{x:.1f} {top - 10}V{yb}" stroke="{INK}" stroke-opacity="0.15"/>'
                   f'<text x="{x:.1f}" y="{yb + 16}" text-anchor="middle" font-size="10.5">{label}</text>')
    svg.append(f'<path d="M{X0} {yb}H{X1}" stroke="{INK}"/>'
               f'<text x="{(X0 + X1) / 2}" y="{yb + 34}" text-anchor="middle">mass (logarithmic scale)</text>')
    for i, (name, color, parts) in enumerate(ROWS):
        y = top + i * row + row / 2
        svg.append(f'<text x="{X0 - 10}" y="{y + 4}" text-anchor="end">{name}</text>')
        for sym, m, gen in parts:
            x = xpos(m)
            # W, Z and H crowd together: spread their labels sideways.
            dx, anchor = {"W": (-9, "end"), "H": (9, "start")}.get(sym, (0, "middle"))
            svg.append(marker(x, y, gen, color) +
                       f'<text x="{x + dx:.1f}" y="{y - 12}" text-anchor="{anchor}" font-size="12" '
                       f'font-weight="bold">{sym}</text>')
    svg.append(f'<path d="M{X0 + 60} {top - 18}h-52" stroke="{GREEN}" stroke-width="1.5"/>'
               f'<path d="M{X0 + 4} {top - 18}l8 -4v8z" fill="{GREEN}"/>'
               f'<text x="{X0 + 66}" y="{top - 14}" font-size="11">neutrinos: below about 1 eV, '
               f'far off this scale</text>')
    for lx, gen, text in [(440, 1, "1st generation"), (560, 2, "2nd"), (610, 3, "3rd")]:
        svg.append(marker(lx, 12, gen, INK) + f'<text x="{lx + 10}" y="16" font-size="10.5">{text}</text>')
    svg.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(svg) + "\n")


if __name__ == "__main__":
    main()
