"""Two structures for spacetime, drawn as spacetime diagrams (time up, one space axis across).

(a) Galilean (neo-Newtonian) spacetime: horizontal slices of absolute simultaneity, and
    straight inertial worldlines. Two inertial bodies, one drawn vertical and one tilted,
    are equally entitled to be called "at rest": nothing in the structure picks one.
(b) Minkowski spacetime, in units with c = 1: the light cone through the origin (dashed),
    and the time and space axes of an observer moving at v = 0.6 c. Events A and B are
    simultaneous for the first observer (both on t = 0) but not for the moving one, whose
    line of simultaneity through A is t = 0.6 x.
Used by content/history-and-philosophy-of-physics/philosophy-of-physics/philosophy-of-spacetime.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/history-and-philosophy-of-physics/philosophy-of-physics/galilean-and-minkowski-spacetime.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 720, 340
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="sans-serif">']


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}"{extra}>{s}</text>')


def line(xa, ya, xb, yb, colour=INK, width=1.5, dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" stroke="{colour}" '
               f'stroke-width="{width}"{da}/>')


def frame(cx, cy, title):
    """Axes t (up) and x (right) centred at (cx, cy); 1 unit = 100 px."""
    line(cx - 140, cy, cx + 140, cy)
    line(cx, cy + 120, cx, cy - 130)
    text(cx + 146, cy + 4, "x", anchor="start")
    text(cx, cy - 136, "t")
    text(cx, 24, title, size=13)
    return lambda x, t: (cx + 100 * x, cy - 100 * t)


# (a) Galilean spacetime
p = frame(185, 180, "(a) Galilean spacetime")
for t in (-1.0, -0.5, 0.5, 1.0):
    a, b = p(-1.35, t), p(1.35, t)
    line(*a, *b, BLUE, 1, "5 4")
text(*[v + d for v, d in zip(p(0.1, -1.0), (0, -6))], "same time everywhere", BLUE, 11, "start")
line(*p(-0.6, -1.15), *p(-0.6, 1.2), GREEN, 2.5)
line(*p(-0.2, -1.15), *p(0.95, 1.15), RED, 2.5, "8 4")
text(*[v + d for v, d in zip(p(-0.6, 1.2), (-6, 0))], "body 1", GREEN, 12, "end")
text(*[v + d for v, d in zip(p(0.95, 1.15), (6, 4))], "body 2", RED, 12, "start")
text(185, 330, "both inertial: no fact says which is at rest", INK, 12)

# (b) Minkowski spacetime
q = frame(535, 180, "(b) Minkowski spacetime, c = 1")
line(*q(-1.2, -1.2), *q(1.2, 1.2), OCHRE, 1.5, "6 4")
line(*q(-1.2, 1.2), *q(1.2, -1.2), OCHRE, 1.5, "6 4")
text(*[v + d for v, d in zip(q(1.2, 1.2), (4, 2))], "light", OCHRE, 11, "start")
v = 0.6
line(*q(-1.15 * v, -1.15), *q(1.15 * v, 1.15), RED, 2, "8 4")   # moving observer's time axis
line(*q(-1.35, -1.35 * v), *q(1.35, 1.35 * v), RED, 2, "8 4")    # its line of simultaneity
text(*[a + d for a, d in zip(q(1.15 * v, 1.15), (6, 4))], "t\u2032", RED, 12, "start")
text(*[a + d for a, d in zip(q(1.35, 1.35 * v), (4, -2))], "x\u2032", RED, 12, "start")
for name, x in (("A", 0.0), ("B", 1.0)):
    cx, cy = q(x, 0)
    out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5" fill="{BLUE}"/>')
    text(cx + 4, cy + 18, name, BLUE, 13, "start")
text(535, 330, "A, B simultaneous at rest; for v = 0.6c, B is earlier", INK, 12)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
