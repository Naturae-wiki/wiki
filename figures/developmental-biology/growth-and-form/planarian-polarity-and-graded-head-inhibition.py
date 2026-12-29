"""Planarian fragments regrow a head in front and a tail behind; a computed model of Hydra head inhibition.
Used by content/developmental-biology/growth-and-form/regeneration.md.

Model (illustrative numbers, lengths in body lengths, times in inhibitor lifetimes): the head makes an
inhibitor I with steady profile cosh((1-x)/lam)/cosh(1/lam), lam = 0.5. The tendency to form a head, A, is
half of that profile and changes slowly, so it is held fixed. A head can form where A > I. After a cut the
supply of I stops and dI/dt = lam^2 I'' - I on the rest, no flux at the ends (finite differences).
"""
import sys
from math import cosh, exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

LAM, M = 0.5, 200
dx, dt = 1 / M, 0.4 / (M * LAM) ** 2
xs = [i * dx for i in range(M + 1)]
I0 = [cosh((1 - x) / LAM) / cosh(1 / LAM) for x in xs]
A = [0.5 * i for i in I0]
mean = lambda u: (sum(u) - (u[0] + u[-1]) / 2) / (len(u) - 1)


def after_cut(cut, t_end, loss=1.0):
    """Remove x < cut; return the inhibitor at t_end and the first time and place where A > I."""
    k = round(cut / dx)
    u, first = I0[k:], None
    for step in range(round(t_end / dt)):
        ext = [u[1]] + u + [u[-2]]
        u = [c + dt * (LAM ** 2 * (l + r - 2 * c) / dx ** 2 - loss * c) for l, c, r in zip(ext, u, ext[2:])]
        if first is None:
            w = next((i for i, c in enumerate(u) if A[k + i] > c), None)
            first = None if w is None else ((step + 1) * dt, xs[k + w])
    return u, first


CUT, T1 = 0.2, 0.5
k = round(CUT / dx)
prof, first = after_cut(CUT, T1)
print("cut end: I", I0[k], "A", A[k], "first A > I (time, place)", first)
print("at t =", T1, "I/A at cut end, middle, foot:", prof[0] / A[k], prof[120 - k] / A[120], prof[-1] / A[-1])
print("total falls to", mean(prof) / mean(I0[k:]), "expected", exp(-T1))
late, f0 = after_cut(CUT, 3, 0.0)
print("no loss: first", f0, "I at cut end", late[0], "mean", mean(I0[k:]))
for c in (0.4, 0.6):
    print("cut", c, after_cut(c, 0.8)[1])

f = Svg(660, 420, 13)
f.text(165, 22, "Planarian: which end is which?", 15, weight="bold")
f.text(500, 22, "Hydra: why only one head?", 15, weight="bold")


def worm(x, y, a, b, color="#e3ddd0"):
    """Body outline between fractions a and b of the length (0 head, 1 tail)."""
    def half(s):
        return 22 * min(1, (0.5 + 2.2 * s) if s < 0.23 else 1) * (1 if s < 0.6 else max(0.0, 1 - ((s - 0.6) / 0.4) ** 2) ** 0.5)
    ss = [a + (b - a) * i / 24 for i in range(25)]
    up = [(x + 230 * (s - a), y - half(s)) for s in ss]
    dn = [(x + 230 * (s - a), y + half(s)) for s in reversed(ss)]
    f.path(up + dn, INK, 1.6, fill=color, close=True)


def eyes(x, y):
    for s in (-6, 6):
        f.circle(x, y + s, 2.4, fill=INK)


worm(50, 75, 0, 1)
eyes(64, 75)
f.text(38, 80, "head", anchor="end", size=13)
f.text(290, 80, "tail", anchor="start")
for s in (0.35, 0.65):
    f.line(50 + 230 * s, 44, 50 + 230 * s, 106, RED, 1.8, "5 4")
f.text(165, 125, "two cuts", color=RED)
f.arrow(165, 132, 165, 158)
worm(130, 190, 0.35, 0.65)
f.text(120, 186, "notum high:", 13, BLUE, "end")
f.text(120, 203, "Wnt low", 13, BLUE, "end")
f.text(210, 186, "wnt1 stays:", 13, OCHRE, "start")
f.text(210, 203, "Wnt high", 13, OCHRE, "start")
f.arrow(165, 220, 165, 246)
f.text(180, 238, "days", anchor="start")


def regen(y, left, right):
    f.rect(130, y - 22, 69, 44, fill="#e3ddd0")
    for side, kind in ((-1, left), (1, right)):
        x = 130 if side < 0 else 199
        if kind == "head":
            pts = [(x, y - 22), (x + side * 34, y - 12), (x + side * 40, y), (x + side * 34, y + 12), (x, y + 22)]
        else:
            pts = [(x, y - 22), (x + side * 36, y - 11), (x + side * 56, y), (x + side * 36, y + 11), (x, y + 22)]
        f.path(pts, INK, 1.6)
        if kind == "head":
            eyes(x + side * 26, y)


regen(280, "head", "tail")
f.text(165, 324, "normal: one head, one tail")
regen(360, "head", "head")
f.text(165, 404, "Wnt pathway blocked: two heads")

X0, X1, Y0, Y1 = 390, 640, 350, 60
px = lambda x: X0 + (X1 - X0) * x
py = lambda c: Y0 - (Y0 - Y1) * c
f.line(X0, Y0, X1, Y0)
f.line(X0, Y0, X0, Y1)
for v in (0, 0.5, 1):
    f.line(px(v), Y0, px(v), Y0 + 5)
    f.text(px(v), Y0 + 20, str(v))
    f.line(X0 - 5, py(v), X0, py(v))
    f.text(X0 - 9, py(v) + 4, str(v), anchor="end")
f.text((X0 + X1) / 2, 392, "position (0 head, 1 foot)")
f.raw(f'<text transform="translate(350 {(Y0 + Y1) / 2}) rotate(-90)" font-size="13" fill="{INK}" '
      'text-anchor="middle">level (relative)</text>')
curve = lambda u, i0: [(px(xs[i0 + i]), py(u[i])) for i in range(0, len(u), 5)]
f.path(curve(I0, 0), INK, 2.4)
f.path(curve(prof, k), BLUE, 2.4, "8 4")
f.path(curve(A, 0), GREEN, 2.4)
f.line(px(CUT), Y0, px(CUT), py(0.76), RED, 1.6, "5 4")
f.text(px(CUT) + 5, py(0.79), "cut", color=RED, anchor="start")
f.circle(px(CUT), py(A[k]), 4, fill=RED)
for y, t, c in ((76, "black: inhibitor, head on", INK), (98, "blue: inhibitor after cut", BLUE),
                (120, "green: head tendency", GREEN)):
    f.text(642, y, t, color=c, anchor="end")
f.save(__file__)
