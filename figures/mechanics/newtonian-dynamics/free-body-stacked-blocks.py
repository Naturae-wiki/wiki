"""A block A riding on a block B pulled by a rope: the scene and one free-body diagram per block.

Arrow lengths are to scale; the numbers follow from the second law for each block.

Used by content/mechanics/newtonian-dynamics/free-body-diagrams.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/free-body-stacked-blocks.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
FILL = "#e8e2d8"
W, H = 660, 330
G = 9.81
MA, MB, PULL, MU = 2.0, 3.0, 30.0, 0.20   # kg, kg, N, kinetic friction with the floor
N_FLOOR = (MA + MB) * G
F_FLOOR = MU * N_FLOOR
A = (PULL - F_FLOOR) / (MA + MB)          # common acceleration
F_AB = MA * A                             # static friction between the blocks
S = 2.4                                   # pixels per newton


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Small lowered index."""
    return f'<tspan font-size="9" dy="3">{s}</tspan><tspan dy="-3">\u200b</tspan>'


def line(x1, y1, x2, y2, color=INK, width=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" fill="none" stroke="{color}" '
            f'stroke-width="{width}"{d}/>')


def arrow(x1, y1, x2, y2, color=INK, width=2.4, dash=""):
    """Arrow whose tip is exactly at (x2, y2)."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    h = min(9, 0.6 * n)
    bx, by = x2 - h * ux, y2 - h * uy
    head = (f"{x2:.1f},{y2:.1f} {bx - 4.5 * uy:.1f},{by + 4.5 * ux:.1f} "
            f"{bx + 4.5 * uy:.1f},{by - 4.5 * ux:.1f}")
    return line(x1, y1, bx, by, color, width, dash) + f'<polygon points="{head}" fill="{color}"/>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def rect(x, y, w, h, fill=FILL, stroke=INK):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}"/>'


def poly(pts, color, width=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']


def n(v):
    return f"{v:.1f} N"


# --- Scene ---
out.append(text(100, 20, "the two blocks", INK, "middle", ' font-weight="bold"'))
out.append(rect(45, 176, 90, 44) + rect(62, 136, 56, 40))
out.append(line(10, 220, 200, 220, INK, 1.5))
out.append("".join(line(x, 220, x - 7, 228) for x in range(20, 201, 12)))
out.append(arrow(135, 198, 135 + PULL * S * 0.75, 198))
out.append(text(90, 161, f'{it("A")}: 2 kg', INK, "middle") + text(90, 202, f'{it("B")}: 3 kg', INK, "middle"))
out.append(text(168, 188, it("F"), INK, "middle"))
out.append(arrow(66, 118, 112, 118, GREEN, 2, "5 3") + text(89, 108, f'{it("a")} = {A:.2f} m/s²', GREEN, "middle"))

# --- Block A alone ---
x, top, bot = 296, 156, 196
out.append(text(x, 20, f'{it("A")} alone', INK, "middle", ' font-weight="bold"'))
out.append(rect(x - 28, top, 56, 40) + text(x, 181, it("A"), INK, "middle"))
out.append(arrow(x, top, x, top - MA * G * S, BLUE) + text(x, top - MA * G * S - 20, f"from {it('B')}, pair 1", BLUE, "middle")
           + text(x, top - MA * G * S - 6, n(MA * G), BLUE, "middle"))
out.append(arrow(x, bot, x, bot + MA * G * S) + text(x, bot + MA * G * S + 16, f"weight {n(MA * G)}", INK, "middle"))
out.append(arrow(x + 28, bot - 6, x + 28 + F_AB * S, bot - 6, RED, 2.4)
           + text(x + 34, bot + 12, f"from {it('B')},", RED) + text(x + 34, bot + 26, "pair 2", RED)
           + text(x + 34, bot + 40, n(F_AB), RED))

# --- Block B alone ---
x, top, bot = 522, 154, 198
out.append(text(x, 20, f'{it("B")} alone', INK, "middle", ' font-weight="bold"'))
out.append(rect(x - 45, top, 90, 44) + text(x, 181, it("B"), INK, "middle"))
out.append(arrow(x, top, x, top - N_FLOOR * S) + text(x + 10, top - N_FLOOR * S + 12, "from floor")
           + text(x + 10, top - N_FLOOR * S + 26, n(N_FLOOR)))
out.append(arrow(x + 24, bot, x + 24, bot + MB * G * S) + text(x + 24, bot + MB * G * S + 16, "weight", INK, "middle")
           + text(x + 24, bot + MB * G * S + 30, n(MB * G), INK, "middle"))
y = bot + MA * G * S
out.append(arrow(x - 24, bot, x - 24, y, BLUE) + text(x - 34, y - 14, f"from {it('A')}, pair 1", BLUE, "end")
           + text(x - 34, y, n(MA * G), BLUE, "end"))
out.append(arrow(x + 45, 176, x + 45 + PULL * S, 176) + text(x + 54, 164, f'{it("F")} = {n(PULL)}'))
out.append(arrow(x - 45, top + 6, x - 45 - F_AB * S, top + 6, RED)
           + text(x - 50, top - 22, f"from {it('A')}, pair 2", RED, "end") + text(x - 50, top - 8, n(F_AB), RED, "end"))
out.append(arrow(x - 45, bot - 6, x - 45 - F_FLOOR * S, bot - 6)
           + text(x - 74, bot - 8, "floor", INK, "end") + text(x - 74, bot + 6, n(F_FLOOR), INK, "end"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
