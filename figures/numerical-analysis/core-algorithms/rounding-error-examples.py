"""Rounding errors measured in IEEE double precision.

(a) Relative error of the forward difference (f(x + h) - f(x)) / h for f = exp at x = 1,
    against the step h. For large h the truncation error, about h/2 here, dominates; for
    small h the rounding error, of order eps/h, takes over. The total is smallest near
    h ~ sqrt(eps) ~ 1e-8, where it is of order 1e-9 to 1e-8.
(b) (1 - cos x) / x^2 computed naively and as 2 sin^2(x/2) / x^2. The exact value tends
    to 1/2; the naive formula loses digits by cancellation as x shrinks and returns 0 once
    cos x rounds to exactly 1 (x below about 1e-8).
All values are computed by this script with Python floats (doubles).
Used by content/numerical-analysis/core-algorithms/rounding-errors.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/numerical-analysis/core-algorithms/rounding-error-examples.py
"""
import math
import sys
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
EPS = sys.float_info.epsilon                      # 2^-52

W, H = 720, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="sans-serif">']


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}"{extra}>{s}</text>')


def frame(x0, x1, y0, y1, xlabel, ylabel, title, xt, yt, sx, sy):
    out.append(f'<path d="M {x0} {y0} L {x0} {y1} L {x1} {y1}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    for v, lab in xt:
        out.append(f'<line x1="{sx(v):.0f}" y1="{y1}" x2="{sx(v):.0f}" y2="{y1 + 5}" stroke="{INK}"/>')
        text(sx(v), y1 + 19, lab)
    for v, lab in yt:
        out.append(f'<line x1="{x0 - 5}" y1="{sy(v):.0f}" x2="{x0}" y2="{sy(v):.0f}" stroke="{INK}"/>')
        text(x0 - 9, sy(v) + 4, lab, anchor="end")
    text((x0 + x1) / 2, y1 + 40, xlabel, size=13)
    xm = x0 - 46
    text(xm, (y0 + y1) / 2, ylabel, size=13, extra=f' transform="rotate(-90 {xm} {(y0 + y1) / 2})"')
    text((x0 + x1) / 2, y0 - 12, title, size=13)


def path(pts, colour, width=2, dash=None):
    d = " ".join(f"{'M' if i == 0 else 'L'} {x:.0f} {y:.0f}" for i, (x, y) in enumerate(pts))
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}"{da}/>')


def dots(pts, colour, size):
    """Point markers as zero-length segments with round caps: one short path element."""
    d = "".join(f"M{x:.0f} {y:.0f}h0" for x, y in pts)
    out.append(f'<path d="{d}" stroke="{colour}" stroke-width="{size}" stroke-linecap="round"/>')


# (a) forward difference of exp at x = 1
x0, x1, y0, y1 = 80, 330, 40, 250
sx = lambda lh: x0 + (x1 - x0) * (lh + 16) / 16          # log10 h from -16 to 0
sy = lambda le: y1 - (y1 - y0) * (le + 16) / 16          # log10 error from -16 to 0
frame(x0, x1, y0, y1, "step h", "relative error", "(a) forward difference of e\u02e3 at x = 1",
      [(v, f"1e{v}" if v else "1") for v in (-16, -12, -8, -4, 0)],
      [(v, f"1e{v}" if v else "1") for v in (-16, -12, -8, -4, 0)], sx, sy)
pts, best = [], (1.0, 0.0)
for k in range(0, 65):
    h = 10.0 ** (-k / 4)
    d = (math.exp(1 + h) - math.exp(1)) / h
    err = max(abs(d - math.e) / math.e, 1e-16)
    best = min(best, (err, h))
    pts.append((sx(math.log10(h)), sy(math.log10(err))))
path([(sx(lh), sy(lh - math.log10(2))) for lh in (-15.7, 0)], OCHRE, 1.5, "6 4")              # h/2
path([(sx(lh), sy(math.log10(EPS) - lh)) for lh in (-15.7, 0)], GREEN, 1.5, "2 3")           # eps/h
path(pts, RED, 2)
dots(pts, RED, 4.4)
text(sx(-4.2), sy(-7.6), "truncation \u2248 h/2", OCHRE, 12, "start")
text(sx(-15.6), sy(-8.4), "rounding \u2248 \u03b5/h", GREEN, 12, "start")
text(sx(-8), sy(-11.2), f"smallest: {best[0]:.0e} at h = {best[1]:.0e}", RED, 12)

# (b) cancellation in (1 - cos x) / x^2
x0, x1, y0, y1 = 450, 690, 40, 250
sx = lambda lx: x0 + (x1 - x0) * (lx + 10) / 9           # log10 x from -10 to -1
sy = lambda v: y1 - (y1 - y0) * v / 1.0
frame(x0, x1, y0, y1, "x", "computed value", "(b) (1 \u2212 cos x)/x\u00b2 near x = 0",
      [(v, f"1e{v}") for v in (-10, -7, -4, -1)], [(v, f"{v:g}") for v in (0, 0.25, 0.5, 0.75, 1)], sx, sy)
naive, stable = [], []
for k in range(0, 73):
    lx = -1 - k / 8
    x = 10.0 ** lx
    naive.append((sx(lx), sy(min((1 - math.cos(x)) / x ** 2, 1.0))))
    stable.append((sx(lx), sy(2 * math.sin(x / 2) ** 2 / x ** 2)))
path(stable[::8] + stable[-1:], BLUE, 2.5)      # flat to plotting accuracy, so few points
path(naive, RED, 1, "3 2")
dots(naive, RED, 4.8)
text(sx(-1.3), sy(0.56), "2 sin\u00b2(x/2)/x\u00b2", BLUE, 12, "end")
text(sx(-9.6), sy(0.08), "naive: 0", RED, 12, "start")
text(sx(-7.2), sy(0.75), "naive: digits lost", RED, 12, "start")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")

if __name__ == "__main__":
    print("best forward difference", best)
    for lx in (-4, -5, -6, -7, -7.5, -8, -9):
        x = 10.0 ** lx
        print(lx, (1 - math.cos(x)) / x ** 2)
