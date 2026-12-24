"""A block and tackle with four supporting strands, and the force-distance rectangles of its work.

Load 200 kg raised by 1 m: directly, with an ideal tackle, and with a real one pulled at 600 N.
Used by content/mechanics/work-and-energy/simple-machines.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/work-and-energy/tackle-force-and-distance.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 370


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(d, color=INK, width=1.0, extra=""):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def curve(points, color=INK, width=2.0, extra=""):
    return line("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, extra)


def arrow(x0, y0, x1, y1, color=INK, width=2.0, size=8):
    """Straight arrow from (x0, y0) to (x1, y1), with a filled head."""
    length = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    bx, by, half = x1 - size * ux, y1 - size * uy, 0.45 * size
    head = (f"{x1:.1f},{y1:.1f} {bx - half * uy:.1f},{by + half * ux:.1f} "
            f"{bx + half * uy:.1f},{by - half * ux:.1f}")
    return (line(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width)
            + f'<polygon points="{head}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
LOAD = 200 * 9.81          # weight in newtons
N, PULL, RISE = 4, 600.0, 1.0
S, R = 32, 16              # strand spacing and pulley radius, in pixels
XS = [70 + S * i for i in range(5)]
TOP, LOW = 78, 205

# --- The tackle ---
out.append(line("M50 30H222", INK, 3))
out.append(line("".join(f"M{x} 30l8 -8" for x in range(56, 216, 14)), INK, 1))
out.append(line(f"M{XS[0] + S + R} 30V{TOP}M{XS[2] + S + R} 30V{TOP}", INK, 2))
rope = f"M{XS[0]} 30V{LOW}A{R} {R} 0 0 0 {XS[1]} {LOW}V{TOP}A{R} {R} 0 0 1 {XS[2]} {TOP}V{LOW}"
rope += f"A{R} {R} 0 0 0 {XS[3]} {LOW}V{TOP}A{R} {R} 0 0 1 {XS[4]} {TOP}V150"
LOWC, TOPC = (XS[0] + R, XS[2] + R), (XS[1] + R, XS[3] + R)
for x, y in [(x, LOW) for x in LOWC] + [(x, TOP) for x in TOPC]:
    out.append(f'<circle cx="{x}" cy="{y}" r="{R - 1}" fill="#e8e0d6" stroke="{INK}"/>'
               f'<circle cx="{x}" cy="{y}" r="2.5" fill="{INK}"/>')
out.append(line(rope, OCHRE, 2.6))
MID = sum(LOWC) / 2
out.append(line(f"M{LOWC[0]} {LOW}V240H{LOWC[1]}V{LOW}M{MID} 240v18", INK, 2))
out.append(f'<rect x="{MID - 34}" y="258" width="68" height="34" fill="#e8e0d6" stroke="{INK}"/>')
out.append(text(MID, 279, "200 kg"))
out.append(arrow(MID, 292, MID, 330, BLUE, 2.4) + text(MID + 8, 322, "1962 N", BLUE, "start"))
out.append(arrow(XS[4], 150, XS[4], 192, RED, 2.4) + text(XS[4] + 8, 182, f"{it('F')}", RED, "start"))
for i in range(N):
    out.append(text(XS[i] + 5, 142, i + 1, INK, "start"))
out.append(text(MID, 358, "four strands carry the load"))

# --- Force against distance ---


def px(d):
    return 322 + 74 * d


def py(f):
    return 300 - 0.125 * f


ideal = LOAD / N
out.append(f'<rect x="{px(0)}" y="{py(LOAD):.1f}" width="{px(RISE) - px(0):.1f}" height="{py(0) - py(LOAD):.1f}" '
           f'fill="{BLUE}" fill-opacity="0.25" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<rect x="{px(0)}" y="{py(ideal):.1f}" width="{px(N) - px(0):.1f}" height="{py(0) - py(ideal):.1f}" '
           f'fill="{GREEN}" fill-opacity="0.25" stroke="{GREEN}" stroke-width="2"/>')
out.append(f'<rect x="{px(0)}" y="{py(PULL):.1f}" width="{px(N) - px(0):.1f}" height="{py(ideal) - py(PULL):.1f}" '
           f'fill="{RED}" fill-opacity="0.25" stroke="{RED}" stroke-width="1.5" stroke-dasharray="5 3"/>')
out.append(line(f"M{px(0)} 30V{py(0)}H{px(4.3):.1f}"))
for f in (0, 500, 1000, 1500, 2000):
    out.append(line(f"M{px(0)} {py(f):.1f}h-4") + text(px(0) - 8, py(f) + 4, f, INK, "end"))
for d in range(5):
    out.append(line(f"M{px(d)} {py(0)}v4") + text(px(d), py(0) + 17, d))
out.append(text(px(2.15), 340, "distance moved by the hand (m)"))
out.append(text(px(0) + 4, 22, "force of the hand (N)"))
out.append(text(px(1) + 10, py(1500), "lifting directly:", BLUE, "start"))
out.append(text(px(1) + 10, py(1500) + 16, f"1962 N × 1 m = {LOAD * RISE:.0f} J", BLUE, "start"))
out.append(text(px(1) + 10, py(255) + 4, f"ideal: 490.5 N × 4 m = {ideal * N * RISE:.0f} J", GREEN, "start"))
out.append(text(px(1) + 10, py(870), "extra pull against friction:", RED, "start"))
out.append(text(px(1) + 10, py(870) + 16, f"{PULL - ideal:.1f} N × 4 m = {PULL * N - LOAD:.0f} J", RED, "start"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
