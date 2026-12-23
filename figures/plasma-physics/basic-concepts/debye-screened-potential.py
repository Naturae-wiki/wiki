"""Debye screening of a point charge in a plasma.

Left: bare Coulomb potential 1/x and screened potential exp(-x)/x, in units of
q / (4 pi eps0 lambda_D), with x = r / lambda_D. Right: the total charge inside a sphere of
radius r (test charge plus screening cloud), Q(r) / q = (1 + x) exp(-x).
Used by content/plasma-physics/basic-concepts/debye-length.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/plasma-physics/basic-concepts/debye-screened-potential.py
"""
import math
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H, TOP, BOT, WIDE = 640, 290, 20, 235, 230


def panel(left, xmax, ymax, xticks, yticks, ylabel):
    """Axes with ticks; returns the SVG parts and the data-to-pixel map."""
    def at(x, y):
        return left + x / xmax * WIDE, BOT - y / ymax * (BOT - TOP)

    out = [f'<path d="M{left} {TOP}V{BOT}H{left + WIDE}" fill="none" stroke="{INK}"/>']
    for x in xticks:
        px = at(x, 0)[0]
        out.append(f'<path d="M{px:.0f} {BOT}v4" stroke="{INK}"/>'
                   f'<text x="{px:.0f}" y="{BOT + 17}" text-anchor="middle">{x}</text>')
    for y in yticks:
        py = at(0, y)[1]
        out.append(f'<path d="M{left} {py:.0f}h-4" stroke="{INK}"/>'
                   f'<text x="{left - 7}" y="{py + 4:.0f}" text-anchor="end">{y}</text>')
    out.append(f'<text x="{left + WIDE / 2:.0f}" y="{BOT + 38}" text-anchor="middle">r / λ_D</text>'
               f'<text transform="translate({left - 36} {(TOP + BOT) / 2:.0f}) rotate(-90)" '
               f'text-anchor="middle">{ylabel}</text>')
    return out, at


def curve(at, f, x0, x1, color, dash="", n=40):
    """Points are closer together at small x, where the curves are steep."""
    xs = [x0 + (x1 - x0) * (i / n) ** 1.7 for i in range(n + 1)]
    pts = " ".join("{:.1f},{:.1f}".format(*at(x, f(x))) for x in xs)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2"{da}/>'


def text(at, x, y, s, color, anchor="start"):
    px, py = at(x, y)
    return f'<text x="{px:.0f}" y="{py:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def main():
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    a, at = panel(55, 5, 4, range(6), range(5), "φ in units of q / 4πε₀λ_D")
    x_top = 0.2039  # exp(-x) / x = 4 here: the curve meets the top of the frame
    a += [curve(at, lambda x: 1 / x, 0.25, 5, BLUE, "6 4"),
          curve(at, lambda x: math.exp(-x) / x, x_top, 5, RED),
          text(at, 1.25, 1.05, "bare Coulomb", BLUE), text(at, 1.25, 2.4, "screened", RED)]
    (x1, y1), (x2, y2) = at(1.2, 2.4), at(0.42, math.exp(-0.42) / 0.42)
    a.append(f'<path d="M{x1:.0f} {y1:.0f}L{x2:.1f} {y2:.1f}" stroke="{RED}" stroke-width="0.8"/>')

    b, at = panel(385, 8, 1.15, range(0, 9, 2), (0, 0.5, 1), "charge inside r,  Q(r) / q")
    b += [curve(at, lambda x: 1, 0, 8, BLUE, "6 4", 1),
          curve(at, lambda x: (1 + x) * math.exp(-x), 0, 8, RED),
          text(at, 8, 1.04, "no plasma", BLUE, "end"), text(at, 3.1, 0.24, "charge and its cloud", RED),
          text(at, 1.4, 0.74, "74% left at r = λ_D", INK)]
    b.append('<circle cx="{:.1f}" cy="{:.1f}" r="4"/>'.format(*at(1, 2 / math.e)))
    svg += a + b + ["</svg>"]
    Path(__file__).with_suffix(".svg").write_text("\n".join(svg) + "\n")


if __name__ == "__main__":
    main()
