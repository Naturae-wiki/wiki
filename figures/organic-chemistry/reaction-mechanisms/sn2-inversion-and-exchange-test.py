"""Top: SN2 reaction of (R)-2-bromobutane with iodide: backside attack, transition state, inverted (S) product.
Bottom: enantiomeric excess against the fraction f of molecules that have exchanged iodide, for 2-iodoalkanes: inversion
at every event gives (1 - f)^2, attack from a random side 1 - f, retention 1.
Used by organic-chemistry/reaction-mechanisms/sn2-reaction."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 520)
S, Y = 46, 118


def carbon(x, side, label):
    """Tetrahedral carbon with the halogen on the right (side 1) or left (side -1); ethyl up, methyl behind, H in front."""
    s = side
    return fig.molecule([("", 0, 0), (label, 1.05 * s, 0), ("C_2H_5", -0.35 * s, 0.95), ("CH_3" if s < 0 else "<H_3C", -0.95 * s, -0.2),
                         ("H", -0.5 * s, -0.8)], [(0, 1, 1), (0, 2, 1), (0, 3, "hash"), (0, 4, "wedge")], x, Y, scale=S)


fig.text(60, Y + 1, "I^−", 17, BLUE)
for d in (-4, 4):
    fig.circle(75, Y - 3 + d, 1.8, BLUE, BLUE, 0.5)
p = carbon(170, 1, "Br")
cx, cy = p[0]
fig.curved(82, Y - 8, 118, cy - 56, cx - 6, cy - 9)
fig.curved(cx + 20, cy - 4, cx + 34, cy - 40, p[1][0] + 1, cy - 12)
fig.text(150, Y + 82, "(R)-2-bromobutane", 13)
fig.arrow(232, Y, 268, Y)

tx, ty = 368, 118
fig.text(tx - 68, ty + 6, "I", 16, BLUE)
fig.text(tx + 68, ty + 6, "Br", 16)
fig.line(tx - 58, ty, tx - 6, ty, BLUE, 2, "5 4")
fig.line(tx + 6, ty, tx + 54, ty, INK, 2, "5 4")
fig.text(tx - 68, ty - 14, "δ−", 13, BLUE)
fig.text(tx + 70, ty - 14, "δ−", 13)
q = fig.molecule([("", 0, 0), ("C_2H_5", 0, 0.95), ("CH_3", 0.42, -0.72), ("H", -0.42, -0.72)], [(0, 1, 1), (0, 2, "hash"), (0, 3, "wedge")],
                 tx, ty - 5, scale=S)
for s in (-1, 1):
    x = tx + 94 * s
    fig.path([(x - 8 * s, 48), (x, 48), (x, 182), (x - 8 * s, 182)], INK, 1.6)
fig.text(tx + 104, 56, "‡", 16)
fig.text(tx, Y + 82, "transition state", 13)
fig.arrow(480, Y, 512, Y)
carbon(576, -1, "I")
fig.text(566, Y + 82, "(S)-2-iodobutane", 13)
fig.text(632, Y + 60, "+ Br^−", 15)
fig.text(330, 24, "Attack from the side opposite to the leaving group", 15, weight="bold")

fig.line(14, 222, 646, 222, "#d0c7ba", 1)
fig.text(330, 246, "What the optical activity says about the side of attack", 15, weight="bold")
x0, x1, yt, yb = 100, 420, 272, 466


def P(f, e):
    return x0 + (x1 - x0) * f, yb - (yb - yt) * e


fig.line(x0, yt - 6, x0, yb)
fig.line(x0, yb, x1, yb)
for v in (0, 0.5, 1):
    fig.line(x0 - 4, P(0, v)[1], x0, P(0, v)[1])
    fig.text(x0 - 8, P(0, v)[1] + 5, f"{v:g}", 13, anchor="end")
    fig.line(P(v, 0)[0], yb, P(v, 0)[0], yb + 4)
    fig.text(P(v, 0)[0], yb + 19, f"{v:g}", 13)
fig.raw(f'<text transform="translate(52 {(yt + yb) / 2:.0f}) rotate(-90)" font-size="13" fill="{INK}" text-anchor="middle">enantiomeric excess</text>')
fig.text((x0 + x1) / 2, 506, "fraction f of molecules that have exchanged iodide", 13)
F = [k / 60 for k in range(61)]
fig.path([P(0, 1), P(1, 1)], GREEN, 2, "7 4")
fig.path([P(0, 1), P(1, 0)], OCHRE, 2, "2 4")
fig.path([P(f, (1 - f) ** 2) for f in F], RED, 2.6)
fig.line(P(0.5, 0)[0], yb, P(0.5, 0.5)[0], P(0, 0.5)[1], "#a89f92", 1, "3 3")
fig.circle(*P(0.5, 0.25), 4.5, RED, RED)
fig.text(P(0.5, 0.25)[0] - 9, P(0, 0.25)[1] + 13, "0.25", 13, RED, "end")
fig.text(x1 + 12, P(0, 1)[1] + 5, "same side: no loss", 13, GREEN, "start")
fig.text(P(0.72, 0)[0], P(0, 0.42)[1], "random side: 1 − f", 13, OCHRE, "start")
fig.text(x1 + 12, P(0, 0.12)[1] - 6, "opposite side: (1 − f)^2", 13, RED, "start")
fig.text(x1 + 12, P(0, 0.12)[1] + 12, "(observed)", 13, RED, "start")
fig.save(__file__)
