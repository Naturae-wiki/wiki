"""Helpers for hand-built SVG diagrams: boxes, nodes, arrows, tables. Files stay a few KB
because labels are real text, not outlines.

Usage at the top of a figure script:

    import sys
    from pathlib import Path
    sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
    from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, PALE

    d = Diagram(640, 300)
    d.node(80, 60, "a"); d.node(200, 60, "b", fill=PALE["blue"])
    d.edge((80, 60), (200, 60), "3", arrow=True)
    d.save(__file__)

Coordinates are in pixels, y grows downwards. Text is plain text: use Unicode, not LaTeX.
"""
import math
from pathlib import Path
from xml.sax.saxutils import escape

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
GREY = "#8a837c"
PALE = {"red": "#ecd9d4", "blue": "#d5e1ea", "green": "#dfe8d5", "ochre": "#f0e3cc", "grey": "#e9e5df"}

__all__ = ["Diagram", "INK", "RED", "BLUE", "GREEN", "OCHRE", "GREY", "PALE"]


def _n(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


class Diagram:
    def __init__(self, width, height):
        self.w, self.h = width, height
        self.lines, self.shapes, self.labels = [], [], []  # drawn in this order

    def text(self, x, y, s, size=14, color=INK, anchor="middle", bold=False, mono=False, italic=False):
        """Text centred vertically on y; anchor is start, middle or end."""
        a = f' text-anchor="{anchor}"' if anchor != "start" else ""
        a += ' font-weight="bold"' if bold else ""
        a += ' font-style="italic"' if italic else ""
        a += ' font-family="monospace" xml:space="preserve"' if mono else ""
        self.labels.append(f'<text x="{_n(x)}" y="{_n(y + size * 0.35)}" font-size="{size}" fill="{color}"{a}>'
                           f"{escape(str(s))}</text>")

    def box(self, x, y, w, h, label="", fill="none", stroke=INK, lw=1.5, r=0, size=14, dash=None, **kw):
        """Rectangle with its top left corner at (x, y); a label may have several lines."""
        extra = f' rx="{r}"' if r else ""
        extra += f' stroke-dasharray="{dash}"' if dash else ""
        self.shapes.append(f'<rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h)}" fill="{fill}" '
                           f'stroke="{stroke}" stroke-width="{lw}"{extra}/>')
        rows = str(label).split("\n") if label != "" else []
        for i, row in enumerate(rows):
            self.text(x + w / 2, y + h / 2 + (i - (len(rows) - 1) / 2) * size * 1.25, row, size=size, **kw)

    def node(self, x, y, label="", r=18, fill="#ffffff", stroke=INK, lw=1.5, double=False, **kw):
        """Circle centred on (x, y); double draws the inner ring of an accepting state."""
        self.shapes.append(f'<circle cx="{_n(x)}" cy="{_n(y)}" r="{r}" fill="{fill}" stroke="{stroke}" '
                           f'stroke-width="{lw}"/>')
        if double:
            self.shapes.append(f'<circle cx="{_n(x)}" cy="{_n(y)}" r="{r - 4}" fill="none" stroke="{stroke}"/>')
        if label != "":
            self.text(x, y, label, **kw)

    def _head(self, x, y, ang, color, size=9):
        pts = [(x, y)] + [(x - size * math.cos(ang + s), y - size * math.sin(ang + s)) for s in (0.4, -0.4)]
        self.shapes.append(f'<path d="M{" L".join(f"{_n(a)} {_n(b)}" for a, b in pts)} Z" fill="{color}"/>')

    def line(self, pts, color=INK, lw=1.5, arrow=False, dash=None):
        """Polyline through pts, with an arrow head at the end if asked."""
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.lines.append(f'<path d="M{" L".join(f"{_n(a)} {_n(b)}" for a, b in pts)}" fill="none" '
                          f'stroke="{color}" stroke-width="{lw}"{extra}/>')
        if arrow:
            (x0, y0), (x1, y1) = pts[-2], pts[-1]
            self._head(x1, y1, math.atan2(y1 - y0, x1 - x0), color)

    def edge(self, a, b, label="", r=18, arrow=False, bend=0, color=INK, lw=1.5, dash=None, size=13, gap=14):
        """Edge between two nodes of radius r centred on a and b, stopping at their rims.
        bend (pixels) curves it to the left of the direction of travel; label sits on that side."""
        (x0, y0), (x1, y1) = a, b
        L = math.hypot(x1 - x0, y1 - y0)
        nx, ny = (y1 - y0) / L, -(x1 - x0) / L
        cx, cy = (x0 + x1) / 2 + 2 * bend * nx, (y0 + y1) / 2 + 2 * bend * ny
        t0, t1 = math.atan2(cy - y0, cx - x0), math.atan2(y1 - cy, x1 - cx)
        sx, sy = x0 + r * math.cos(t0), y0 + r * math.sin(t0)
        ex, ey = x1 - r * math.cos(t1), y1 - r * math.sin(t1)
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.lines.append(f'<path d="M{_n(sx)} {_n(sy)} Q{_n(cx)} {_n(cy)} {_n(ex)} {_n(ey)}" fill="none" '
                          f'stroke="{color}" stroke-width="{lw}"{extra}/>')
        if arrow:
            self._head(ex, ey, t1, color)
        if label != "":
            s = -1 if bend < 0 else 1
            self.text((x0 + x1) / 2 + (bend + s * gap) * nx, (y0 + y1) / 2 + (bend + s * gap) * ny,
                      label, size=size, color=color)

    def loop(self, x, y, label="", r=18, color=INK, size=13):
        """Arrow from a node to itself, above it."""
        self.lines.append(f'<path d="M{_n(x - r * .6)} {_n(y - r * .8)} C{_n(x - r * 1.4)} {_n(y - r * 2.6)} '
                          f'{_n(x + r * 1.4)} {_n(y - r * 2.6)} {_n(x + r * .6)} {_n(y - r * .8)}" fill="none" '
                          f'stroke="{color}" stroke-width="1.5"/>')
        self._head(x + r * .6, y - r * .8, math.radians(114), color)
        if label != "":
            self.text(x, y - r * 2.15 - size * .8, label, size=size, color=color)

    def cells(self, x, y, values, w=36, h=32, fills=None, size=14, stroke=INK, **kw):
        """A row of adjoining boxes, as for an array or a tape. fills: {index: colour}."""
        for i, v in enumerate(values):
            self.box(x + i * w, y, w, h, v, fill=(fills or {}).get(i, "#ffffff"), size=size, stroke=stroke, **kw)

    def axes(self, x, y, w, h, xticks, yticks, xlabel="", ylabel="", size=12):
        """Axes with the origin at the lower left corner (x, y). Ticks are (position 0..1, label).
        Returns a function that maps fractions (u, v) of the axes to pixels."""
        self.line([(x, y - h), (x, y), (x + w, y)])
        for u, s in xticks:
            self.line([(x + u * w, y), (x + u * w, y + 5)])
            self.text(x + u * w, y + 15, s, size=size)
        for v, s in yticks:
            self.line([(x - 5, y - v * h), (x, y - v * h)])
            self.text(x - 9, y - v * h, s, size=size, anchor="end")
        if xlabel:
            self.text(x + w / 2, y + 34, xlabel, size=size + 1)
        if ylabel:
            self.text(x, y - h - 14, ylabel, size=size + 1, anchor="start")
        return lambda u, v: (x + u * w, y - v * h)

    def save(self, script):
        """Write <script>.svg next to the script."""
        body = "\n".join(self.lines + self.shapes + self.labels)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
               f'height="{self.h}" font-family="sans-serif">\n{body}\n</svg>\n')
        Path(script).resolve().with_suffix(".svg").write_text(svg, encoding="utf-8")
