"""Helpers for hand-built SVG figures in the chemistry areas (no matplotlib, no other dependency).

    import sys
    from pathlib import Path
    sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
    from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

    fig = Svg(660, 300)
    fig.text(330, 24, "Ethanoic acid, CH_3COOH")          # _ and ^ make sub- and superscripts
    fig.molecule(ATOMS, BONDS, x=200, y=150, scale=34)    # see Svg.molecule
    fig.arrow(280, 150, 360, 150)                          # reaction arrow
    fig.curved(210, 120, 250, 90, 290, 140, color=RED)     # electron-pair arrow
    fig.save(__file__)
"""
import re
from math import atan2, cos, hypot, sin
from pathlib import Path
from xml.sax.saxutils import escape

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
PAPER = "#fbf8f2"  # the light panel the site puts behind figures


def _n(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def rich(s, size):
    """Escape s and turn _x, _{..}, ^x, ^{..} into sub- and superscripts."""
    out, last = [], 0
    for m in re.finditer(r"([_^])(\{[^}]*\}|\d+|.)", s):
        out.append(escape(s[last:m.start()]))
        body = escape(m.group(2).strip("{}"))
        d = 0.28 * size if m.group(1) == "_" else -0.38 * size
        out.append(f'<tspan font-size="{_n(0.72 * size)}" dy="{_n(d)}">{body}</tspan>'
                   f'<tspan font-size="{_n(0.1)}" dy="{_n(-d)}">\u200b</tspan>')
        last = m.end()
    out.append(escape(s[last:]))
    return "".join(out)


def _width(s, size):
    plain = re.sub(r"[_^]\{?|\}", "", s)
    subs = sum(len(m.strip("{}")) for m in re.findall(r"[_^](\{[^}]*\}|\d+|.)", s))
    return (0.66 * (len(plain) - subs) + 0.45 * subs) * size


class Svg:
    def __init__(self, width, height, font=14):
        self.w, self.h, self.font, self.parts, self.heads = width, height, font, [], set()

    def raw(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=None, color=INK, anchor="middle", weight=None, italic=False, box=False):
        size = size or self.font
        if box:
            w = _width(s, size)
            x0 = {"middle": x - w / 2, "start": x, "end": x - w}[anchor]
            self.rect(x0 - 2, y - 0.85 * size, w + 4, 1.15 * size, fill=PAPER, stroke="none")
        extra = (f' font-weight="{weight}"' if weight else "") + (' font-style="italic"' if italic else "")
        self.raw(f'<text x="{_n(x)}" y="{_n(y)}" font-size="{_n(size)}" fill="{color}" '
                 f'text-anchor="{anchor}"{extra}>{rich(s, size)}</text>')

    def line(self, x1, y1, x2, y2, color=INK, width=1.6, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.raw(f'<line x1="{_n(x1)}" y1="{_n(y1)}" x2="{_n(x2)}" y2="{_n(y2)}" stroke="{color}" '
                 f'stroke-width="{width}" stroke-linecap="round"{d}/>')

    def path(self, points, color=INK, width=2, dash=None, fill="none", close=False):
        d = "M" + "L".join(f"{_n(x)},{_n(y)}" for x, y in points) + ("Z" if close else "")
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.raw(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"{da}/>')

    def circle(self, x, y, r, fill="none", stroke=INK, width=1.5):
        self.raw(f'<circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')

    def rect(self, x, y, w, h, fill="none", stroke=INK, width=1.5, rx=0):
        self.raw(f'<rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h)}" rx="{rx}" fill="{fill}" '
                 f'stroke="{stroke}" stroke-width="{width}"/>')

    def _head(self, x, y, angle, color, size=8, half=0):
        """Arrow head with the tip at (x, y). half: 0 both barbs, 1 or -1 only one."""
        p = [(x, y)]
        for side in (1, -1):
            if half in (0, side):
                p.append((x - size * cos(angle) + side * 0.45 * size * sin(angle),
                          y - size * sin(angle) - side * 0.45 * size * cos(angle)))
        if half:
            p.append((x - size * cos(angle), y - size * sin(angle)))
        self.raw('<polygon points="' + " ".join(f"{_n(a)},{_n(b)}" for a, b in p) + f'" fill="{color}"/>')

    def arrow(self, x1, y1, x2, y2, color=INK, width=1.6, dash=None, both=False):
        """Straight arrow; both=True puts a head at each end (resonance)."""
        a = atan2(y2 - y1, x2 - x1)
        self.line(x1 + (6 * cos(a) if both else 0), y1 + (6 * sin(a) if both else 0),
                  x2 - 6 * cos(a), y2 - 6 * sin(a), color, width, dash)
        self._head(x2, y2, a, color)
        if both:
            self._head(x1, y1, atan2(y1 - y2, x1 - x2), color)

    def equilibrium(self, x1, y, x2, color=INK):
        """Two opposed half arrows."""
        self.line(x1, y - 3, x2 - 2, y - 3, color)
        self._head(x2, y - 3, 0, color, half=1)
        self.line(x1 + 2, y + 3, x2, y + 3, color)
        self._head(x1, y + 3, atan2(0, -1), color, half=1)

    def curved(self, x1, y1, cx, cy, x2, y2, color=RED, width=1.8, fishhook=False):
        """Curved arrow from (x1, y1) to (x2, y2) bending toward (cx, cy): an electron pair,
        or one electron with fishhook=True."""
        a = atan2(y2 - cy, x2 - cx)
        self.raw(f'<path d="M{_n(x1)},{_n(y1)}Q{_n(cx)},{_n(cy)} {_n(x2 - 5 * cos(a))},{_n(y2 - 5 * sin(a))}" '
                 f'fill="none" stroke="{color}" stroke-width="{width}"/>')
        self._head(x2, y2, a, color, half=1 if fishhook else 0)

    def molecule(self, atoms, bonds, x, y, scale=34, size=None, color=INK, width=1.7, colors=None):
        """Draw a structure centred on (x, y).

        atoms: list of (label, ax, ay) in bond lengths, y upward; an empty label is a carbon vertex.
               Labels take _ and ^; the first letter group sits on the atom (OH, NH_2, CH_3), a label
               starting with "<" is written leftward so that its last atom sits there ("<HO", "<H_3C").
        bonds: list of (i, j, kind): 1, 2, 3, "a" (aromatic), "wedge", "hash" (narrow end at i), "dash".
        colors: optional {atom index: colour of its label}.
        Returns the pixel positions of the atoms, for arrows and annotations.
        """
        size = size or self.font + 1
        colors = colors or {}
        mx = (min(a[1] for a in atoms) + max(a[1] for a in atoms)) / 2
        my = (min(a[2] for a in atoms) + max(a[2] for a in atoms)) / 2
        pos = [(x + (a[1] - mx) * scale, y - (a[2] - my) * scale) for a in atoms]
        nb = {i: [] for i in range(len(atoms))}
        for i, j, _ in bonds:
            nb[i].append(j)
            nb[j].append(i)
        for i, j, kind in bonds:
            (x1, y1), (x2, y2) = pos[i], pos[j]
            d = hypot(x2 - x1, y2 - y1)
            ux, uy = (x2 - x1) / d, (y2 - y1) / d
            gap = 0.62 * size
            if atoms[i][0]:
                x1, y1 = x1 + gap * ux, y1 + gap * uy
            if atoms[j][0]:
                x2, y2 = x2 - gap * ux, y2 - gap * uy
            nx, ny = -uy, ux
            if kind == "wedge":
                h = 0.11 * scale
                self.raw(f'<polygon points="{_n(x1)},{_n(y1)} {_n(x2 + h * nx)},{_n(y2 + h * ny)} '
                         f'{_n(x2 - h * nx)},{_n(y2 - h * ny)}" fill="{color}"/>')
            elif kind == "hash":
                for k in range(1, 7):
                    t, h = k / 6, 0.11 * scale * k / 6
                    px, py = x1 + t * (x2 - x1), y1 + t * (y2 - y1)
                    self.line(px + h * nx, py + h * ny, px - h * nx, py - h * ny, color, 1.4)
            elif kind == "dash":
                self.line(x1, y1, x2, y2, color, width, "4 4")
            elif kind in (2, "a"):
                # second line on the side with more neighbours (inside a ring); centred if symmetric
                side = 0
                for k in [n for n in nb[i] if n != j] + [n for n in nb[j] if n != i]:
                    s = (pos[k][0] - pos[i][0]) * nx + (pos[k][1] - pos[i][1]) * ny
                    side += (s > 1) - (s < -1)
                o = 0.13 * scale
                if side == 0:
                    for s in (-0.5, 0.5):
                        self.line(x1 + s * o * nx, y1 + s * o * ny, x2 + s * o * nx, y2 + s * o * ny, color, width)
                else:
                    s = 1 if side > 0 else -1
                    a1 = 0 if atoms[i][0] else 0.12 * scale
                    a2 = 0 if atoms[j][0] else 0.12 * scale
                    self.line(x1, y1, x2, y2, color, width)
                    self.line(x1 + s * o * nx + a1 * ux, y1 + s * o * ny + a1 * uy,
                              x2 + s * o * nx - a2 * ux, y2 + s * o * ny - a2 * uy,
                              color, width, "4 3" if kind == "a" else None)
            else:
                self.line(x1, y1, x2, y2, color, width)
                if kind == 3:
                    for s in (-1, 1):
                        o = 0.12 * scale * s
                        self.line(x1 + o * nx, y1 + o * ny, x2 + o * nx, y2 + o * ny, color, width)
        for i, (label, *_) in enumerate(atoms):
            if not label:
                continue
            (ax, ay), c = pos[i], colors.get(i, color)
            if label.startswith("<"):
                self.text(ax + 0.36 * size, ay + 0.36 * size, label[1:], size, c, "end")
            elif re.fullmatch(r"[A-Z][a-z]?", label):
                self.text(ax, ay + 0.36 * size, label, size, c)
            else:
                self.text(ax - 0.36 * size, ay + 0.36 * size, label, size, c, "start")
        return pos

    def save(self, script):
        out = Path(script).with_suffix(".svg")
        out.write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
            f'viewBox="0 0 {self.w} {self.h}" font-family="Helvetica, Arial, sans-serif">\n'
            + "\n".join(self.parts) + "\n</svg>\n", encoding="utf-8")
