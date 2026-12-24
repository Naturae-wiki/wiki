"""Conduction along a bare and a myelinated axon of the same diameter.

Top: schematic of the local current circuits. Bottom: arrival time of the impulse against
distance, computed with a cable model (Hodgkin-Huxley channels, squid values at 18.5 C).
Axon diameter 1 um, axoplasm 70 ohm cm, membrane 1 uF/cm2. Myelin: 7 wraps = 15 membranes in
series, internodes 139 um, nodes 1 um with 20 times the channel density of the bare axon.
Demyelinated stretches: internodes without myelin and without voltage-gated channels.
Used by content/neuroscience/neurons-and-synapses/axonal-conduction-and-myelination.md
"""
from pathlib import Path
import numpy as np

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MID, BOLD = ' text-anchor="middle"', ' font-weight="bold"'


# ---------- cable model: um, ms, mV, uF/cm2, mS/cm2 ----------
def solve(D, g, b):
    n = len(b)
    D, u, b = D.tolist(), (-g).tolist(), b.tolist()
    for i in range(1, n):
        w = u[i - 1] / D[i - 1]
        D[i] -= w * u[i - 1]
        b[i] -= w * b[i - 1]
    b[-1] /= D[-1]
    for i in range(n - 2, -1, -1):
        b[i] = (b[i] - u[i] * b[i + 1]) / D[i]
    return np.array(b)


def run(myelin, lost=(), d=1.0, L=4200, tmax=8.0, dt=0.005, phi=3.8, dens=20, INL=139.0, Ri=70.0, wraps=7):
    if not myelin:
        seg = [(10.0, "b")] * int(L / 10)
    else:
        seg, k = [], 0
        while k * (INL + 1) < L:
            seg += [(1.0, "n")] + [(INL / 14, "x" if k in lost else "i")] * 14
            k += 1
    l = np.array([s[0] for s in seg]) * 1e-4
    ty = np.array([s[1] for s in seg])
    A = np.pi * d * 1e-4 * l
    f = 1 / (2 * wraps + 1)
    C = A * np.where(ty == "i", f, 1.0)
    gl = A * np.select([ty == "i", ty == "n"], [0.3 * f, 0.3 * dens], 0.3)
    act = A * np.select([ty == "b", ty == "n"], [1.0, dens], 0.0)
    r = Ri * 1e-3 * l / (np.pi * (d * 1e-4) ** 2 / 4)
    g = 2 / (r[1:] + r[:-1])
    V = np.full(len(l), -65.0)
    rate = {"m": (lambda v: .1 * (v + 40) / (1 - np.exp(-(v + 40) / 10) + 1e-12), lambda v: 4 * np.exp(-(v + 65) / 18)),
            "h": (lambda v: .07 * np.exp(-(v + 65) / 20), lambda v: 1 / (1 + np.exp(-(v + 35) / 10))),
            "n": (lambda v: .01 * (v + 55) / (1 - np.exp(-(v + 55) / 10) + 1e-12), lambda v: .125 * np.exp(-(v + 65) / 80))}
    y = {k: a(V) / (a(V) + b(V)) for k, (a, b) in rate.items()}
    arr = np.full(len(l), np.nan)
    for s in range(int(tmax / dt)):
        for k, (a, b) in rate.items():
            aa, bb = a(V), b(V)
            y[k] += (aa / (aa + bb) - y[k]) * (1 - np.exp(-dt * phi * (aa + bb)))
        gna, gk = act * 120 * y["m"] ** 3 * y["h"], act * 36 * y["n"] ** 4
        I = np.zeros(len(l))
        if s * dt < 0.3:
            I[:1 if myelin else 3] = 4e-4
        D = C / dt + gna + gk + gl
        D[:-1] += g
        D[1:] += g
        W = solve(D, g, C / dt * V + gna * 50 - gk * 77 - gl * 54.4 + I)
        c = (V < -20) & (W >= -20) & np.isnan(arr)
        arr[c] = s * dt + dt * (-20 - V[c]) / (W[c] - V[c])
        V = W
    x = (np.cumsum(l) - l / 2) * 1e4
    at = ty == ("n" if myelin else "b")  # a myelinated axon is read at its nodes
    return x[at], arr[at]


o = []


def text(x, y, s, a=""):
    o.append(f'<text x="{x}" y="{y}"{a}>{s}</text>')


def path(d, c=INK, w=1.5, a="", f="none"):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" {a}/>')


o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 500" width="680" height="500" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">')
for k, c in (("r", RED), ("b", BLUE)):
    o.append(f'<marker id="{k}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
             f'<path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')

