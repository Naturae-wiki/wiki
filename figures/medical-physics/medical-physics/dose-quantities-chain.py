"""The chain of dose quantities, and the radiation weighting factors that link two of them.

Top: from the energy carried by the radiation field to the effective dose. Kerma and absorbed dose
are physical quantities in gray; equivalent and effective dose are protection quantities in
sievert, obtained by multiplying by weighting factors.
Bottom: radiation weighting factors w_R from ICRP Publication 103 (2007). For neutrons w_R is a
continuous function of energy; the bar shows its range, about 2.5 to 20.
Used by content/medical-physics/medical-physics/radiation-dosimetry.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/medical-physics/medical-physics/dose-quantities-chain.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 720, 330
# (title, unit, colour) of each box in the chain.
BOXES = [("fluence", "particles/m²", INK), ("kerma", "Gy", BLUE), ("absorbed dose", "Gy", BLUE),
         ("equivalent dose", "Sv", RED), ("effective dose", "Sv", RED)]
ARROWS = ["energy given to\ncharged particles", "energy kept\nlocally", "× w_R\n(radiation)",
          "× w_T, summed\n(tissues)"]
# (radiation, low w_R, high w_R) as in ICRP 103.
FACTORS = [("photons", 1, 1), ("electrons, muons", 1, 1), ("protons", 2, 2),
           ("neutrons", 2.5, 20), ("alpha particles", 20, 20)]


def main():
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    bw, bh, gap, y0 = 116, 46, 29, 22
    for i, (name, unit, color) in enumerate(BOXES):
        x = 10 + i * (bw + gap)
        dash = ' stroke-dasharray="5 3"' if unit == "Sv" else ""
        svg.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="{bh}" rx="6" fill="{color}" '
                   f'fill-opacity="0.12" stroke="{color}" stroke-width="1.5"{dash}/>'
                   f'<text x="{x + bw / 2}" y="{y0 + 19}" text-anchor="middle" font-size="11.5">{name}</text>'
                   f'<text x="{x + bw / 2}" y="{y0 + 36}" text-anchor="middle" font-weight="bold">{unit}</text>')
        if i < len(ARROWS):
            xa = x + bw + 2
            svg.append(f'<path d="M{xa} {y0 + bh / 2}h{gap - 6}" stroke="{INK}" stroke-width="1.3"/>'
                       f'<path d="M{xa + gap - 4} {y0 + bh / 2}l-7 -4v8z" fill="{INK}"/>')
            for k, line in enumerate(ARROWS[i].split("\n")):
                svg.append(f'<text x="{xa + gap / 2 - 2}" y="{y0 + bh + 18 + 13 * k}" '
                           f'text-anchor="middle" font-size="10.5">{line}</text>')
    svg.append(f'<text x="{10 + 1.5 * bw + gap}" y="{y0 + bh + 52}" text-anchor="middle" font-size="11" '
               f'fill="{BLUE}">physical quantities (solid boxes)</text>'
               f'<text x="{10 + 4 * bw + 3.5 * gap}" y="{y0 + bh + 52}" text-anchor="middle" font-size="11" '
               f'fill="{RED}">protection quantities (dashed)</text>')
    # Bar chart of w_R.
    x0, x1, top, row = 160, 680, 175, 24
    scale = (x1 - x0) / 20
    svg.append(f'<text x="{W / 2}" y="{top - 14}" text-anchor="middle">radiation weighting factor w_R '
               f'(ICRP 103)</text>')
    for j, (name, lo, hi) in enumerate(FACTORS):
        y = top + j * row
        svg.append(f'<text x="{x0 - 8}" y="{y + 13}" text-anchor="end">{name}</text>')
        if lo == hi:
            svg.append(f'<rect x="{x0}" y="{y + 3}" width="{hi * scale:.1f}" height="14" fill="{OCHRE}"/>'
                       f'<text x="{x0 + hi * scale + 5:.1f}" y="{y + 14}" font-size="11">{hi:g}</text>')
        else:
            svg.append(f'<rect x="{x0}" y="{y + 3}" width="{lo * scale:.1f}" height="14" fill="{OCHRE}"/>'
                       f'<rect x="{x0 + lo * scale:.1f}" y="{y + 3}" width="{(hi - lo) * scale:.1f}" height="14" '
                       f'fill="{OCHRE}" fill-opacity="0.3" stroke="{OCHRE}"/>'
                       f'<text x="{x0 + 5 * scale:.1f}" y="{y + 14}" font-size="11">2.5 to about 20, '
                       f'depending on energy</text>')
    yb = top + len(FACTORS) * row + 4
    svg.append(f'<path d="M{x0} {top}V{yb}H{x1}" fill="none" stroke="{INK}"/>')
    for v in range(0, 21, 5):
        svg.append(f'<path d="M{x0 + v * scale:.1f} {yb}v4" stroke="{INK}"/>'
                   f'<text x="{x0 + v * scale:.1f}" y="{yb + 16}" text-anchor="middle" font-size="11">{v}</text>')
    svg.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(svg) + "\n")


if __name__ == "__main__":
    main()
