"""The mean speed theorem in the graphical form used by Nicole Oresme.

Left: speed against time for a body accelerating uniformly from rest to a final speed v (the
triangle), and for a body moving at the constant speed v/2 for the same time (the rectangle).
The distance is the area under each line, and the two areas are equal: the part of the triangle
above the rectangle (shaded) matches the part of the rectangle outside the triangle (hatched).
Right: a timeline of the figures named on the page, with approximate dates.
Used by content/history-and-philosophy-of-physics/history-of-physics/ancient-and-medieval-physics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/history-and-philosophy-of-physics/history-of-physics/oresme-mean-speed.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330
# Left plot: origin, width (time t) and height (speed v) in pixels.
X0, Y0, TW, VH = 50, 270, 230, 200
# Timeline: (year, label); negative years are BC. Approximate dates of activity.
EVENTS = [(-340, "Aristotle"), (-250, "Archimedes"), (150, "Ptolemy"), (530, "Philoponus"),
          (1020, "Ibn Sina, Ibn al-Haytham"), (1335, "Merton calculators"), (1350, "Buridan, Oresme")]
T0, T1 = -400, 1500
LX, LY0, LY1 = 470, 40, 290


def ty(year):
    """Year -> pixel row on the vertical timeline."""
    return LY0 + (year - T0) / (T1 - T0) * (LY1 - LY0)


def main():
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
           '<defs><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" '
           f'patternTransform="rotate(45)"><path d="M0 0V6" stroke="{BLUE}" stroke-width="1.2"/></pattern></defs>']
    xm, ym = X0 + TW / 2, Y0 - VH / 2      # middle of the time span, and the height v/2
    # Shaded: triangle above v/2 (gain). Hatched: rectangle above the triangle's line (loss).
    svg.append(f'<path d="M{xm} {ym}L{X0 + TW} {Y0 - VH}L{X0 + TW} {ym}Z" fill="{RED}" fill-opacity="0.3"/>')
    svg.append(f'<path d="M{X0} {Y0}L{xm} {ym}L{X0} {ym}Z" fill="url(#hatch)"/>')
    svg.append(f'<path d="M{X0} {Y0}L{X0 + TW} {Y0 - VH}" stroke="{RED}" stroke-width="2.2"/>')
    svg.append(f'<path d="M{X0} {ym}H{X0 + TW}V{Y0}" fill="none" stroke="{BLUE}" stroke-width="2.2" '
               f'stroke-dasharray="7 4"/>')
    svg.append(f'<path d="M{X0} {Y0 - VH - 20}V{Y0}H{X0 + TW + 25}" fill="none" stroke="{INK}"/>')
    svg.append(f'<text x="{X0 + TW + 30}" y="{Y0 + 4}">time</text>')
    svg.append(f'<text x="{X0 - 6}" y="{Y0 - VH - 26}" text-anchor="start">speed</text>')
    svg.append(f'<text x="{X0 - 6}" y="{Y0 - VH + 4}" text-anchor="end">v</text>'
               f'<path d="M{X0} {Y0 - VH}h-4" stroke="{INK}"/>')
    svg.append(f'<text x="{X0 - 6}" y="{ym + 4}" text-anchor="end">v/2</text>')
    svg.append(f'<text x="{X0 + TW}" y="{Y0 + 18}" text-anchor="middle">t</text>')
    svg.append(f'<text x="{X0 + TW - 100}" y="{Y0 - VH + 20}" fill="{RED}" text-anchor="end">uniform acceleration</text>')
    svg.append(f'<text x="{X0 + 60}" y="{Y0 - 20}" fill="{BLUE}">constant speed v/2</text>')
    svg.append(f'<text x="{X0 + TW / 2 + 10}" y="{H - 8}" text-anchor="middle" font-size="11">'
               f'equal areas: equal distances</text>')
    # Timeline.
    svg.append(f'<path d="M{LX} {LY0}V{LY1}" stroke="{INK}" stroke-width="1.4"/>')
    for year in (-400, 0, 500, 1000, 1500):
        label = f"{-year} BC" if year < 0 else ("0" if year == 0 else f"{year} AD")
        svg.append(f'<path d="M{LX} {ty(year):.1f}h-5" stroke="{INK}"/>'
                   f'<text x="{LX - 9}" y="{ty(year) + 4:.1f}" text-anchor="end" font-size="11">{label}</text>')
    last = -100.0
    for year, name in EVENTS:
        y = ty(year)
        ly = max(y, last + 16)          # keep labels from overlapping
        last = ly
        svg.append(f'<circle cx="{LX}" cy="{y:.1f}" r="3.5" fill="{RED}"/>'
                   f'<path d="M{LX + 4} {y:.1f}L{LX + 14} {ly:.1f}" stroke="{INK}" stroke-width="0.6"/>'
                   f'<text x="{LX + 18}" y="{ly + 4:.1f}" font-size="11">{name}</text>')
    svg.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(svg) + "\n")


if __name__ == "__main__":
    main()
