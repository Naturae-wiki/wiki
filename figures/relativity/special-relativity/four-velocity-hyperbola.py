"""Four-velocities of bodies with different speeds, and along an accelerated worldline.

Left: the four-velocity U/c = (gamma, gamma*beta) for u = 0, 0.6 c and 0.8 c. Whatever the speed,
its tip lies on the hyperbola of interval 1. Right: worldline of a body with constant proper
acceleration alpha, in units of c^2/alpha, with U/c (solid) and the four-acceleration A/alpha
(dashed) at proper times 0, 0.6 and 1.2 c/alpha. The two arrows are mirror images in the light
direction, which is what orthogonality looks like on the diagram.
Used by content/relativity/special-relativity/four-vectors.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/special-relativity/four-velocity-hyperbola.py
"""
from math import cosh, sinh, sqrt
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 372


def path(pts, color, width=1.5, dash="", arrow=False):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    s = f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'
    if arrow:
        (x0, y0), (x1, y1) = pts[-2:]
        n = sqrt((x1 - x0)**2 + (y1 - y0)**2)
        ux, uy = (x1 - x0) / n, (y1 - y0) / n
        s += (f'<polygon points="{x1:.1f},{y1:.1f} {x1 - 10 * ux - 4 * uy:.1f},{y1 - 10 * uy + 4 * ux:.1f} '
              f'{x1 - 10 * ux + 4 * uy:.1f},{y1 - 10 * uy - 4 * ux:.1f}" fill="{color}"/>')
    return s


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


# --- Left: tips of U/c on the unit hyperbola ---
def p(x, w):
    return 46 + 128 * x, 326 - 128 * w


out += [path([p(0, 0), p(2.05, 0)], INK, 1.5, arrow=True), path([p(0, 0), p(0, 2.3)], INK, 1.5, arrow=True)]
out.append(path([p(0, 0), p(2, 2)], OCHRE, 4))
out.append(path([p(sinh(i / 16), cosh(i / 16)) for i in range(23)], RED, 1.5, "2 3"))
for beta, label in ((0, "0"), (.6, "0.6 c"), (.8, "0.8 c")):
    g = 1 / sqrt(1 - beta * beta)
    out.append(path([p(0, 0), p(g * beta, g)], BLUE, 2.4, arrow=True))
    x, y = p(g * beta, g)
    out.append(text(x + (12 if beta == 0 else -8), y + (22 if beta == 0 else -9), f"u = {label}", BLUE,
                    "start" if beta == 0 else "end"))
out.append(text(p(0, 1)[0] - 14, p(0, 1)[1] + 5, "1"))
out.append(text(p(2, 2)[0] + 9, p(2, 2)[1] + 28, "light"))
out.append(text(p(1, 0)[0], p(0, 0)[1] + 24, "space part of U/c, that is γu/c"))
out.append(f'<text transform="translate(18 {p(0, 1.65)[1]:.1f}) rotate(-90)" text-anchor="middle">'
           f'time part, γ</text>')


# --- Right: uniformly accelerated worldline ---
def q(x, w):
    return 398 + 80 * x, 326 - 80 * w


out += [path([q(0, 0), q(2.95, 0)], INK, 1.5, arrow=True), path([q(0, 0), q(0, 3.65)], INK, 1.5, arrow=True)]
out.append(path([q(cosh(i / 12) - 1, sinh(i / 12)) for i in range(24)], INK, 3))
for tau in (0, .6, 1.2):
    x, w = cosh(tau) - 1, sinh(tau)
    out.append(path([q(x, w), q(x + sinh(tau), w + cosh(tau))], BLUE, 2.4, arrow=True))
    out.append(path([q(x, w), q(x + cosh(tau), w + sinh(tau))], RED, 2.4, "7 4", arrow=True))
    out.append(f'<circle cx="{q(x, w)[0]:.1f}" cy="{q(x, w)[1]:.1f}" r="4.5" fill="{INK}"/>')
out.append(text(q(.09, .9)[0] - 13, q(0, .9)[1], "U", BLUE, "end"))
out.append(text(q(1, 0)[0] - 4, q(0, 0)[1] - 8, "A", RED))
x, w = cosh(1.2) - 1, sinh(1.2)
out.append(text(q(x + sinh(1.2), 0)[0] - 26, q(0, w + cosh(1.2))[1] + 6, "U", BLUE))
out.append(text(q(x + cosh(1.2), 0)[0] - 2, q(0, w + sinh(1.2))[1] + 24, "A", RED))
out.append(text(q(1.45, 0)[0], q(0, 0)[1] + 24, "position x"))
out.append(f'<text transform="translate(382 {q(0, 2.6)[1]:.1f}) rotate(-90)" text-anchor="middle">time ct</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
