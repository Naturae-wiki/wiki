"""The same uniform expansion v = H r seen from two different galaxies: from either one,
every other galaxy recedes radially with a speed proportional to its distance.
Used by content/cosmology/homogeneous-universe/cosmological-principle.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/homogeneous-universe/hubble-flow-two-observers.py
"""

import random
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
H = 0.25       # expansion rate (arbitrary units): arrows show H times relative position
S = 34         # pixels per unit of distance
PANEL = 280    # width of one panel in pixels

# A fixed, slightly irregular 5 x 5 set of galaxies (positions in arbitrary units).
random.seed(3)
pos = [(i + random.uniform(-0.25, 0.25), j + random.uniform(-0.25, 0.25))
       for j in range(-2, 3) for i in range(-2, 3)]
iA = 2 * 5 + 2   # galaxy near (0, 0)
iB = 3 * 5 + 4   # galaxy near (2, 1)


def marker(k, kind, size):
    """Observer A is a red disc, observer B a blue square: shape and colour both differ."""
    x, y = k
    if kind == "A":
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{size}" fill="{RED}" stroke="#fff"/>'
    return (f'<rect x="{x - size:.1f}" y="{y - size:.1f}" width="{2 * size}" '
            f'height="{2 * size}" fill="{BLUE}" stroke="#fff"/>')


def panel(x0, obs, other):
    """One panel: velocities of all galaxies relative to the observer's galaxy."""
    i_obs = iA if obs == "A" else iB
    i_other = iB if obs == "A" else iA
    cx, cy = x0 + PANEL / 2, 150
    ox, oy = pos[i_obs]

    def px(x, y):
        return cx + S * x, cy - S * y

    out = [f'<text x="{cx:.0f}" y="22" text-anchor="middle" font-size="14">'
           f'velocities measured by {obs}</text>']
    for k, (x, y) in enumerate(pos):
        x1, y1 = px(x, y)
        x2, y2 = px(x + H * (x - ox), y + H * (y - oy))
        if k != i_obs and ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 > 4:
            out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                       'marker-end="url(#h)"/>')
        out.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="2.5"/>')
    out.append(marker(px(*pos[i_other]), other, 5))
    xo, yo = px(ox, oy)
    out.append(marker((xo, yo), obs, 8))
    color = RED if obs == "A" else BLUE
    out.append(f'<text x="{xo:.1f}" y="{yo + 24:.1f}" text-anchor="middle" font-size="13" '
               f'fill="{color}">observer {obs}</text>')
    return out


lines = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{2 * PANEL}" height="290" '
    f'viewBox="0 0 {2 * PANEL} 290" font-family="DejaVu Sans, sans-serif" '
    f'fill="{INK}" stroke="{INK}" stroke-width="1.3">',
    '<defs><marker id="h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" '
    f'markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{INK}" '
    'stroke="none"/></marker></defs>',
    *panel(0, "A", "B"),
    *panel(PANEL, "B", "A"),
    "</svg>",
    "",
]
# Each label is drawn twice: a white halo underneath, then the filled text on top.
svg = "\n".join(
    line.replace("<text ", '<text stroke="#fff" stroke-width="3" fill="#fff" ', 1)
    .replace(' fill="#2F5D7C"', "").replace(' fill="#8C3B2E"', "")
    + "\n" + line.replace("<text ", '<text stroke="none" ', 1)
    if line.startswith("<text ") else line
    for line in lines
)
Path(__file__).with_suffix(".svg").write_text(svg)
