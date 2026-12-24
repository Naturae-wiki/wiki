"""A ring of free test particles in a plane gravitational wave travelling toward the reader.

Each column is a phase of the wave; each row a polarization. A particle at x_j from the centre is
displaced by h_ij x_j / 2, with h+ (or hx) = H cos(phase). H is greatly exaggerated.
Used by content/relativity/gravitational-waves/linearized-gravity.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/gravitational-waves/ring-of-particles-polarizations.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 320
R, AMP, N = 40, 0.6, 12                           # ring radius (px), strain amplitude, particles
COLS = [150 + 112 * k for k in range(5)]          # centres of the columns
ROWS = [(94, "plus", RED), (226, "cross", BLUE)]
PHASES = ["0", "T/4", "T/2", "3T/4", "T"]


def displaced(kind, h, x, y):
    """Position of the particle at (x, y), y upward, when the strain is h."""
    if kind == "plus":
        return x + h * x / 2, y - h * y / 2
    return x + h * y / 2, y + h * x / 2


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
for cy, kind, color in ROWS:
    for k, cx in enumerate(COLS):
        h = AMP * cos(2 * pi * k / 4)
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" '
                   f'stroke-dasharray="1 4"/>')
        ring = [displaced(kind, h, R * cos(2 * pi * i / 48), R * sin(2 * pi * i / 48))
                for i in range(48)]
        pts = " ".join(f"{cx + x:.1f},{cy - y:.1f}" for x, y in ring)
        out.append(f'<polygon points="{pts}" fill="none" stroke="{color}" stroke-width="1.5"/>')
        dots = "".join(f"M{cx + x:.1f} {cy - y:.1f}h0" for x, y in ring[::48 // N])
        out.append(f'<path d="{dots}" stroke="{color}" stroke-width="7" stroke-linecap="round"/>')
# Axes, in the empty space at the left
out.append(f'<path d="M22 {ROWS[1][0] + 80}h30m-6 -3l6 3l-6 3M22 {ROWS[1][0] + 80}v-30m-3 6l3 -6l3 6" '
           f'fill="none" stroke="{INK}"/>')
out.append(f'<g font-style="italic"><text x="57" y="{ROWS[1][0] + 84}">x</text>'
           f'<text x="18" y="{ROWS[1][0] + 46}">y</text></g>')
for cy, kind, color in ROWS:
    sub = "+" if kind == "plus" else "×"
    out.append(f'<text x="14" y="{cy - 8}" fill="{color}" font-weight="bold">{kind}</text>')
    out.append(f'<text x="14" y="{cy + 12}" fill="{color}"><tspan font-style="italic">h</tspan>'
               f'<tspan dy="4">{sub}</tspan></text>')
out.append('<g text-anchor="middle">')
for cx, name in zip(COLS, PHASES):
    out.append(f'<text x="{cx}" y="22">t = {name}</text>')
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
