"""Action potential computed from the Hodgkin-Huxley equations (squid axon, 6.3 C).

Left: voltage after a 0.5 ms current pulse of 0.9, 1.5 and 3 times threshold, and the
sodium and potassium conductances during the impulse for 1.5. Right: strength needed
for a second impulse after a first one (evoked at twice threshold), by bisection.
Standard 1952 parameters with rest at -65 mV, Euler steps of 0.01 ms, uniform membrane.
Used by content/neuroscience/neurons-and-synapses/action-potential.md
"""
from math import exp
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


def rates(v):
    v += 65
    q = lambda x: x / (exp(x) - 1) if abs(x) > 1e-7 else 1
    return (q((25 - v) / 10), 4 * exp(-v / 18), .07 * exp(-v / 20), 1 / (exp((30 - v) / 10) + 1),
            .1 * q((10 - v) / 10), .125 * exp(-v / 80))


def run(pulses, T, dt=.01):
    """List of (t, V, g_Na, g_K); pulses are (start, uA/cm2), each 0.5 ms long."""
    am, bm, ah, bh, an, bn = rates(-65)
    m, h, n, v, r = am / (am + bm), ah / (ah + bh), an / (an + bn), -65, []
    for i in range(int(T / dt)):
        t = i * dt
        cur = sum(a for s, a in pulses if s <= t < s + .5)
        gn, gk = 120 * m**3 * h, 36 * n**4
        r.append((t, v, gn, gk))
        v += dt * (cur - gn * (v - 50) - gk * (v + 77) - .3 * (v + 54.387))
        am, bm, ah, bh, an, bn = rates(v)
        m, h, n = m + dt * (am - (am + bm) * m), h + dt * (ah - (ah + bh) * h), n + dt * (an - (an + bn) * n)
    return r


def threshold(fires, lo, hi):
    for _ in range(12):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if fires(mid) else (mid, hi)
    return hi


A = threshold(lambda a: max(x[1] for x in run([(1, a)], 12)) > 0, 0, 40)


def second(d):
    def fires(a):
        s = [x for x in run([(1, 2 * A), (1 + d, a)], d + 8) if x[0] > d + 1.6]
        return max(x[2] for x in s) > 5 and max(x[1] for x in s) > max(-15, s[0][1] + 5)
    hi = .5 * A
    while hi < 20 * A and not fires(hi):
        hi *= 1.3
    return threshold(fires, hi / 1.3, hi) / A if hi < 20 * A else 99


svg(680, 400)
X0, X1 = 62, 352
px = lambda t: X0 + (X1 - X0) * t / 12
py = lambda v: 225 - (v + 90) / 140 * 195
path(f"M{X0} 26V225H{X1}")
for v in (-80, -40, 0, 40):
    path(f"M{X0} {round(py(v))}h-5")
    text(X0 - 8, round(py(v)) + 4, str(v).replace("-", "−"), END)
text(0, 0, "voltage (mV)", f'{MID} transform="translate(18 126) rotate(-90)"')
path(f"M{X0} {round(py(-65))}H{X1}", INK, 1, 'stroke-dasharray="2 4"')
for k, c, d in ((.9, OCHRE, "2 3"), (1.5, RED, ""), (3, BLUE, "7 4")):
    r = run([(1, k * A)], 12)
    line([(px(x[0]), py(x[1])) for x in r[::12]], c, 2.2, f'stroke-dasharray="{d}"' if d else "")
    if k == 1.5:
        R = r
text(200, 44, "pulse 3 × threshold", f'fill="{BLUE}"')
text(200, 62, "1.5 × threshold", f'fill="{RED}"')
arrow("M196 40H122", "b", 1)
arrow("M196 58H152", "r", 1)
text(200, 172, "0.9 × threshold: dies away", f'fill="{OCHRE}"')
path(f"M{round(px(1))} 228h{round(px(1.5) - px(1))}", INK, 5)
# conductances
gy = lambda g: 356 - g / 36 * 100
path(f"M{X0} 250V356H{X1}")
for g in (0, 15, 30):
    path(f"M{X0} {round(gy(g))}h-5")
    text(X0 - 8, round(gy(g)) + 4, g, END)
for t in range(0, 13, 2):
    path(f"M{round(px(t))} 356v5")
    text(round(px(t)), 374, t, MID)
line([(px(x[0]), gy(x[2])) for x in R[::12]], RED)
line([(px(x[0]), gy(x[3])) for x in R[::12]], BLUE, 2.4, 'stroke-dasharray="7 4"')
text(156, 276, "sodium: fast, shuts itself", f'fill="{RED}"')
text(226, 318, "potassium: late, slow", f'fill="{BLUE}"')
text(207, 392, "time (ms); black bar: the pulse", MID)
text(0, 0, "conductance (mS/cm²)", f'{MID} transform="translate(18 304) rotate(-90)" font-size="11"')
# refractory
P0, P1, Q0, Q1 = 430, 664, 356, 60
qx = lambda t: P0 + (P1 - P0) * t / 20
qy = lambda s: Q0 - s / 10 * (Q0 - Q1)
D = [5 + .5 * i for i in range(31)]
S = [second(d) for d in D]
o.append(f'<rect x="{P0}" y="{Q1}" width="{round(qx(5.5)) - P0}" height="{Q0 - Q1}" fill="{RED}" fill-opacity=".18"/>')
path(f"M{P0} {Q1}V{Q0}H{P1}")
for t in range(0, 21, 5):
    path(f"M{round(qx(t))} {Q0}v5")
    text(round(qx(t)), Q0 + 18, t, MID)
for s in (0, 1, 2, 4, 6, 8, 10):
    path(f"M{P0} {round(qy(s))}h-5")
    text(P0 - 8, round(qy(s)) + 4, s, END)
path(f"M{P0} {round(qy(1))}H{P1}", INK, 1, 'stroke-dasharray="2 4"')
line([(qx(d), qy(s)) for d, s in zip(D, S) if s < 10], GREEN)
text(436, 150, "absolute:", f'fill="{RED}"')
text(436, 166, "no pulse", f'fill="{RED}"')
text(436, 182, "works", f'fill="{RED}"')
text(552, 200, "relative: only a", f'fill="{GREEN}"')
text(552, 216, "stronger pulse", f'fill="{GREEN}"')
text(552, 232, "works", f'fill="{GREEN}"')
text(547, 392, "interval between pulses (ms)", MID)
text(547, 24, "strength needed for a second", MID + ' font-weight="bold"')
text(547, 40, "impulse (first threshold = 1)", MID + ' font-weight="bold"')
if __name__ == "__main__":
    print("threshold", round(A, 2), "uA/cm2; second impulse:", [(d, round(s, 2)) for d, s in zip(D, S)])
    for k in (1.5, 3):
        print(k, "peak", round(max(x[1] for x in run([(1, k * A)], 12)), 1))
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
