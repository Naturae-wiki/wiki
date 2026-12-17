"""Earth's layers to scale, and how density changes with depth.

Left: half of a cross-section through the Earth, drawn to scale, with the depths of the main
boundaries. The crust (5 to 70 km) is too thin to see at this scale and is drawn as the outline.
Right: approximate density against depth, after the Preliminary Reference Earth Model
(Dziewonski and Anderson, 1981), as piecewise-linear segments through a few rounded values; the
dashed line is the mean density, 5.51 g/cm^3.
Used by content/geophysics/solid-earth/earths-internal-structure.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geophysics/solid-earth/earth-layers-density.py
"""
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 345
R_EARTH = 6371.0
# (outer radius in km, fill colour, opacity, label) from the outside in.
LAYERS = [(6371, OCHRE, 0.25, "mantle"), (3480, RED, 0.35, "outer core (liquid)"),
          (1221, RED, 0.75, "inner core (solid)")]
# (depth in km, density in g/cm^3) for each segment; a new list starts after each jump.
SEGMENTS = [[(0, 2.9), (25, 2.9)],
            [(25, 3.38), (400, 3.54)],
            [(400, 3.72), (670, 3.99)],
            [(670, 4.38), (2891, 5.57)],
            [(2891, 9.90), (5150, 12.17)],
            [(5150, 12.76), (6371, 13.09)]]
MEAN = 5.51
# Right plot frame.
PX0, PX1, PY0, PY1 = 400, 640, 300, 30
RHO_MAX = 14.0


def px(rho):
    """Density -> pixel column."""
    return PX0 + rho / RHO_MAX * (PX1 - PX0)


def py(depth):
    """Depth -> pixel row (depth grows downwards)."""
    return PY1 + depth / R_EARTH * (PY0 - PY1)


def half_disk(cx, cy, r):
    """Path of the upper half of a disk of radius r centred at (cx, cy)."""
    return f"M{cx - r:.1f} {cy}A{r:.1f} {r:.1f} 0 0 1 {cx + r:.1f} {cy}Z"


def main():
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    # Left: to-scale half cross-section.
    cx, cy, scale = 180, 250, 165 / R_EARTH
    for r_km, color, op, _ in LAYERS:
        svg.append(f'<path d="{half_disk(cx, cy, r_km * scale)}" fill="{color}" fill-opacity="{op}" '
                   f'stroke="{INK}" stroke-width="{1.8 if r_km == 6371 else 1}"/>')
    # Labels inside the mantle and the outer core.
    for (r_out, _, _, name), r_in in zip(LAYERS[:2], [3480, 1221]):
        rm = (r_out + r_in) / 2 * scale
        svg.append(f'<text x="{cx}" y="{cy - rm + 4:.1f}" text-anchor="middle">{name}</text>')
    # The inner core is too small for its label: put it below, with a leader line.
    svg.append(f'<path d="M{cx - 12} {cy - 12}L{cx - 70} {cy + 22}" stroke="{INK}" stroke-width="0.8"/>'
               f'<text x="{cx - 72}" y="{cy + 34}" text-anchor="middle">{LAYERS[2][3]}</text>')
    svg.append(f'<path d="M{cx - 170} {cy}H{cx + 170}" stroke="{INK}"/>')
    for depth, r_km in [(0, 6371), (2890, 3480), (5150, 1221)]:
        x = cx + r_km * scale
        svg.append(f'<path d="M{x:.1f} {cy}v6" stroke="{INK}"/>'
                   f'<text x="{x:.1f}" y="{cy + 20}" text-anchor="middle" font-size="11">{depth}</text>')
    svg.append(f'<text x="{cx + 85}" y="{cy + 38}" text-anchor="middle" font-size="11">depth (km)</text>')
    svg.append(f'<text x="{cx}" y="{cy - 172}" text-anchor="middle" font-size="11">crust: the outline (5–70 km)</text>')
    # Right: density profile.
    svg.append(f'<path d="M{PX0} {PY1}V{PY0}H{PX1}" fill="none" stroke="{INK}"/>')
    for rho in range(0, 15, 2):
        svg.append(f'<path d="M{px(rho):.1f} {PY0}v4" stroke="{INK}"/>'
                   f'<text x="{px(rho):.1f}" y="{PY0 + 17}" text-anchor="middle" font-size="11">{rho}</text>')
    for d in range(0, 6001, 1000):
        svg.append(f'<path d="M{PX0} {py(d):.1f}h-4" stroke="{INK}"/>'
                   f'<text x="{PX0 - 7}" y="{py(d) + 4:.1f}" text-anchor="end" font-size="11">{d}</text>')
    svg.append(f'<text x="{(PX0 + PX1) / 2}" y="{PY0 + 31}" text-anchor="middle">density (g/cm³)</text>')
    svg.append(f'<text transform="translate({PX0 - 46} {(PY0 + PY1) / 2}) rotate(-90)" text-anchor="middle">'
               f'depth (km)</text>')
    for d in (2890, 5150):
        svg.append(f'<path d="M{PX0} {py(d):.1f}H{PX1}" stroke="{INK}" stroke-opacity="0.3" stroke-width="0.6"/>')
    svg.append(f'<path d="M{px(MEAN):.1f} {PY1}V{PY0}" stroke="{BLUE}" stroke-width="1.4" stroke-dasharray="5 4"/>')
    svg.append(f'<text x="{px(MEAN) + 4:.1f}" y="{PY1 + 10}" fill="{BLUE}" font-size="11">mean</text>')
    profile = "".join("M" + "L".join(f"{px(r):.1f} {py(d):.1f}" for d, r in seg) for seg in SEGMENTS)
    # Join the segments with thin vertical jumps so the profile reads as one line.
    svg.append(f'<path d="{profile}" fill="none" stroke="{RED}" stroke-width="2.4"/>')
    jumps = "".join(f"M{px(a[-1][1]):.1f} {py(a[-1][0]):.1f}L{px(b[0][1]):.1f} {py(b[0][0]):.1f}"
                    for a, b in zip(SEGMENTS, SEGMENTS[1:]))
    svg.append(f'<path d="{jumps}" fill="none" stroke="{RED}" stroke-width="1"/>')
    svg.append(f'<text x="{px(9.4):.1f}" y="{py(4000):.1f}" font-size="11" text-anchor="end">core</text>')
    svg.append(f'<text x="{px(3.0):.1f}" y="{py(1600):.1f}" font-size="11" text-anchor="end">mantle</text>')
    svg.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(svg) + "\n")


if __name__ == "__main__":
    main()
