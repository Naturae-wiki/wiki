"""Top: HOMO of buta-1,3-diene and of hexa-1,3,5-triene (Hueckel coefficients) with the rotation of the chain ends
that joins lobes of the same sign. Bottom: HOMO and LUMO face to face in a [4+2] and a [2+2] cycloaddition.
Used by organic-chemistry/reaction-mechanisms/pericyclic-reactions."""
import sys
from math import pi, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

fig = Svg(660, 520)
FILL = {1: "#7d9fb8", -1: "#fbf8f2"}


def coefficients(n, j):
    return [sqrt(2 / (n + 1)) * sin(j * k * pi / (n + 1)) for k in range(1, n + 1)]


def orbital(x, y, c, scale=46):
    """p orbital seen from the side; size follows |c|, the shaded lobe is the positive one."""
    h = scale * abs(c)
    s = 1 if c > 0 else -1
    for up in (1, -1):
        fig.raw(f'<ellipse cx="{x:.1f}" cy="{y - up * h / 2:.1f}" rx="{0.36 * h:.1f}" ry="{h / 2:.1f}" '
                f'fill="{FILL[s * up]}" stroke="{INK}" stroke-width="1.3"/>')


def chain(xs, ys, cs, scale=46):
    fig.path(list(zip(xs, ys)), INK, 1.8)
    for x, y, c in sorted(zip(xs, ys, cs), key=lambda t: t[1]):
        orbital(x, y, c, scale)


def turn(x, y, d):
    """Rotation arrow over the top lobe; d = 1 toward the right."""
    fig.curved(x - 17 * d, y - 40, x, y - 58, x + 18 * d, y - 38, RED)


Y = 128
for x0, n, title, mode, dirs, prod in ((165, 4, "4 π electrons: HOMO ψ_2", "conrotatory", (1, 1), "ends: opposite signs on top"),
                                       (495, 6, "6 π electrons: HOMO ψ_3", "disrotatory", (1, -1), "ends: same sign on top")):
    c = coefficients(n, n // 2)
    print(n, [round(v, 2) for v in c])
    if n == 4:
        xs, ys = [-62, -34, 34, 62], [0, -26, -26, 0]
    else:
        xs, ys = [-52, -88, -36, 36, 88, 52], [0, -22, -46, -46, -22, 0]
    fig.text(x0, 22, title, 15, weight="bold")
    chain([x0 + v for v in xs], [Y + v for v in ys], c)
    for k, d in zip((0, -1), dirs):
        yy = Y + 40
        fig.curved(x0 + xs[k] - 16 * d, yy, x0 + xs[k], yy + 20, x0 + xs[k] + 16 * d, yy - 2, RED)
    fig.text(x0, 204, f"heat: {mode}", 14, RED, weight="bold")
    fig.text(x0, 223, prod, 13)
fig.text(330, 178, "bottom lobes", 13, RED)
fig.text(330, 194, "turn as shown", 13, RED)
fig.line(14, 238, 646, 238, "#d0c7ba", 1)

# cycloadditions: each component is a row of p orbitals, one above the other
for x0, title, cu, cl, up, low, ok in (
        (165, "[4+2]: diene + alkene", coefficients(4, 2), [sqrt(.5), -sqrt(.5)], "HOMO of diene, ψ_2", "LUMO of alkene, π*", (True, True)),
        (495, "[2+2]: alkene + alkene", [sqrt(.5), sqrt(.5)], [sqrt(.5), -sqrt(.5)], "HOMO, π", "LUMO, π*", (True, False))):
    fig.text(x0, 260, title, 15, weight="bold")
    yu, yl = 332, 436
    xs = [-62, -34, 34, 62] if len(cu) == 4 else [-62, 62]
    ys = [0, -20, -20, 0] if len(cu) == 4 else [0, 0]
    # upper component: its lower lobes face the partner, so the drawn sign on top is the opposite of the facing one
    chain([x0 + v for v in xs], [yu + v for v in ys], [-v for v in cu], 42)
    chain([x0 - 62, x0 + 62], [yl, yl], cl, 42)
    for xa, good, a, b in ((x0 - 62, ok[0], cu[0], cl[0]), (x0 + 62, ok[1], cu[-1], cl[-1])):
        assert (a * b > 0) == good
        fig.line(xa, yu + 32, xa, yl - 34, GREEN if good else RED, 2.4, None if good else "3 5")
        fig.text(xa + (-12 if xa < x0 else 12), 390, "in phase" if good else "out of phase", 13, GREEN if good else RED, "end" if xa < x0 else "start")
    fig.text(x0, 284, up, 13)
    fig.text(x0, 482, low, 13)
    fig.text(x0, 506, "allowed by heat" if all(ok) else "forbidden by heat", 14, GREEN if all(ok) else RED, weight="bold")
fig.save(__file__)
