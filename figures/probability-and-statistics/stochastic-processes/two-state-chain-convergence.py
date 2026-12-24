"""A two-state Markov chain and its approach to the stationary distribution.

Left: the states with their transition probabilities. Right: the probability of state 1
against the step number, starting surely in state 1 or surely in state 2.
Used by content/probability-and-statistics/stochastic-processes/markov-chains.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/probability-and-statistics/stochastic-processes/two-state-chain-convergence.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1.0, dash=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dash}/>')


def line(pts, color=INK, width=1.8, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


def dot(kind, x, y, color, r=3.5):
    if kind == "circle":
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')
    elif kind == "square":
        out.append(f'<rect x="{x - r:.1f}" y="{y - r:.1f}" width="{2 * r}" height="{2 * r}" fill="{color}"/>')
    else:
        out.append(f'<path d="M{x:.1f} {y - r - 1:.1f}l{r + 1} {2 * r}h-{2 * r + 2}z" fill="{color}"/>')


def scale(a, b, pa, pb):
    """Linear map sending the data interval [a, b] to the pixels [pa, pb]."""
    return lambda v: pa + (v - a) / (b - a) * (pb - pa)


def num(v):
    return f"{v:g}".replace("-", "−")


def axes(X, Y, xr, yr, xt, yt):
    """Frame at the left and bottom of a plot, with numbered ticks."""
    path(f"M{X(xr[0]):.1f} {Y(yr[1]):.1f}V{Y(yr[0]):.1f}H{X(xr[1]):.1f}"
         + "".join(f"M{X(v):.1f} {Y(yr[0]):.1f}v4" for v in xt)
         + "".join(f"M{X(xr[0]):.1f} {Y(v):.1f}h-4" for v in yt))
    for v in xt:
        text(X(v), Y(yr[0]) + 17, num(v), "middle")
    for v in yt:
        text(X(xr[0]) - 7, Y(v) + 4, num(v), "end")


def save(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([svg, *out, "</svg>"]) + "\n", encoding="utf-8")


P = ((0.9, 0.1), (0.5, 0.5))

# --- Left: the states and the transition probabilities ---
for x, name in ((85, "1"), (235, "2")):
    out.append(f'<circle cx="{x}" cy="150" r="27" fill="none" stroke="{INK}" stroke-width="2"/>')
    text(x, 155, name, "middle", extra=' font-size="15"')
path("M108 131Q160 96 210 129M210 129l-10 -1M210 129l-6 -8", RED, 2)
path("M212 169Q160 204 110 171M110 171l10 1M110 171l6 8", BLUE, 2, "")
path("M70 126C45 78 125 78 100 126M100 126l-1 -10M100 126l8 -6", INK, 1.6)
path("M220 126C195 78 275 78 250 126M250 126l-1 -10M250 126l8 -6", INK, 1.6)
text(160, 103, "0.1", "middle", RED)
text(160, 206, "0.5", "middle", BLUE)
text(85, 80, "0.9", "middle")
text(235, 80, "0.5", "middle")
text(160, 240, "arrows leaving each state sum to 1", "middle")

# --- Right: probability of state 1 from the two extreme starts ---
X, Y = scale(0, 8, 350, 640), scale(0, 1, 250, 30)
axes(X, Y, (0, 8), (0, 1), range(9), (0, 0.2, 0.4, 0.6, 0.8, 1))
line([(X(0), Y(5 / 6)), (X(8), Y(5 / 6))], INK, 1.4, "6 4")
for start, color, kind in ((1.0, RED, "circle"), (0.0, BLUE, "square")):
    pts, p = [], start
    for t in range(9):
        pts.append((X(t), Y(p)))
        p = p * P[0][0] + (1 - p) * P[1][0]
    line(pts, color, 1.4)
    for x, y in pts:
        dot(kind, x, y, color)
text(X(1.1), Y(0.945), "start in state 1", color=RED)
text(X(1.35), Y(0.48), "start in state 2", color=BLUE)
text(X(8), Y(5 / 6) + 26, "stationary value 5/6", "end")
text(X(4), 288, f"step {it('t')}", "middle")
vtext(310, 140, "probability of state 1")
save(660, 300)
