"""Resting membrane potential: the voltage ladder and its dependence on outside potassium.

Left: equilibrium potentials of K+ and Na+ and the voltage given by the
Goldman-Hodgkin-Katz equation for P_Na/P_K = 0.05 (37 C; Na 145/12, K 4/140 mmol/L).
Right: that voltage against outside potassium (log scale) for P_Na/P_K = 0, 0.01, 0.05.
The ratios are illustrative; pump current and chloride are left out.
Used by content/physiology/cell-physiology/resting-membrane-potential.md
"""
from math import log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MID, END = 'text-anchor="middle"', 'text-anchor="end"'


def svg(w, h):
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
             f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">')
    for k, c in (("r", RED), ("b", BLUE), ("g", GREEN), ("o", OCHRE), ("i", INK)):
        o.append(f'<marker id="{k}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" '
                 f'orient="auto"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')


def text(x, y, s, a=""):
    o.append(f'<text x="{x}" y="{y}" {a}>{s}</text>')


def path(d, c=INK, w=1.5, a="", f="none"):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" {a}/>')


def arrow(d, k="i", w=1.8, a=""):
    path(d, {"r": RED, "b": BLUE, "g": GREEN, "o": OCHRE, "i": INK}[k], w, f'marker-end="url(#{k})" {a}')


def line(pts, c, w=2.4, a=""):
    o.append(f'<polyline points="{" ".join(f"{round(x)},{round(y)}" for x, y in pts)}" fill="none" '
             f'stroke="{c}" stroke-width="{w}" {a}/>')


o = []
U = 8.314 * 310.15 / 96485 * 1000


def ghk(ko, a):
    return U * log((ko + a * 145) / (140 + a * 12))


svg(680, 330)
# ladder: -120..80 mV
y = lambda v: round(170 - v * 1.25)
path(f"M118 {y(85)}V{y(-115)}", INK, 2)
for v in range(-100, 81, 20):
    path(f"M112 {y(v)}H118")
    text(106, y(v) + 4, str(v).replace("-", "−"), END)
text(0, 0, "membrane potential (mV), inside minus outside", f'{MID} transform="translate(60 180) rotate(-90)"')
ek, ena, vm = ghk(4, 0), U * log(145 / 12), ghk(4, .05)
for v, c, s, d in ((ena, RED, "sodium equilibrium", ""), (0, INK, "no voltage", "2 4"),
                   (vm, GREEN, "resting potential", ""), (ek, BLUE, "potassium equilibrium", "")):
    path(f"M118 {y(v)}H176", c, 2.4, f'stroke-dasharray="{d}"' if d else "")
    t = f"{v:+.0f}".replace("-", "−") if v else "0"
    text(182, y(v) + 4, f"{s}, {t}" if v else s, f'fill="{c}"')
arrow(f"M147 {y(-8)}V{y(ena) + 5}", "r", 1.6, 'stroke-dasharray="5 3"')
text(182, y(30) + 4, "weak pull: few sodium", f'fill="{RED}"')
text(182, y(30) + 19, "channels are open", f'fill="{RED}"')
arrow(f"M147 {y(-8)}V{y(vm) - 4}", "b", 4)
text(182, y(-35) + 4, "strong pull: many", f'fill="{BLUE}"')
text(182, y(-35) + 19, "potassium channels open", f'fill="{BLUE}"')
# right plot
X0, X1, Y0, Y1 = 420, 660, 280, 30
px = lambda k: X0 + (X1 - X0) * log(k) / log(40)
py = lambda v: Y0 - (v + 140) / 120 * (Y0 - Y1)
path(f"M{X0} {Y1}V{Y0}H{X1}")
for k in (1, 2, 4, 8, 20, 40):
    path(f"M{round(px(k))} {Y0}v5")
    text(round(px(k)), Y0 + 19, k, MID)
for v in range(-140, -19, 20):
    path(f"M{X0} {round(py(v))}h-5")
    text(X0 - 9, round(py(v)) + 4, f"−{-v}", END)
text(540, 318, "potassium outside (mmol/L, log scale)", MID)
text(0, 0, "resting potential (mV)", f'{MID} transform="translate(374 155) rotate(-90)"')
path(f"M{round(px(4))} {Y0}V{Y1}", INK, 1, 'stroke-dasharray="2 4"')
for a, c, d, xk in ((0, BLUE, "7 4", 0), (.01, OCHRE, "2 3", 0), (.05, GREEN, "", 0)):
    line([(px(40 ** (i / 30)), py(ghk(40 ** (i / 30), a))) for i in range(31)], c, 2.4, f'stroke-dasharray="{d}"' if d else "")
text(428, 130, "ratio 0.05", f'fill="{GREEN}"')
text(426, 196, "0.01", f'fill="{OCHRE}"')
text(518, 236, "0: only potassium", f'fill="{BLUE}"')
text(540, 20, "curves: sodium/potassium permeability", MID)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
