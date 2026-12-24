"""Which frequency ratios are "far from every resonance".

Left: around each fraction p/q the strip of half-width gamma / q^(tau + 1) is removed
(gamma = 0.1, tau = 1.5), for denominators up to 1, 2, 3, 5, 10 and 40; the share that is left is
printed beside each bar. The inverse golden mean is never removed.
Right: q |q alpha - p|, with p the nearest integer, for the golden mean and for pi - 3.

Used by content/mechanics/integrable-systems-and-perturbations/kam-theorem.md. Hand-built SVG, no matplotlib.
Run: python figures/mechanics/integrable-systems-and-perturbations/diophantine-gaps.py
"""
from math import gcd, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # figures/naturae.py
W, H = 660, 330


class Panel:
    """Maps data coordinates to pixels in the box (left, top, right, bottom)."""

    def __init__(self, box, xr, yr):
        self.box, self.xr, self.yr = box, xr, yr

    def x(self, v):
        l, _, r, _ = self.box
        return l + (v - self.xr[0]) / (self.xr[1] - self.xr[0]) * (r - l)

    def y(self, v):
        _, t, _, b = self.box
        return b - (v - self.yr[0]) / (self.yr[1] - self.yr[0]) * (b - t)

    def line(self, pts, color=INK, width=1.5, dash=""):
        """Polyline through data points, rounded to 0.1 px."""
        d = "M" + "L".join(f"{self.x(a):.1f} {self.y(b):.1f}" for a, b in pts)
        d = d.replace(".0 ", " ").replace(".0L", "L")
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'

    def frame(self, xticks, yticks):
        """Axes on the left and bottom, with (value, label) ticks."""
        l, t, r, b = self.box
        d = f"M{l} {t}V{b}H{r}"
        d += "".join(f"M{self.x(v):.1f} {b}v4" for v, _ in xticks)
        d += "".join(f"M{l} {self.y(v):.1f}h-4" for v, _ in yticks)
        out = [f'<path d="{d}" fill="none" stroke="{INK}"/>']
        out += [text(self.x(v), b + 17, s, "middle") for v, s in xticks]
        out += [text(l - 7, self.y(v) + 4, s, "end") for v, s in yticks]
        return "\n".join(out)


def text(x, y, s, anchor="start", color=INK, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def vtext(x, y, s):
    return f'<text transform="translate({x} {y:.0f}) rotate(-90)" text-anchor="middle">{s}</text>'


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


GAMMA, TAU = 0.1, 1.5
GOLD = (sqrt(5) - 1) / 2


def removed(qmax):
    """Union of the excluded strips inside [0, 1], as a list of disjoint intervals."""
    strips = []
    for q in range(1, qmax + 1):
        h = GAMMA / q ** (TAU + 1)
        strips += [(max(0, p / q - h), min(1, p / q + h)) for p in range(q + 1) if gcd(p, q) == 1]
    merged = []
    for a, b in sorted(strips):
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(b, merged[-1][1])
        else:
            merged.append([a, b])
    return merged


out = []
left = Panel((62, 36, 310, 272), (0, 1), (0, 6))
out.append(text(186, 20, "ratios kept (dark) as strips are cut", "middle"))
for row, qmax in enumerate((1, 2, 3, 5, 10, 40)):
    y, gaps = 42 + 38 * row, removed(qmax)
    kept, start = [], 0.0
    for a, b in gaps:
        if a > start:
            kept.append((start, a))
        start = b
    d = "".join(f"M{left.x(a):.1f} {y}H{left.x(b):.1f}" for a, b in kept)
    out.append(f'<path d="{d}" stroke="{BLUE}" stroke-width="20" fill="none"/>')
    out.append(text(54, y + 4, f"{qmax}", "end"))
    out.append(text(318, y + 4, f"{100 * sum(b - a for a, b in kept):.0f}%"))
gx = left.x(GOLD)
out.append(f'<path d="M{gx:.1f} 28V281" stroke="{RED}" stroke-width="1.6" stroke-dasharray="6 3"/>')
out.append(f'<path d="M62 262H310M62 262v4M186 262v4M310 262v4" stroke="{INK}" fill="none"/>')
out += [text(left.x(v), 279, s, "middle") for v, s in ((0, "0"), (0.5, "0.5"), (1, "1"))]
out.append(text(gx, 293, "0.618", "middle", RED))
out.append(text(186, 311, "frequency ratio", "middle"))
out.append(vtext(18, 142, f"largest denominator {it('q')}"))

right = Panel((420, 36, 640, 262), (0, 120), (-3, 0.2))
out.append(right.frame([(v, str(v)) for v in range(0, 121, 40)],
                       [(-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1")]))


def quality(alpha, q):
    """log10 of q |q alpha - p|, p the nearest integer."""
    return log10(q * abs(q * alpha - round(q * alpha)))


for alpha, color, marks in ((GOLD, RED, (1, 2, 3, 5, 8, 13, 21, 34, 55, 89)), (pi - 3, OCHRE, (7, 106, 113))):
    for q in marks:
        x, y = right.x(q), right.y(quality(alpha, q))
        if color == RED:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{RED}"/>')
        else:
            out.append(f'<path d="M{x - 4:.1f} {y - 4:.1f}h8v8h-8z" fill="none" stroke="{OCHRE}" stroke-width="2"/>')
flat = right.y(log10(1 / sqrt(5)))
out.append(f'<path d="M420 {flat:.1f}H640" stroke="{INK}" stroke-dasharray="2 3"/>')
out.append(text(right.x(118), flat + 18, "golden mean: never below 0.38", "end", RED))
out.append(text(right.x(8), right.y(quality(pi - 3, 7)) + 24, "π − 3 near 1/7", "start", OCHRE))
out.append(text(right.x(113) - 9, right.y(quality(pi - 3, 113)) + 4, "π − 3 near 16/113", "end", OCHRE))
out.append(text(530, 20, "how well fractions fit", "middle"))
out.append(text(530, 311, f"denominator {it('q')}", "middle"))
out.append(vtext(371, 149, f"{it('q')} |{it('q')}{it('α')} − {it('p')}|"))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")
