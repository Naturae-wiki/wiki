"""The two normal modes of a wall-k-m-k-2m chain, and an irregular motion as their sum.

Left: each mode drawn at one extreme of its swing, with arrows proportional to the mode shape.
Right: x1(t) after releasing mass 1 alone from x1 = A, and the two sinusoids it is made of, for
m = 1 kg, k = 100 N/m.
Used by content/mechanics/oscillations/normal-modes.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/oscillations/normal-modes-decomposition.py
"""
from math import cos, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 350


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def poly(points, color=INK, width=2, dash=""):
    path("M" + " ".join(f"{x:.1f},{y:.1f}" for x, y in points), color, width, dash)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

LAM = [(5 - sqrt(17)) / 4, (5 + sqrt(17)) / 4]      # m omega^2 / k
SHAPE = [(1.0, 2 - lam) for lam in LAM]              # (a1, a2)
OMEGA = [10 * sqrt(lam) for lam in LAM]              # rad/s, with k/m = 100
C = [1 / (1 + 2 * a2 * a2) for _, a2 in SHAPE]       # part of the release x1 = A, x2 = 0
COL = [BLUE, RED]


def spring(x0, x1, y):
    lead, n = 6, 10
    step = (x1 - x0 - 2 * lead) / n
    d = f"M{x0:.1f} {y}h{lead}" + "".join(
        f"L{x0 + lead + (i + 0.5) * step:.1f} {y + (-6 if i % 2 else 6)}" for i in range(n))
    path(d + f"L{x1 - lead:.1f} {y}H{x1:.1f}", INK, 1.2)


# --- Left: mode shapes ---
XW, E1, E2 = 20, 110, 215                            # wall and equilibrium centres of the masses
for i, (y, scale) in enumerate(((90, 19), (232, 24))):
    c = COL[i]
    x1, x2 = E1 + scale * SHAPE[i][0], E2 + scale * SHAPE[i][1]
    path(f"M{XW} {y - 24}V{y + 24}" + "".join(f"M{XW} {y - 24 + 12 * j}l-8 8" for j in range(4)), INK, 1.5)
    spring(XW, x1 - 14, y)
    spring(x1 + 14, x2 - 18, y)
    for x, s, lab in ((x1, 14, it("m")), (x2, 18, "2" + it("m"))):
        out.append(f'<rect x="{x - s:.1f}" y="{y - s}" width="{2 * s}" height="{2 * s}" fill="{c}" fill-opacity="0.18" stroke="{c}" stroke-width="1.5"/>')
        text(x, y + 4, lab, "middle")
    for e, x in ((E1, x1), (E2, x2)):
        path(f"M{e} {y - 32}V{y - 19}M{e} {y + 19}V{y + 40}", INK, 0.8, "2 3")
        h = 4 if x > e else -4
        path(f"M{e} {y + 32}H{x:.1f}m{-h} -3.5l{h} 3.5l{-h} 3.5", c, 1.8)
    text(XW - 8, y - 44, f'mode {i + 1}: {it("ω")}{"₁₂"[i]} = {OMEGA[i]:.2f} rad/s', "start", c)
    text(XW - 8, y + 58, f'shape (1, {f"{SHAPE[i][1]:.2f}".replace("-", "−")})', "start", c)

# --- Right: decomposition ---
X0, X1, TMAX = 352, 640, 2.7


def tx(t):
    return X0 + t / TMAX * (X1 - X0)


rows = [(70, INK, "", [0, 1], f'{it("x")}₁, mass 1 released alone'),
        (164, BLUE, "", [0], "= part in mode 1"),
        (256, RED, "", [1], "+ part in mode 2")]
for y, c, dash, modes, lab in rows:
    path(f"M{X0} {y - 38}V{y + 38}M{X0 - 4} {y - 34}h4M{X0 - 4} {y}h4M{X0 - 4} {y + 34}h4")
    path(f"M{X0} {y}H{X1}", INK, 0.6)
    n = 170
    poly([(tx(TMAX * j / n), y - 34 * sum(C[m] * cos(OMEGA[m] * TMAX * j / n) for m in modes))
          for j in range(n + 1)], c, 1.8)
    for v, s in ((1, it("A")), (0, "0"), (-1, "−" + it("A"))):
        text(X0 - 8, y - 34 * v + 4, s, "end")
    text(X1, y - 40 if modes != [0] else y - 14, lab, "end", c)
YB = 304
path(f"M{X0} {YB}H{X1}" + "".join(f"M{tx(t / 2):.1f} {YB}v4" for t in range(6)))
for t in range(6):
    text(tx(t / 2), YB + 18, f"{t / 2:g}", "middle")
text((X0 + X1) / 2, YB + 37, f'time {it("t")} (s)', "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
