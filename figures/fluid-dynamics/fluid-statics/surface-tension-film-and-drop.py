"""Surface tension: soap film on a wire frame, and force balance on half a drop.

Left: a film on a U-shaped frame closed by a sliding wire of length L. Moving the wire by dx adds
an area 2 L dx (the film has two faces), so the film pulls with a force 2 gamma L. Right: the left
half of a spherical drop. Across the cut, the surface of the other half pulls on the rim and the
excess pressure of the liquid pushes on the disc. Arrow lengths are computed so that the two
balance: the rim arrows and the disc arrows have the same total length.
Used by content/fluid-dynamics/fluid-statics/surface-tension.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/fluid-dynamics/fluid-statics/surface-tension-film-and-drop.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 312


def arrow(x, y, dx, color, width=2.5):
    """Horizontal arrow of signed length dx."""
    s = 1 if dx > 0 else -1
    return (f'<path d="M{x:.1f} {y:.1f}h{dx - 8 * s:.1f}" stroke="{color}" stroke-width="{width}"/>'
            f'<path d="M{x + dx:.1f} {y:.1f}l{-10 * s} -5v10z" fill="{color}"/>')


def text(x, y, s, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}"{extra}>{s}</text>'


MID = ' text-anchor="middle"'
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: film on a frame ---
xf, xw, dx, yt, yb = 40, 170, 32, 76, 216     # frame end, wire, displacement, top and bottom rails
out.append(text(150, 26, "Soap film on a wire frame", MID + ' font-size="15"'))
out.append(f'<rect x="{xf}" y="{yt}" width="{xw - xf}" height="{yb - yt}" fill="{BLUE}" fill-opacity="0.22"/>')
out.append(f'<rect x="{xw}" y="{yt}" width="{dx}" height="{yb - yt}" fill="{BLUE}" fill-opacity="0.08" '
           f'stroke="{BLUE}" stroke-dasharray="5 4"/>')
out.append(f'<path d="M262 {yt}H{xf}V{yb}H262" fill="none" stroke="{INK}" stroke-width="4"/>')
out.append(f'<path d="M{xw} {yt - 10}V{yb + 10}" stroke="{INK}" stroke-width="5"/>')
yc = (yt + yb) / 2
out.append(arrow(xw - 3, yc, -62, RED))
out.append(arrow(xw + 3, yc, 62, INK))
out.append(text(76, yc - 14, "film: 2γL", f' fill="{RED}"'))
out.append(text(242, yc + 5, "F"))
out.append(text(xw + dx / 2, yt - 12, "dx", MID))
out.append(text(52, yb - 12, "film (two faces)"))
out.append(text(150, 256, "new area: 2 L dx", MID))
out.append(text(150, 276, "work: F dx = γ · 2 L dx", MID))
out.append(f'<path d="M22 {yt}V{yb}M18 {yt}h8M18 {yb}h8" stroke="{INK}"/>')
out.append(f'<rect x="14" y="{yc - 10}" width="16" height="20" fill="#fff"/>')
out.append(text(22, yc + 5, "L", MID))

# --- Right: half a drop ---
cx, cy, r, rx = 466, 146, 78, 20              # centre of the cut disc, drop radius, disc half-width
out.append(text(484, 26, "Left half of a drop", MID + ' font-size="15"'))
out.append(f'<path d="M{cx} {cy - r}A{r} {r} 0 0 0 {cx} {cy + r}A{rx} {r} 0 0 0 {cx} {cy - r}Z" '
           f'fill="{BLUE}" fill-opacity="0.14" stroke="{INK}" stroke-width="1.5"/>')
out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{r}" fill="{BLUE}" fill-opacity="0.24" '
           f'stroke="{INK}" stroke-width="1.5"/>')
rim = 46                                       # length of each rim arrow
angles = [90, 42, 0, -42, -90]                 # points on the near side of the rim
for a in angles:
    out.append(arrow(cx + rx * cos(a * pi / 180), cy - r * sin(a * pi / 180), rim, RED))
rows = (-42, -14, 14, 42)                      # heights of the pressure arrows on the disc
push = len(angles) * rim / len(rows)           # same total length as the rim arrows
for dy in rows:
    out.append(arrow(cx, cy + dy, -push, BLUE))
out.append(text(cx + 76, cy - r + 1, "surface pulls", f' fill="{RED}"'))
out.append(text(cx + 76, cy - r + 18, "on the rim", f' fill="{RED}"'))
out.append(text(cx - 176, cy - 4, "pressure", f' fill="{BLUE}"'))
out.append(text(cx - 176, cy + 13, "pushes on", f' fill="{BLUE}"'))
out.append(text(cx - 176, cy + 30, "the disc", f' fill="{BLUE}"'))
out.append(text(484, 256, "balance: Δp · πR² = γ · 2πR", MID))
out.append(text(484, 276, "so Δp = 2γ/R", MID))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
