"""Hodgkin-Huxley membrane: circuit, steady-state gates, time constants, voltage clamp.

Standard 1952 squid parameters at 6.3 C with rest at -65 mV. The clamp panel is the exact
exponential solution for a step from -65 to 0 mV.
Used by content/biophysics/biophysics/hodgkin-huxley-model.md

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 500
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" {extra}>{s}</text>')


def path(d, c=INK, w=1.4, extra=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" {extra}/>')


def rates(v):
    q = lambda x: x / (1 - exp(-x)) if abs(x) > 1e-7 else 1
    return {"m": (q((v + 40) / 10), 4 * exp(-(v + 65) / 18)),
            "h": (.07 * exp(-(v + 65) / 20), 1 / (1 + exp(-(v + 35) / 10))),
            "n": (.1 * q((v + 55) / 10), .125 * exp(-(v + 65) / 80))}


def inf(v, k):
    a, b = rates(v)[k]
    return a / (a + b)


def tau(v, k):
    a, b = rates(v)[k]
    return 1 / (a + b)


STYLE = {"m": (RED, ""), "h": (OCHRE, 'stroke-dasharray="3 3"'), "n": (BLUE, 'stroke-dasharray="9 4"')}


class Plot:
    def __init__(s, x0, x1, y0, y1, a, b, top, xt, yt, title, xl):
        s.f = lambda x: round(x0 + (x - a) / (b - a) * (x1 - x0))
        s.g = lambda y: round(y0 - y / top * (y0 - y1))
        path(f"M{x0} {y1}V{y0}H{x1}")
        for x in xt:
            path(f"M{s.f(x)} {y0}v5")
            text(s.f(x), y0 + 18, str(x).replace("-", "−"))
        for y in yt:
            path(f"M{x0} {s.g(y)}h-5")
            text(x0 - 8, s.g(y) + 4, y, "end")
        text((x0 + x1) // 2, y0 + 34, xl)
        text((x0 + x1) // 2, y1 - 12, title, extra='font-weight="bold"')

    def curve(s, xs, fn, k):
        c, d = STYLE[k]
        path("M" + "L".join(f"{s.f(x)} {s.g(fn(x))}" for x in xs), c, 2.4, d)


# circuit
text(165, 18, "membrane as a circuit", extra='font-weight="bold"')
text(165, 38, "inside, potential V")
text(165, 228, "outside")
path("M40 48H300M40 212H300", w=2)
path("M50 48V122M50 136V212M36 122H64M36 136H64", w=2)
text(74, 134, "C", "start")
for x, name, c, var, up in ((125, "Na", RED, 1, 1), (205, "K", BLUE, 1, 0), (285, "L", INK, 0, 0)):
    path(f"M{x} 48V70M{x} 118V152M{x} 162V212", c, 2)
    o.append(f'<rect x="{x - 8}" y="70" width="16" height="48" fill="white" stroke="{c}" stroke-width="2"/>')
    if var:
        path(f"M{x - 20} 112L{x + 18} 78M{x + 9} 80L{x + 18} 78L{x + 15} 87", c, 1.6)
    # long plate = positive side: towards the inside for sodium, outside for K and leak
    lo, sh = (152, 162) if up else (162, 152)
    path(f"M{x - 14} {lo}H{x + 14}", c, 2)
    path(f"M{x - 7} {sh}H{x + 7}", c, 4)
    text(x + 14, 104 if var else 98, f'g<tspan dy="4" font-size="11">{name}</tspan>', "start", f'fill="{c}"')
    text(x + 17, 162, f'E<tspan dy="4" font-size="11">{name}</tspan>', "start", f'fill="{c}"')

VS = [-100 + 4 * i for i in range(36)]
p = Plot(410, 660, 205, 36, -100, 40, 1, (-100, -65, -40, 0, 40), (0, .5, 1), "steady value of each gate", "voltage V (mV)")
for k in "mhn":
    p.curve(VS, lambda v, k=k: inf(v, k), k)
path(f"M{p.f(-65)} 205V36", INK, 1, 'stroke-dasharray="1 4"')
text(p.f(-63), 50, "rest", "start", 'font-size="11"')
text(p.f(-90), 64, "h", extra=f'fill="{OCHRE}" font-size="15"')
text(p.f(-79), 160, "n", extra=f'fill="{BLUE}" font-size="15"')
text(p.f(-21), 118, "m", extra=f'fill="{RED}" font-size="15"')

p = Plot(50, 300, 450, 290, -100, 40, 10, (-100, -65, -40, 0, 40), (0, 5, 10), "time constant (ms)", "voltage V (mV)")
for k in "mhn":
    p.curve(VS, lambda v, k=k: tau(v, k), k)
text(p.f(-50), 318, "h, sodium shuts", "start", f'fill="{OCHRE}"')
text(p.f(-22), 398, "n, potassium opens", "start", f'fill="{BLUE}"')
text(p.f(-95), 434, "m, sodium opens", "start", f'fill="{RED}"')


def gate(k, t, v0=-65, v1=0):
    return inf(v1, k) - (inf(v1, k) - inf(v0, k)) * exp(-t / tau(v1, k))


gna = lambda t: 120 * gate("m", t) ** 3 * gate("h", t) if t >= 0 else 120 * inf(-65, "m") ** 3 * inf(-65, "h")
gk = lambda t: 36 * gate("n", t) ** 4 if t >= 0 else 36 * inf(-65, "n") ** 4
p = Plot(410, 660, 450, 290, -1, 9, 35, (0, 2, 4, 6, 8), (0, 10, 20, 30), "clamp: step from −65 to 0 mV", "time after the step (ms)")
ts = [-1, -.01] + [.1 * i for i in range(12)] + [1.2 + .3 * i for i in range(27)]
p.curve(ts, gna, "m")
p.curve(ts, gk, "n")
text(p.f(1.3), 316, "sodium: rises, then", "start", f'fill="{RED}"')
text(p.f(1.6), 332, "falls by itself", "start", f'fill="{RED}"')
text(p.f(4), 376, "potassium: late,", "start", f'fill="{BLUE}"')
text(p.f(4), 392, "stays on", "start", f'fill="{BLUE}"')
o.append(f'<text transform="translate(372 370) rotate(-90)" text-anchor="middle">conductance (mS/cm²)</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
if __name__ == "__main__":
    pk = max((gna(.001 * i), .001 * i) for i in range(5000))
    print("gNa peak", pk, "gK end", gk(9), "tau max", {k: max((tau(v / 10, k), v / 10) for v in range(-1000, 400)) for k in "mhn"})
    print("1 ms:", {k: gate(k, 1) for k in "mhn"}, gna(1), gk(1))
