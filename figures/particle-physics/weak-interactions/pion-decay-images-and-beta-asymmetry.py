"""Images of pion decay under P, C and CP, and the electron asymmetry of a polarized beta source.

Left: pi+ -> mu+ nu at rest with momenta (thin arrows) and spins (thick arrows); only the original
and the CP image occur. Right: angular distribution 1 - (v/c) cos(theta) of the electrons of fully
polarized cobalt-60 at the largest electron energy (kinetic energy 0.318 MeV), its parity image
and the isotropic distribution of an unpolarized source (dotted).
Used by content/particle-physics/weak-interactions/v-minus-a-structure.md.
Run: python figures/particle-physics/weak-interactions/pion-decay-images-and-beta-asymmetry.py
"""

from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def text(x, y, s, anchor="start", color=INK, size=12, box=0):
    """Text at (x, y); box > 0 puts a white rectangle of that width behind it."""
    left = {"start": x, "middle": x - box / 2, "end": x - box}[anchor]
    rect = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{box + 4}" height="15" fill="#fff"/>'
    return (rect if box else "") + (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
                                    f'fill="{color}" font-size="{size}">{s}</text>')


def line(pts, color=INK, dash="", width=2):
    """Polyline through pixel points."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


class Axes:
    """Linear or logarithmic plot frame mapping data to pixels."""

    def __init__(self, box, xlim, ylim, logx=False, logy=False):
        self.x0, self.y0, self.x1, self.y1 = box  # left, top, right, bottom
        self.fx = log10 if logx else float
        self.fy = log10 if logy else float
        self.xlim, self.ylim = [self.fx(v) for v in xlim], [self.fy(v) for v in ylim]

    def x(self, v):
        a, b = self.xlim
        return self.x0 + (self.fx(v) - a) / (b - a) * (self.x1 - self.x0)

    def y(self, v):
        a, b = self.ylim
        return self.y1 - (self.fy(v) - a) / (b - a) * (self.y1 - self.y0)

    def curve(self, f, xs, color, dash="", width=2):
        """Curve y = f(x), keeping the points inside the frame."""
        pts = [(self.x(v), self.y(f(v))) for v in xs]
        return line([p for p in pts if self.y0 - 1 <= p[1] <= self.y1 + 1], color, dash, width)

    def frame(self, xticks, yticks, xlabel, ylabel):
        """Axes with (value, label) ticks."""
        out = [line([(self.x0, self.y0), (self.x0, self.y1), (self.x1, self.y1)], width=1)]
        for v, s in xticks:
            out.append(line([(self.x(v), self.y1), (self.x(v), self.y1 + 4)], width=1))
            out.append(text(self.x(v), self.y1 + 17, s, "middle"))
        for v, s in yticks:
            out.append(line([(self.x0 - 4, self.y(v)), (self.x0, self.y(v))], width=1))
            out.append(text(self.x0 - 7, self.y(v) + 4, s, "end"))
        out.append(text((self.x0 + self.x1) / 2, self.y1 + 36, xlabel, "middle"))
        out.append(f'<text transform="translate({self.x0 - 42} {(self.y0 + self.y1) / 2:.0f}) '
                   f'rotate(-90)" text-anchor="middle">{ylabel}</text>')
        return "\n".join(out)


def save(out, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
            f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" '
            f'fill="{INK}" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text(
        "\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


def arrow(x0, x1, y, color, width):
    """Horizontal arrow from x0 to x1."""
    s, h = (1 if x1 > x0 else -1), 3 + width
    return (line([(x0, y), (x1 - s * h, y)], color, width=width)
            + f'<polygon points="{x1},{y} {x1 - s * 2 * h},{y - h} {x1 - s * 2 * h},{y + h}" '
              f'fill="{color}"/>')


def decay(cx, cy, title, names, momenta, spins, occurs):
    """Box with a decay at rest; momenta and spins are signs along the horizontal axis."""
    col = GREEN if occurs else RED
    dash = "" if occurs else ' stroke-dasharray="6 4"'
    out = [f'<rect x="{cx - 78}" y="{cy - 56}" width="156" height="118" fill="none" '
           f'stroke="{col}" stroke-width="1.5"{dash}/>',
           text(cx - 72, cy - 41, title, size=11),
           text(cx + 72, cy - 41, "occurs" if occurs else "never seen", "end", col, 11),
           f'<circle cx="{cx}" cy="{cy}" r="4" fill="{INK}"/>', text(cx, cy + 18, names[0], "middle")]
    for name, p, s in zip(names[1:], momenta, spins):
        x = cx + 42 * p
        out += [arrow(cx + 9 * p, cx + 68 * p, cy, INK, 1.2), text(x, cy - 10, name, "middle"),
                arrow(x - 15 * s, x + 15 * s, cy + 34, BLUE, 3.5)]
    return "\n".join(out)


out = [decay(88, 82, "original", ("π⁺", "μ⁺", "ν"), (-1, 1), (1, -1), True),
       decay(256, 82, "P image", ("π⁺", "μ⁺", "ν"), (1, -1), (1, -1), False),
       decay(88, 212, "C image", ("π⁻", "μ⁻", "ν̄"), (-1, 1), (1, -1), False),
       decay(256, 212, "CP image", ("π⁻", "μ⁻", "ν̄"), (1, -1), (1, -1), True),
       arrow(20, 50, 295, INK, 1.2), text(56, 299, "momentum"),
       arrow(150, 180, 295, BLUE, 3.5), text(187, 299, "spin", color=BLUE)]
gamma = 1 + 0.318 / 0.510999
V = (1 - 1 / gamma**2) ** 0.5
R = Axes((410, 26, 645, 250), (-1, 1), (0, 2))
out += [R.frame([(v, f"{v:g}".replace("-", "−")) for v in (-1, -0.5, 0, 0.5, 1)],
                [(v, f"{v:g}") for v in (0, 0.5, 1, 1.5, 2)],
                "cos θ (electron, nuclear spin)", "relative intensity"),
        R.curve(lambda c: 1.0, [-1, 1], INK, "2 3", 1.5),
        R.curve(lambda c: 1 - V * c, [-1, 1], BLUE, width=2.5),
        R.curve(lambda c: 1 + V * c, [-1, 1], RED, "8 4"),
        text(R.x(-0.95), R.y(1.86), "real electrons", color=BLUE),
        text(R.x(0.95), R.y(1.86), "parity image", "end", RED)]
save(out, 660, 312)
