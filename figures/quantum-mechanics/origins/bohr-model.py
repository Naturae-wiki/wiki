"""Bohr model of hydrogen: orbits to scale and energy-level diagram.

Left: orbits n = 1, 2, 3 with radii n^2 a0. Right: levels E_n = -13.6 eV / n^2 with the first
jumps of the Lyman, Balmer and Paschen series.
Used by content/quantum-mechanics/origins/bohr-model.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/origins/bohr-model.py
"""
from math import cos, pi, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
RY = 13.6057                # Rydberg energy, eV
W, H = 700, 360
CX, CY, A0 = 142, 176, 14.5  # centre of the orbits, pixels per Bohr radius


def ey(e):                  # energy -> pixel row
    return 40 - e / 14 * 296


def down(x, y1, y2, col, dash):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x} {y1:.1f}V{y2 - 6:.1f}" stroke="{col}" stroke-width="1.8"{d}/>'
            f'<polygon points="{x},{y2:.1f} {x - 3.5},{y2 - 7:.1f} {x + 3.5},{y2 - 7:.1f}" fill="{col}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# --- Left: orbits ---
for n in (1, 2, 3):
    out.append(f'<circle cx="{CX}" cy="{CY}" r="{n * n * A0}" fill="none" stroke="{INK}"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="4" fill="{RED}"/>')
a = radians(-35)
xa, ya = CX + 9 * A0 * cos(a), CY + 9 * A0 * sin(a)
xb, yb = CX + 4 * A0 * cos(a), CY + 4 * A0 * sin(a)
hx, hy = xb + 13 * cos(a), yb + 13 * sin(a)
out.append(f'<path d="M{xa:.1f} {ya:.1f}L{hx:.1f} {hy:.1f}" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="7 4"/>')
tx, ty = xb + 6 * cos(a), yb + 6 * sin(a)
out.append(f'<polygon points="{tx:.1f},{ty:.1f} {hx - 4 * sin(a):.1f},{hy + 4 * cos(a):.1f} '
           f'{hx + 4 * sin(a):.1f},{hy - 4 * cos(a):.1f}" fill="{BLUE}"/>')
for x, y, f in ((xa, ya, "white"), (xb, yb, BLUE)):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{f}" stroke="{BLUE}" stroke-width="1.5"/>')
# photon: wavy arrow leaving the middle of the jump to the lower right
mx, my, b = (xa + xb) / 2, (ya + yb) / 2, radians(22)
pts = []
for k in range(61):
    s, w = k, 5 * sin(2 * pi * k / 15)
    pts.append(f"{mx + s * cos(b) - w * sin(b):.1f},{my + s * sin(b) + w * cos(b):.1f}")
out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{BLUE}" stroke-width="1.5"/>')
qx, qy = mx + 70 * cos(b), my + 70 * sin(b)
out.append(f'<polygon points="{qx:.1f},{qy:.1f} {qx - 10 * cos(b) - 4 * sin(b):.1f},{qy - 10 * sin(b) + 4 * cos(b):.1f} '
           f'{qx - 10 * cos(b) + 4 * sin(b):.1f},{qy - 10 * sin(b) - 4 * cos(b):.1f}" fill="{BLUE}"/>')
out.append(f'<text x="{qx + 4:.0f}" y="{qy + 4:.0f}" fill="{BLUE}">photon</text>'
           f'<text x="{qx + 4:.0f}" y="{qy + 19:.0f}" fill="{BLUE}">hf</text>')
out.append('<g text-anchor="middle">')
for n, lab in ((1, "a₀"), (2, "4a₀"), (3, "9a₀")):
    y = CY + n * n * A0
    out.append(f'<rect x="{CX - 36}" y="{y - 8:.0f}" width="72" height="16" fill="white"/>' if n > 1 else "")
    out.append(f'<text x="{CX}" y="{y + 4 + (12 if n == 1 else 0):.0f}">n = {n}: {lab}</text>')
out.append(f'<text x="{CX}" y="{H - 12}">orbits to scale</text></g>')
# --- Right: levels ---
X1, X2 = 412, 622
for n in (1, 2, 3, 4, 5, 6):
    out.append(f'<path d="M{X1} {ey(-RY / n / n):.1f}H{X2}" stroke="{INK}" stroke-width="1.3"/>')
out.append(f'<rect x="{X1}" y="{ey(0) - 14:.1f}" width="{X2 - X1}" height="14" fill="{INK}" opacity=".15"/>')
SERIES = ((1, (2, 3, 4), 432, RED, "", "Lyman"), (2, (3, 4, 5), 504, BLUE, "7 4", "Balmer"),
          (3, (4, 5, 6), 576, GREEN, "2 2", "Paschen"))
for low, ups, x, col, dash, name in SERIES:
    for k, up in enumerate(ups):
        out.append(down(x + 16 * k, ey(-RY / up / up), ey(-RY / low / low), col, dash))
    yl = {1: 200, 2: ey(-RY / 4) + 18, 3: ey(-RY / 9) + 18}[low]
    xl, anc = (x + 40, "start") if low == 1 else (x + 16, "middle")
    out.append(f'<text x="{xl}" y="{yl:.0f}" text-anchor="{anc}" fill="{col}">{name}</text>')
for n, dy in ((1, 4), (2, 4), (3, 8), (4, 4)):
    y = ey(-RY / n / n) + dy
    out.append(f'<text x="{X2 + 6}" y="{y:.1f}">n = {n}</text>')
    e = f"−{RY / n / n:.2f}" if n > 1 else "−13.61"
    out.append(f'<text x="{X1 - 6}" y="{y:.1f}" text-anchor="end">{e}</text>')
out.append(f'<text x="{X1 - 6}" y="{ey(0) + 3:.1f}" text-anchor="end">0</text>')
out.append(f'<text x="{(X1 + X2) / 2}" y="{ey(0) - 19:.1f}" text-anchor="middle">free electron, E &gt; 0</text>')
out.append(f'<text transform="translate(356 230) rotate(-90)" text-anchor="middle">energy Eₙ (eV)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(s for s in out if s) + "\n", encoding="utf-8")
