"""Fields of the lowest mode of a rectangular cavity, and how many modes a box has below a frequency.

Left: TE101 seen along the short side. E is perpendicular to the page, sin(pi x/a) sin(pi z/d); the
magnetic field lines are the contours of the same function. Size 22.86 x 10.16 x 19.85 mm, 10 GHz.
Right: number of modes of a 33 x 21 x 34 cm metal box below a frequency, counted one by one (steps),
and the smooth estimate 8 pi V f^3 / 3 c^3 (dashed).
Used by content/electromagnetism/electromagnetic-waves/resonant-cavities.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electromagnetic-waves/cavity-mode-and-mode-count.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def text(x, y, s, anchor="middle", color=INK, size=13):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}">{s}</text>')


def line(points, color=INK, width=1.8, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


def arrow(x0, y0, x1, y1, color=INK, width=2, size=8):
    n = hypot(x1 - x0, y1 - y0)
    u, v = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - size * u, y1 - size * v
    line([(x0, y0), (bx, by)], color, width)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - size / 2 * v:.1f} {by + size / 2 * u:.1f}'
               f'L{bx + size / 2 * v:.1f} {by - size / 2 * u:.1f}z" fill="{color}"/>')


def circle(x, y, r, color=INK, width=1.8, fill="none", dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def save(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


C = 299792458.0

# --- Left: TE101 ---
LX, LZ = 22.86, 19.85                   # inner sides, mm
GX, GY, U = 40, 52, 10.2                # corner and pixels per mm


def contour(level, n=17):
    """Closed curve sin(X) sin(Z) = level for X, Z in (0, pi), as pixel points."""
    x0 = asin(level)
    xs = [pi / 2 - (pi / 2 - x0) * cos(pi * k / (2 * n)) for k in range(2 * n + 1)]
    low = [(x, asin(min(1, level / sin(x)))) for x in xs]
    loop = low + [(x, pi - z) for x, z in reversed(low)]
    return [(GX + x / pi * LX * U, GY + LZ * U - z / pi * LZ * U) for x, z in loop]


out.append(f'<rect x="{GX - 3}" y="{GY - 3}" width="{LX * U + 6:.1f}" height="{LZ * U + 6:.1f}" fill="none" '
           f'stroke="{INK}" stroke-width="6"/>')
for level in (0.12, 0.35, 0.6, 0.83):
    p = contour(level)
    line(p, BLUE, 1.8)
    x, y = p[len(p) // 4]               # arrow at the bottom of the loop
    arrow(x - 1, y, x + 7, y, BLUE, 1.8)
for i in range(1, 8):
    for k in range(1, 7):
        X, Z = pi * i / 8, pi * k / 7
        r = 4.5 * sin(X) * sin(Z)
        x, y = GX + X / pi * LX * U, GY + Z / pi * LZ * U
        circle(x, y, round(r, 1), RED, 0, RED)
mx, my = GX + LX * U / 2, GY + LZ * U
text(mx, 22, "red dots: E, across the page", color=RED)
text(mx, 38, "blue loops: B, a quarter period later", color=BLUE)
text(mx, my + 24, "a = 22.9 mm")
out.append(f'<text transform="translate(26 {GY + LZ * U / 2}) rotate(-90)" text-anchor="middle" font-size="13" '
           f'fill="{INK}">d = 19.9 mm</text>')

# --- Right: mode count ---
BOX = (0.33, 0.21, 0.34)
FMAX, NMAX = 2.5, 120


def modes(fmax):
    """Sorted resonant frequencies in GHz: one mode if an index is zero, otherwise TE and TM."""
    top = int(2 * fmax * 1e9 * max(BOX) / C) + 2
    found = []
    for m in range(top):
        for n in range(top):
            for p in range(top):
                if (m, n, p).count(0) < 2:
                    f = C / 2 * sqrt(sum((q / side) ** 2 for q, side in zip((m, n, p), BOX))) / 1e9
                    if f <= fmax:
                        found += [f] * (1 if 0 in (m, n, p) else 2)
    return sorted(found)


X0, X1, Y0, Y1 = 385, 640, 255, 28


def px(f):
    return X0 + f / FMAX * (X1 - X0)


def py(n):
    return Y0 - n / NMAX * (Y0 - Y1)


line([(X0, Y1 - 8), (X0, Y0), (X1 + 5, Y0)], INK, 1)
for f in (0, 0.5, 1, 1.5, 2, 2.5):
    line([(px(f), Y0), (px(f), Y0 + 5)], INK, 1)
    text(px(f), Y0 + 20, f"{f:g}")
for n in range(0, NMAX + 1, 30):
    line([(X0 - 5, py(n)), (X0, py(n))], INK, 1)
    text(X0 - 9, py(n) + 5, str(n), "end")
found = modes(FMAX)
steps, count = [(px(0), py(0))], 0
for f in sorted(set(found)):
    steps.append((px(f), py(count)))
    count += found.count(f)
    steps.append((px(f), py(count)))
line(steps + [(px(FMAX), py(count))], INK, 2)
VOL = BOX[0] * BOX[1] * BOX[2]
line([(px(FMAX * i / 50), py(8 * pi * VOL * (FMAX * i / 50 * 1e9 / C) ** 3 / 3)) for i in range(51)], RED, 2, "7 4")
text(px(0.12), py(103), "steps: counted", "start")
text(px(0.12), py(93), "dashed: volume estimate", "start", RED)
text((X0 + X1) / 2, Y0 + 42, "frequency, GHz")
out.append(f'<text transform="translate(338 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle" font-size="13" '
           f'fill="{INK}">modes below that frequency</text>')

if __name__ == "__main__":
    print(found[:3], sum(f < 2.45 for f in found))
    save(660, 310)
