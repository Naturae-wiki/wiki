"""Slowly and rapidly adapting receptors to one step, and firing rate against receptor potential.

Used by content/neuroscience/sensory-systems/sensory-transduction.md.
Receptor potentials: slow R = 20 + 20 exp(-t/60 ms); rapid R = 40 exp(-t/12 ms) after each
change of the stimulus. Spikes: dV/dt = (R - V)/tau with tau = 10 ms, spike and reset at
15 mV above rest, refractory time 1 ms. Illustrative numbers, computed here.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/sensory-systems/sensory-transduction.py
"""
from math import exp, log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
ON, OFF, END = 20.0, 220.0, 280.0
TAU, THR, REF = 10.0, 15.0, 1.0


def slow(t):
    return 20 + 20 * exp(-(t - ON) / 60) if ON <= t < OFF else 0.0


def rapid(t):
    if t >= OFF:
        return 40 * exp(-(t - OFF) / 12)
    return 40 * exp(-(t - ON) / 12) if t >= ON else 0.0


def spikes(r):
    v, t, dt, last, out = 0.0, 0.0, 0.01, -9.0, []
    while t < END:
        if t - last >= REF:
            v += dt * (r(t) - v) / TAU
        if v >= THR:
            out.append(t)
            v, last = 0.0, t
        t += dt
    return out


def rate(r):
    return 1000 / (REF + TAU * log(r / (r - THR))) if r > THR else 0.0


W, H = 680, 390
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


B = ' font-weight="bold"'
X0, XS = 40, 1.2


def X(t):
    return round(X0 + XS * t)


text(208, 18, "One lasting touch, two receptors", "middle", extra=B)
text(X0, 44, "stimulus")
o.append(f'<path d="M{X(0)} 78H{X(ON)}V54H{X(OFF)}V78H{X(END)}" fill="none" stroke="{INK}" stroke-width="2"/>')
for r, y0, c, name in ((slow, 180, BLUE, "slowly adapting"), (rapid, 310, RED, "rapidly adapting")):
    text(X(45), y0 - 74, name + ": receptor potential", c=c)
    pts = []
    for j in range(0, 281, 2):
        if j in (ON, OFF):
            pts.append((X(j), round(y0 - 1.6 * r(j - 0.01))))
        pts.append((X(j), round(y0 - 1.6 * r(j))))
    o.append(f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{c}" stroke-width="2"/>')
    y = round(y0 - 1.6 * THR)
    o.append(f'<path d="M{X(0)} {y}H{X(END)}" stroke="{INK}" stroke-dasharray="2 4"/>')
    sp = spikes(r)
    print(name, len(sp), [round(s - ON, 1) for s in sp])
    o.append('<path d="' + "".join(f"M{X(s)} {y0 + 30}v-18" for s in sp) + f'" stroke="{c}" stroke-width="2"/>')
    o.append(f'<path d="M{X(0)} {y0 + 30}H{X(END)}" stroke="{c}"/>')
    text(X(END) + 2, y0 + 26, "spikes", c=c, extra=' font-size="11"')
text(X(END) + 2, 160, "threshold", extra=' font-size="11"')
text(X(END) + 2, 290, "threshold", extra=' font-size="11"')
o.append(f'<path d="M{X(0)} 356H{X(50)}M{X(0)} 352v8M{X(50)} 352v8" stroke="{INK}"/>')
text(X(50) + 8, 360, "50 ms")
# rate curve
x1, y1, sx, sy = 495, 310, 2.8, 0.9
text(570, 18, "Intensity becomes rate", "middle", extra=B)
text(445, 60, "spikes per second")
o.append(f'<path d="M{x1} 75V{y1}H{x1 + 170}" fill="none" stroke="{INK}"/>')
for v in (0, 100, 200):
    o.append(f'<path d="M{x1} {round(y1 - sy * v)}h-5" stroke="{INK}"/>')
    text(x1 - 8, round(y1 - sy * v) + 4, str(v), "end", extra=' font-size="11"')
for v in (0, 20, 40, 60):
    o.append(f'<path d="M{round(x1 + sx * v)} {y1}v5" stroke="{INK}"/>')
    text(round(x1 + sx * v), y1 + 18, str(v), "middle", extra=' font-size="11"')
text(x1 + 80, y1 + 38, "steady receptor", "middle")
text(x1 + 80, y1 + 54, "potential (mV)", "middle")
pts = [(0, 0), (15, 0)] + [(15 + d, rate(15 + d)) for d in (0.01, 0.05, 0.2, 0.5, 1, 2, 3, 5, 8, 12, 16, 20, 25, 30, 35, 40, 45)]
o.append(f'<polyline points="{" ".join(f"{round(x1 + sx * a)},{round(y1 - sy * b)}" for a, b in pts)}" fill="none" stroke="{GREEN}" stroke-width="2.5"/>')
o.append(f'<path d="M{round(x1 + sx * 15)} {y1}V170" stroke="{INK}" stroke-dasharray="2 4"/>')
text(round(x1 + sx * 15), 162, "threshold", "middle", extra=' font-size="11"')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
