"""Electric charge: transfer by rubbing, and quantization.

Left: a glass rod and a silk cloth before and after rubbing. Electrons (e) move from the glass to
the silk; the glass ends at +Q, the silk at -Q, and the total stays zero.
Right: illustrative oil-drop style measurements (not real data). Each drop's charge, in units of
the elementary charge e, falls on a whole number apart from a small measurement scatter.
Used by content/electromagnetism/electrostatics-in-vacuum/electric-charge.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electrostatics-in-vacuum/charge-transfer-and-quantization.py
"""
import random
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 270
# Right plot frame (pixels) and ranges.
X0, X1, Y0, Y1 = 380, 640, 230, 20
N_DROPS, Q_MAX = 20, 7.3


def qy(q):
    """Right plot: charge in units of e -> pixel row."""
    return Y0 - q / Q_MAX * (Y0 - Y1)


def dx(i):
    """Right plot: drop number (1..N_DROPS) -> pixel column."""
    return X0 + 12 + (i - 1) / (N_DROPS - 1) * (X1 - X0 - 24)


def panel(y, title, signs):
    """One row of the left panel: the rod (solid) and the cloth (dashed), with their charges."""
    out = [f'<text x="160" y="{y - 30}" text-anchor="middle">{title}</text>',
           f'<text x="75" y="{y - 8}" text-anchor="middle" fill="{BLUE}" font-size="11">glass</text>',
           f'<text x="245" y="{y - 8}" text-anchor="middle" fill="{RED}" font-size="11">silk</text>',
           f'<rect x="10" y="{y}" width="130" height="32" fill="none" stroke="{BLUE}" stroke-width="1.6"/>',
           f'<rect x="185" y="{y - 3}" width="120" height="38" fill="none" stroke="{RED}" '
           f'stroke-width="1.6" stroke-dasharray="6 3"/>']
    if signs:
        for k in range(5):
            out.append(f'<text x="{25 + 25 * k}" y="{y + 22}" text-anchor="middle" fill="{BLUE}" '
                       f'font-size="16">+</text>')
            out.append(f'<text x="{202 + 21.5 * k:.1f}" y="{y + 22}" text-anchor="middle" fill="{RED}" '
                       f'font-size="18">−</text>')
    return out


def main():
    rng = random.Random(3)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    # Left panel.
    svg += panel(70, "before: total charge 0", False)
    svg += panel(185, "after: +Q and −Q, total still 0", True)
    svg.append(f'<path d="M143 201H178M171 197l7 4l-7 4" fill="none" stroke="{INK}" stroke-width="1.4"/>')
    svg.append('<text x="160" y="194" text-anchor="middle" font-size="11">e</text>')
    # Right panel: axes, a faint line at each whole multiple of e, ticks and labels.
    grid = "".join(f"M{X0} {qy(k):.1f}H{X1}" for k in range(1, 8))
    svg.append(f'<path d="{grid}" stroke="{INK}" stroke-opacity="0.3" stroke-width="0.6"/>')
    svg.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
    for k in range(8):
        svg.append(f'<text x="{X0 - 8}" y="{qy(k) + 4:.1f}" text-anchor="end">{k}</text>')
    for i in (1, 10, 20):
        svg.append(f'<path d="M{dx(i):.1f} {Y0}v4" stroke="{INK}"/>'
                   f'<text x="{dx(i):.1f}" y="{Y0 + 18}" text-anchor="middle">{i}</text>')
    svg.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 36}" text-anchor="middle" font-size="13">drop number</text>')
    svg.append(f'<text transform="translate({X0 - 32} {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle" '
               f'font-size="13">charge / e</text>')
    dots = []
    for i in range(1, N_DROPS + 1):
        q = rng.randint(1, 6) + rng.gauss(0, 0.06)
        dots.append(f'<circle cx="{dx(i):.1f}" cy="{qy(q):.1f}" r="3.5"/>')
    svg.append(f'<g fill="{BLUE}">' + "".join(dots) + "</g>")
    svg.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(svg) + "\n")


if __name__ == "__main__":
    main()
