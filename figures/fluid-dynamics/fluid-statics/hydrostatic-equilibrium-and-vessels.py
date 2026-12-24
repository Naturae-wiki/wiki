"""Hydrostatic pressure: the balance of a slab of fluid, and connected vessels.

Left: the three vertical forces on a slab of resting fluid; the arrow lengths add up to zero
(push from below = push from above + weight). Right: three connected vessels of different shape
filled with water to the same level; the dashed lines of equal pressure are horizontal, and the
pressures written beside them are computed from p = p0 + rho g h.
Used by content/fluid-dynamics/fluid-statics/hydrostatic-pressure.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/fluid-dynamics/fluid-statics/hydrostatic-equilibrium-and-vessels.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 312
RHO, G, P0 = 1000.0, 9.81, 101325.0     # water, gravity, standard atmosphere (SI)
TOP, PX_PER_M = 62, 20                  # pixel row of the free surface, pixels per metre of depth
FILL = f'fill="{BLUE}" fill-opacity="0.16"'

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def arrow(x, y, dy, color, width=2.5):
    """Vertical arrow from pixel row y, of signed length dy (positive is down)."""
    s = 1 if dy > 0 else -1
    tip = y + dy
    return (f'<path d="M{x} {y}V{tip - 8 * s}" stroke="{color}" stroke-width="{width}"/>'
            f'<path d="M{x} {tip}l-5 {-10 * s}h10z" fill="{color}"/>')


def text(x, y, s, extra=""):
    return f'<text x="{x}" y="{y}"{extra}>{s}</text>'


# --- Left: slab in equilibrium ---
above, weight = 44, 30
below = above + weight                  # equilibrium
s0, s1 = 138, 188                       # pixel rows of the top and bottom of the slab
out.append(f'<rect x="44" y="{TOP}" width="196" height="208" {FILL}/>')
out.append(f'<path d="M44 44V270H240V44M44 {TOP}H240" fill="none" stroke="{INK}" stroke-width="1.5"/>')
out.append(f'<rect x="66" y="{s0}" width="84" height="{s1 - s0}" fill="{BLUE}" fill-opacity="0.3" '
           f'stroke="{BLUE}" stroke-width="1.5"/>')
out.append(arrow(90, s0 - above, above, INK))
out.append(arrow(90, s1 + below, -below, INK))
out.append(arrow(126, s0 + 10, weight, RED))
out.append(text(99, 110, "push from above"))
out.append(text(99, 126, "p(z + dz) A"))
out.append(text(156, 160, "weight", f' fill="{RED}"'))
out.append(text(156, 177, "ρ g A dz", f' fill="{RED}"'))
out.append(text(99, 226, "push from below"))
out.append(text(99, 242, "p(z) A"))
out.append(arrow(24, 270, -200, INK, 1.2))
out.append(text(12, 80, "z"))
out.append(text(142, 26, "Forces on a slab at rest", ' text-anchor="middle" font-size="15"'))

# --- Right: connected vessels ---
bottom, joint = TOP + 11.5 * PX_PER_M - 22, TOP + 9 * PX_PER_M
vessels = [  # left and right pixel columns at the surface, then at the joint with the channel
    (300, 340, 300, 340), (362, 458, 396, 424), (506, 536, 466, 496)]
x_left, x_right = 300, 496
path = f"M{x_left} {TOP}"
for i, (a, b, c, d) in enumerate(vessels):
    path += (f"M{a} {TOP}" if i == 0 else f"L{c} {joint}L{a} {TOP}") + f"H{b}L{d} {joint}"
path += f"V{bottom}H{x_left}Z"
out.append(f'<path d="{path}" {FILL}/>')
walls = (f"M300 44V{bottom}H496V{joint}L540.0 44M340 44V{joint}H396L358.6 44"
         f"M461.4 44L424 {joint}H466L510.0 44")
out.append(f'<path d="{walls}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
for a, b, *_ in vessels:
    out.append(f'<path d="M{a} {TOP}H{b}" stroke="{INK}" stroke-width="1.5"/>')


def inside(depth):
    """Horizontal stretches of water at a given depth, as pixel columns."""
    f = depth * PX_PER_M / (joint - TOP)
    if f >= 1:
        return [(x_left, x_right)]
    return [(a + f * (c - a), b + f * (d - b)) for a, b, c, d in vessels]


for depth in (0, 5, 10):
    y = TOP + depth * PX_PER_M
    p = P0 + RHO * G * depth
    if depth:
        d = "".join(f"M{a:.1f} {y}H{b:.1f}" for a, b in inside(depth))
        out.append(f'<path d="{d}" stroke="{RED}" stroke-width="2" stroke-dasharray="6 4"/>')
    out.append(text(556, y - 2, f"h = {depth} m"))
    out.append(text(556, y + 15, f"{p / 1000:.1f} kPa"))
out.append(text(430, 26, "Same depth, same pressure", ' text-anchor="middle" font-size="15"'))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
