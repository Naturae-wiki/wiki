"""Temporal summation of EPSPs, and depolarisation against excitatory conductance.

Used by content/neuroscience/neurons-and-synapses/synaptic-integration.md.
Left: EPSPs of 4 mV that decay with tau = 20 ms, added linearly.
Right: steady state of a cell with leak 10 nS, E_e = 0 and E_i = E_L = -70 mV.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/neurons-and-synapses/synaptic-integration.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
TAU, A, G_L, THR = 20.0, 4.0, 10.0, 15.0
W, H = 680, 330
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def line(pts, c, extra=""):
    o.append(f'<polyline points="{" ".join(f"{round(x)},{round(y)}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="2"{extra}/>')


def frame(x0, y0, w, h, xt, xs, yt, ys, xl):
    o.append(f'<path d="M{x0} {y0 - h}V{y0}H{x0 + w}" fill="none" stroke="{INK}"/>')
    for v in xt:
        o.append(f'<path d="M{round(x0 + v * xs)} {y0}v5" stroke="{INK}"/>')
        text(round(x0 + v * xs), y0 + 18, str(v), "middle", extra=' font-size="11"')
    for v in yt:
        o.append(f'<path d="M{x0} {round(y0 - v * ys)}h-5" stroke="{INK}"/>')
        text(x0 - 8, round(y0 - v * ys) + 4, str(v), "end", extra=' font-size="11"')
    text(x0 + w // 2, y0 + 36, xl, "middle")


B = ' font-weight="bold"'
Y0, YS = 270, 9.5
# left
X0, XS = 45, 2.8
frame(X0, Y0, 270, 209, (0, 20, 40, 60, 80), XS, (0, 5, 10, 15, 20), YS, "time (ms)")
text(180, 18, "Summation in time", "middle", extra=B)
text(12, 48, "depolarisation above rest (mV)")


def trace(T, n):
    out = []
    for j in range(0, 181):
        t = j * 0.5
        if j % (T * 2) == 0 and j // (T * 2) < n:  # jump
            k = j // (T * 2)
            out.append((t, sum(A * exp(-(t - i * T) / TAU) for i in range(k))))
        out.append((t, sum(A * exp(-(t - i * T) / TAU) for i in range(n) if i * T <= t)))
    return [(X0 + XS * t, Y0 - YS * v) for t, v in out]


line(trace(20, 5), BLUE)
line(trace(5, 9), RED, ' stroke-dasharray="7 3"')
o.append(f'<path d="M{X0} {round(Y0 - THR * YS)}H{X0 + 270}" stroke="{INK}" stroke-dasharray="2 4"/>')
text(X0 + 8, round(Y0 - THR * YS) - 6, "threshold")
text(196, 148, "every 5 ms", c=RED)
text(222, 192, "every 20 ms", c=BLUE)
# right
X1, XS1 = 395, 30
frame(X1, Y0, 270, 209, (0, 2, 4, 6, 8), XS1, (0, 5, 10, 15, 20), YS, "excitatory conductance (nS)")
text(530, 18, "Summation of conductances", "middle", extra=B)
text(362, 48, "steady depolarisation (mV)")


def dep(ge, gi=0.0):
    return 70 * ge / (G_L + ge + gi)


def curve(f, lim=8.6):
    pts = []
    for j in range(0, 44):
        g = j * 0.2
        if g <= lim and f(g) <= 21.5:
            pts.append((X1 + XS1 * g, Y0 - YS * f(g)))
    return pts


line(curve(lambda g: 7 * g), INK, ' stroke-dasharray="3 4"')
line(curve(dep), BLUE)
line(curve(lambda g: dep(g, 10)), RED, ' stroke-dasharray="9 4"')
o.append(f'<path d="M{X1} {round(Y0 - THR * YS)}H{X1 + 270}" stroke="{INK}" stroke-dasharray="2 4"/>')
text(X1 + 138, 72, "no inhibition", c=BLUE)
text(X1 + 138, 208, "with 10 nS of", c=RED)
text(X1 + 138, 223, "shunting inhibition", c=RED)
text(X1 + 8, 74, "simple sum")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
