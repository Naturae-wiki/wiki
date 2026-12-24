"""Left: two carts on a spring and the single cart of mass mu, tied to a wall by the same spring,
whose length oscillates in the same way. Right: mu divided by the lighter mass against the ratio of
the masses, mu/m1 = q/(1 + q) with q = m2/m1, with four systems marked.
Used by content/mechanics/gravitation-and-central-forces/reduced-mass.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/reduced-mass-ratio.py
"""
from math import hypot, log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 290


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript that returns to the baseline."""
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3">\u200b</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, width=2, dash="", fill="none", close=False, extra=""):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}{extra}/>'


def arrow(x0, y0, x1, y1, color=INK, width=2):
    """Straight arrow with a filled head at (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    tip = [(x1, y1), (bx - 4 * uy, by + 4 * ux), (bx + 4 * uy, by - 4 * ux)]
    return line([(x0, y0), (bx, by)], color, width) + line(tip, color, 1, "", color, True)


def dot(x, y, r=4, color=INK, fill=None):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

def spring(x0, x1, y, n=8):
    """Zigzag spring between two pixel columns."""
    pts, step = [(x0, y), (x0 + 6, y)], (x1 - x0 - 12) / (2 * n)
    pts += [(x0 + 6 + step * (i + 0.5), y + (6 if i % 2 else -6)) for i in range(2 * n)]
    return line(pts + [(x1 - 6, y), (x1, y)], INK, 1.3)


def cart(x, y, w, h, color, label):
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{color}" fill-opacity="0.25" '
            f'stroke="{color}" stroke-width="1.6"/>' + text(x + w / 2, y - h / 2 + 4, label, INK, "middle"))


# --- Left: the two systems ---
out.append(text(20, 24, "two bodies, internal force"))
out.append(line([(20, 105), (270, 105)], INK, 1.2))
out.append(cart(32, 105, 38, 32, BLUE, f"{it('m')}{sub('1')}") + cart(200, 105, 54, 46, RED, f"{it('m')}{sub('2')}"))
out.append(spring(70, 200, 88))
out.append(text(135, 72, f"length {it('r')}", INK, "middle"))
out.append(arrow(135, 122, 135, 148, INK, 1.6) + text(146, 140, "same equation for the length"))
out.append(text(20, 178, "one body, fixed centre"))
out.append(line([(20, 258), (270, 258)], INK, 1.2) + line([(70, 200), (70, 258)], INK, 4))
out.append(line([(62 + 0, 210 + 12 * i) for i in (0,)] + [(70, 202)], INK, 1))
for i in range(1, 5):
    out.append(line([(62, 210 + 12 * i), (70, 202 + 12 * i)], INK, 1))
out.append(cart(200, 258, 34, 28, GREEN, it("μ")) + spring(70, 200, 243))
out.append(text(135, 227, f"length {it('r')}", INK, "middle"))

# --- Right: mu / m1 against q ---
X0, X1, Y0, Y1 = 350, 640, 240, 30


def px(q):
    return X0 + log10(q) / 3.5 * (X1 - X0)


def py(f):
    return Y0 - (f - 0.4) / 0.65 * (Y0 - Y1)


out.append(line([(X0, Y1), (X0, Y0), (X1, Y0)], INK, 1))
for q in (1, 10, 100, 1000):
    out.append(line([(px(q), Y0), (px(q), Y0 + 4)], INK, 1) + text(px(q), Y0 + 17, q, INK, "middle"))
for f in (0.4, 0.6, 0.8, 1.0):
    out.append(line([(X0 - 4, py(f)), (X0, py(f))], INK, 1) + text(X0 - 7, py(f) + 4, f"{f:.1f}", INK, "end"))
out.append(line([(X0, py(1)), (X1, py(1))], INK, 1, "5 4"))
out.append(line([(px(10 ** (i / 20)), py(1 - 1 / (1 + 10 ** (i / 20)))) for i in range(71)], GREEN, 2.2))
SYSTEMS = [(1, "equal masses", 12, 5), (34.70, "HCl molecule", 2, 76), (81.3, "Moon and Earth", 2, 50),
           (1836.15, "electron, proton", -62, 26)]
for q, name, dx, dy in SYSTEMS:
    x, y = px(q), py(q / (1 + q))
    if q > 1:
        out.append(line([(x, y), (x, y + dy - 11)], INK, 0.8))
    out.append(dot(x, y, 4, GREEN) + text(x + dx - (0 if q == 1 else 8), y + dy, name))
out.append(text((X0 + X1) / 2, 277, f"mass ratio {it('m')}{sub('2')} / {it('m')}{sub('1')} (heavier / lighter)", INK, "middle"))
out.append(text(X0 - 4, 18, f"{it('μ')} / {it('m')}{sub('1')}"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