# ---------- schematic ----------
text(20, 20, "bare axon: every patch must be charged and must fire", BOLD)
path("M20 48H660M20 78H660", INK, 2)
o.append(f'<rect x="150" y="48" width="70" height="30" fill="{RED}" fill-opacity=".3"/>')
path("M185 32V60", RED, 2, 'marker-end="url(#r)"')
text(196, 40, "Na⁺ enters", f' fill="{RED}"')
for x, w in ((245, 2.4), (275, 1.8), (305, 1.2)):
    path(f"M222 63H{x - 8}Q{x} 63 {x} 71V94", BLUE, w, 'marker-end="url(#b)"')
text(326, 98, "current leaks out through the nearest membrane", f' fill="{BLUE}"')

text(20, 128, "myelinated axon: only the nodes fire", BOLD)
path("M20 166H660M20 196H660", INK, 1.2)
for x in (30, 188, 346, 504):
    for y in (150, 196):
        o.append(f'<rect x="{x}" y="{y}" width="146" height="16" rx="6" fill="{OCHRE}" fill-opacity=".55" stroke="{OCHRE}"/>')
o.append(f'<rect x="176" y="166" width="12" height="30" fill="{RED}" fill-opacity=".4"/>')
path("M182 140V176", RED, 2, 'marker-end="url(#r)"')
text(192, 143, "Na⁺ enters", f' fill="{RED}"')
path("M190 181H332Q340 181 340 189V220", BLUE, 2.6, 'marker-end="url(#b)"')
path("M340 181H490Q498 181 498 189V220", BLUE, 1.4, 'marker-end="url(#b)"')
text(350, 230, "next node", f' fill="{BLUE}"')
text(508, 230, "and the one after", f' fill="{BLUE}"')
text(104, 230, "myelin (internode)", MID + f' fill="{OCHRE}"')

# ---------- graph ----------
X0, Y0, W, H = 70, 450, 380, 180
px = lambda x: X0 + x / 4000 * W
py = lambda t: Y0 - t / 7 * H
path(f"M{X0} {Y0 - H - 6}V{Y0}H{X0 + W}", INK, 1.5)
for k in range(5):
    path(f"M{round(px(1000 * k))} {Y0}v5", INK, 1)
    text(round(px(1000 * k)), Y0 + 19, k, MID)
for t in range(0, 8, 2):
    path(f"M{X0} {round(py(t))}h-5", INK, 1)
    text(X0 - 9, round(py(t)) + 4, t, ' text-anchor="end"')
text(X0 + W // 2, Y0 + 38, "distance along the axon (mm)", MID)
text(0, 0, "arrival time (ms)", MID + f' transform="translate(30 {Y0 - H // 2}) rotate(-90)"')


def curve(x, a, c, w, dash=""):
    ok = ~np.isnan(a) & (x <= 4000) & (a <= 7)
    step = max(1, ok.sum() // 40)
    X, T = x[ok], a[ok]
    keep = sorted(set(range(0, len(X), step)) | {len(X) - 1})
    p = " ".join(f"{px(X[i]):.0f},{py(T[i]):.0f}" for i in keep)
    o.append(f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="{w}" {dash}/>')
    return X, T


def speed(X, T):
    i, j = np.argmin(abs(X - 1000)), np.argmin(abs(X - 3000))
    return (X[j] - X[i]) / (T[j] - T[i]) * 1e-3


L0, L1 = 10, 14
o.append(f'<rect x="{round(px(L0 * 140))}" y="{Y0 - H}" width="{round(px(560) - X0)}" height="{H}" fill="{INK}" fill-opacity=".08"/>')
bare = curve(*run(False), RED, 2.4)
whole = curve(*run(True), BLUE, 2.4)
four = curve(*run(True, lost=range(10, 14)), GREEN, 2.4, 'stroke-dasharray="7 4"')
xs, ts = run(True, lost=range(10, 17))
seven = curve(xs, ts, INK, 1.6, 'stroke-dasharray="2 3"')
print("bare", speed(*bare), "myelinated", speed(*whole), "four", four[1][-1] - whole[1][-1], "seven stops at", seven[0][-1])
bx, by = round(px(seven[0][-1])), round(py(seven[1][-1]))
path(f"M{bx - 5} {by - 5}l10 10m0 -10l-10 10", INK, 2.2)
LX = 470
for y, c, dash, a, b in ((284, RED, "", "bare axon", f"{speed(*bare):.1f} m/s"),
                         (328, GREEN, 'stroke-dasharray="7 4"', "4 internodes bared", f"late by {four[1][-1] - whole[1][-1]:.1f} ms"),
                         (372, BLUE, "", "myelinated", f"{speed(*whole):.1f} m/s"),
                         (416, INK, 'stroke-dasharray="2 3"', "7 internodes bared", "impulse stops at ×")):
    path(f"M{LX} {y}h30", c, 2.4, dash)
    text(LX + 38, y, a, f' fill="{c}"' + BOLD)
    text(LX + 38, y + 16, b, f' fill="{c}"')
text(LX, 262, "same diameter, 1 µm")
text(LX, 456, "grey band: the 4 bared internodes", ' font-size="11"')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
