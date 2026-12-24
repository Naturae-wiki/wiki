"""1000 J going from 400 K to surroundings at 300 K: directly, through a reversible engine,
and through a real engine that produces 150 J; the lost work is T0 times the entropy generated.
Used by content/thermodynamics/second-law/entropy-and-irreversibility.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/lost-work-heat-leak.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 285
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


def rect(x, y, w, h, fill="none", color=INK, extra=""):
    out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{color}"{extra}/>')


def arrow(x1, y1, x2, y2, color=INK, width=2.5, extra=""):
    """Straight arrow with a filled head."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    path(f"M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}", color, width, extra)
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {bx - 5 * uy:.1f},{by + 5 * ux:.1f} '
               f'{bx + 5 * uy:.1f},{by - 5 * ux:.1f}" fill="{color}"/>')


def num(v, d=0):
    """Number with an explicit sign (a true minus)."""
    return "0" if abs(v) < 0.5 * 10 ** -d else ("+" if v > 0 else "−") + f"{abs(v):.{d}f}"


BOLD = ' font-weight="bold"'

TH, T0, Q, W_REAL = 400.0, 300.0, 1000.0, 150.0
W_MAX = Q * (1 - T0 / TH)
for x, title, w, color in ((110, "direct leak", 0.0, RED), (330, "reversible engine", W_MAX, GREEN),
                           (550, "real engine", W_REAL, OCHRE)):
    text(x, 18, title, color, extra=BOLD)
    rect(x - 92, 30, 184, 30, "#f1d9d3")
    text(x, 49, "hot body, 400 K")
    rect(x - 92, 196, 184, 30, "#d6e2ec")
    text(x, 215, "surroundings, 300 K")
    s = (Q - w) / T0 - Q / TH
    if w == 0:
        arrow(x, 60, x, 196, RED, 6)
        text(x + 12, 132, "1000 J", RED, "start")
    else:
        arrow(x - 24, 60, x - 24, 106, RED, 6)
        arrow(x - 24, 150, x - 24, 196, BLUE, 6 * (Q - w) / Q)
        out.append(f'<circle cx="{x - 24}" cy="128" r="22" fill="white" stroke="{INK}" stroke-width="1.5"/>')
        arrow(x - 2, 128, x + 50, 128, INK, 6 * w / Q + 1)
        text(x - 12, 86, "1000 J", RED, "start")
        text(x - 12, 180, f"{Q - w:.0f} J", BLUE, "start")
        text(x + 54, 124, f"{w:.0f} J", anchor="start")
        text(x + 54, 139, "work", anchor="start")
    text(x, 250, f"entropy generated: {'0' if s < 1e-9 else f'{s:.3f}'} J/K")
    text(x, 271, f"work lost: {T0 * s:.0f} J", color, extra=BOLD)
path("M220 10V276M440 10V276", INK, 1, ' stroke-opacity=".3"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
