"""Internal forces cancel in pairs in the total.

Left: three particles with their internal forces (three opposite pairs) and two external forces.
Right: the same forces as a table; entries mirrored in the diagonal are opposite, so only the
external column survives in the sum.
Used by content/mechanics/newtonian-dynamics/systems-of-particles.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/internal-forces-cancel.py
"""
from math import atan2, cos, hypot, pi, sin, sqrt  # noqa: F401
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript; the next text returns to the baseline with up()."""
    return f'<tspan dy="3" font-size="10">{s}</tspan>'


def up(s):
    return f'<tspan dy="-3">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def arrow(x0, y0, x1, y1, color, width=2.2, dash=""):
    """Straight arrow from (x0, y0) to (x1, y1), in pixels."""
    a = atan2(y1 - y0, x1 - x0)
    bx, by = x1 - 8 * cos(a), y1 - 8 * sin(a)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    head = " ".join(f"{px:.1f},{py:.1f}" for px, py in (
        (x1, y1), (bx - 4 * sin(a), by + 4 * cos(a)), (bx + 4 * sin(a), by - 4 * cos(a))))
    return (f'<path d="M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" '
            f'stroke-width="{width}"{d}/><polygon points="{head}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="none">']
POS = [(0, 0), (4, 0), (0, 3)]                    # m
EXT = [(0, 3), (6, 0), (0, 0)]                    # N
# INT[i][j] = force on i due to j, for i < j; the third law gives the others.
PAIRS = {(0, 1): (4, 0), (0, 2): (0, -3), (1, 2): (-4, 3)}
INT = {**PAIRS, **{(j, i): (-fx, -fy) for (i, j), (fx, fy) in PAIRS.items()}}
STYLE = {(0, 1): (BLUE, ""), (0, 2): (GREEN, "6 3"), (1, 2): (OCHRE, "2.5 2.5")}
NET = [tuple(EXT[i][k] + sum(INT[i, j][k] for j in range(3) if j != i) for k in (0, 1))
       for i in range(3)]
TOT = tuple(sum(n[k] for n in NET) for k in (0, 1))
assert TOT == tuple(sum(e[k] for e in EXT) for k in (0, 1))

SX, FS = 42, 13                                   # pixels per metre, pixels per newton


def pix(i):
    return 52 + SX * POS[i][0], 226 - SX * POS[i][1]


out.append(text(135, 18, "Forces on three particles", anchor="middle"))
for (i, j), (fx, fy) in INT.items():
    c, d = STYLE[min(i, j), max(i, j)]
    x, y = pix(i)
    r = hypot(fx, fy)
    ux, uy = fx / r, -fy / r
    # Shift the two arrows of a pair slightly to either side of the line that joins them.
    out.append(arrow(x + 13 * ux, y + 13 * uy, x + (13 + FS * r) * ux, y + (13 + FS * r) * uy, c, 2.2, d))
for i, (fx, fy) in enumerate(EXT):
    if fx or fy:
        x, y = pix(i)
        off = (14, 0) if fy and i == 0 else (0, 0)
        r = hypot(fx, fy)
        ux, uy = fx / r, -fy / r
        out.append(arrow(x + off[0] + 12 * ux, y + 12 * uy, x + off[0] + 12 * ux + FS * fx,
                         y + 12 * uy - FS * fy, RED, 3.4))
for i in range(3):
    x, y = pix(i)
    out.append(f'<circle cx="{x}" cy="{y}" r="10" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
    out.append(text(x, y + 4, i + 1, anchor="middle"))
out.append(text(74, 184, "external", RED))
out.append(text(262, 252, "external", RED, "middle"))
out.append(text(136, 296, "1 and 2 attract, 1 and 3 repel,", anchor="middle"))
out.append(text(136, 312, "2 and 3 attract", anchor="middle"))

# Table.
X = [334, 376, 440, 501, 562, 626]
ROW = [62, 98, 134, 170, 214]


def vec(v):
    return ("(%g, %g)" % v).replace("-", "−")


out.append(text(496, 18, "The same forces as a table (N)", anchor="middle"))
out.append(f'<rect x="348" y="42" width="57" height="190" fill="{RED}" fill-opacity="0.1"/>')
out.append(f'<path d="M318 72H656M318 190H656M596 42V232" stroke="{INK}"/>')
for x, s in zip(X, ("on", "external", "from 1", "from 2", "from 3", "net")):
    out.append(text(x, ROW[0], s, RED if s == "external" else INK, "middle"))
for i in range(3):
    y = ROW[i + 1]
    out.append(text(X[0], y, i + 1, anchor="middle"))
    out.append(text(X[1], y, vec(EXT[i]) if any(EXT[i]) else "0", RED, "middle"))
    out.append(text(X[5], y, vec(NET[i]), anchor="middle"))
    for j in range(3):
        if i == j:
            out.append(text(X[2 + j], y, "–", anchor="middle"))
            continue
        c, d = STYLE[min(i, j), max(i, j)]
        ds = f' stroke-dasharray="{d}"' if d else ""
        out.append(f'<rect x="{X[2 + j] - 27}" y="{y - 16}" width="54" height="24" rx="4" '
                   f'stroke="{c}" stroke-width="1.6"{ds}/>')
        out.append(text(X[2 + j], y, vec(INT[i, j]), c, "middle"))
out.append(text(X[0], ROW[4], "sum", anchor="middle"))
out.append(text(X[1], ROW[4], vec(TOT), RED, "middle", ' font-weight="bold"'))
out.append(text(X[3], ROW[4], "all six add to 0", anchor="middle"))
out.append(text(X[5], ROW[4], vec(TOT), INK, "middle", ' font-weight="bold"'))
out.append(text(496, 262, "Boxes of the same style are a third-law pair:", anchor="middle"))
out.append(text(496, 278, "equal and opposite, so the pair adds to zero.", anchor="middle"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
