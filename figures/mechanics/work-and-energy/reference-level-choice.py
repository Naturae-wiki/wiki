"""Changing the zero of potential energy shifts every value but no difference.

A 2.0 kg book on the floor, on a table 0.80 m high and on a shelf 1.80 m high; its potential
energy mgy is listed for three choices of the zero level.
Used by content/mechanics/work-and-energy/potential-energy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/work-and-energy/reference-level-choice.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 320


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(d, color=INK, width=1.0, extra=""):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def arrow(x0, y0, x1, y1, color=INK, width=2.0, extra="", size=8):
    """Straight arrow from (x0, y0) to (x1, y1), with a filled head."""
    length = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    bx, by = x1 - size * ux, y1 - size * uy
    half = 0.45 * size
    head = (f"{x1:.1f},{y1:.1f} {bx - half * uy:.1f},{by + half * ux:.1f} "
            f"{bx + half * uy:.1f},{by - half * ux:.1f}")
    return (line(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width, extra)
            + f'<polygon points="{head}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
M, G = 2.0, 9.81
LEVELS = [("floor", 0.0), ("table", 0.8), ("shelf", 1.8)]
COLUMNS = [(300, 0, BLUE), (430, 1, GREEN), (560, 2, RED)]


def py(h):
    """Height in metres -> pixel row."""
    return 275 - 112 * h


def book(x, h):
    y = py(h) - 14
    return (f'<rect x="{x}" y="{y:.1f}" width="38" height="14" fill="#e8e0d6" stroke="{INK}"/>'
            + line(f"M{x + 5} {y:.1f}v14"))


# --- The room ---
for name, h in LEVELS:
    out.append(line(f"M232 {py(h):.1f}H650", INK, 0.8, ' stroke-dasharray="2 4"'))
out.append(line(f"M20 {py(0):.1f}H232", INK, 2.5))
out.append(line(f"M50 {py(0):.1f}V{py(0.8):.1f}M150 {py(0):.1f}V{py(0.8):.1f}M36 {py(0.8):.1f}H232", INK, 2.5))
out.append(line(f"M130 {py(1.8):.1f}H232", INK, 2.5))
out.append(book(178, 0) + book(74, 0.8) + book(160, 1.8))
out.append(text(26, py(0) + 17, "floor, 0 m", INK, "start"))
out.append(text(26, py(0.8) - 22, "table, 0.80 m", INK, "start"))
out.append(text(26, py(1.8) + 4, "shelf, 1.80 m", INK, "start"))

# --- Three energy scales ---
out.append(text(430, 16, f"potential energy {it('U')} of the book, zero placed at"))
for x, ref, color in COLUMNS:
    out.append(text(x, 36, f"the {LEVELS[ref][0]}", color))
    out.append(line(f"M{x} {py(0) + 10:.1f}V{py(1.8) - 10:.1f}", color, 1.5))
    for i, (_, h) in enumerate(LEVELS):
        u = M * G * (h - LEVELS[ref][1])
        value = "0" if i == ref else f"{u:.1f} J".replace("-", "−")
        if i == ref:
            out.append(f'<circle cx="{x}" cy="{py(h):.1f}" r="5" fill="{color}"/>')
        else:
            out.append(line(f"M{x - 5} {py(h):.1f}h10", color, 2.5))
        out.append(text(x + 10, py(h) - 5, value, color, "start"))
    out.append(arrow(x - 14, py(0.8), x - 14, py(1.8), INK, 1.8, size=7))
    out.append(text(x + 8, py(1.3) + 4, f"Δ{it('U')} = {M * G * 1.0:.1f} J", INK, "start"))
out.append(text(330, 312, "every value changes with the zero; the difference from table to shelf does not"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
