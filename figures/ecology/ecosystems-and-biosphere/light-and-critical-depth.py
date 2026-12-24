"""Compensation depth and critical depth in a water column with exponentially fading light.

Left: gross production P(z) = Pm I/(I + K) with I = I0 exp(-k z), and constant respiration R.
Right: the same two rates integrated from the surface to depth Z; they cross at the critical depth.
Used by: content/ecology/ecosystems-and-biosphere/primary-production.md
"""
import sys
from math import exp, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

PM, K, KD, I0, R = 40, 100, 0.10, 400, 4   # mg C/m3/d, umol/m2/s, 1/m, umol/m2/s, mg C/m3/d


def gross(z):
    i = I0 * exp(-KD * z)
    return PM * i / (i + K)


def total(z):
    return PM / KD * log((K + I0) / (K + I0 * exp(-KD * z)))


ic = R * K / (PM - R)
zc = log(I0 / ic) / KD
lo, hi = 1, 500
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if total(mid) > R * mid else (lo, mid)
zcr = lo

fig = Svg(660, 420, font=13)
TOP, H = 88, 290


def axes(x0, w, zmax, zstep, xmax, xstep, title, xlabel):
    fig.text(x0 + w / 2, 22, title, 14, weight="bold")
    fig.text(x0 + w / 2, 46, xlabel)
    fig.line(x0, TOP, x0 + w, TOP)
    fig.line(x0, TOP, x0, TOP + H)
    for v in range(0, xmax + 1, xstep):
        x = x0 + w * v / xmax
        fig.line(x, TOP - 5, x, TOP)
        fig.text(x, TOP - 10, str(v))
    for z in range(0, zmax + 1, zstep):
        y = TOP + H * z / zmax
        fig.line(x0 - 5, y, x0, y)
        fig.text(x0 - 9, y + 5, str(z), anchor="end")


X1, W1, Z1, M1 = 70, 235, 80, 40
axes(X1, W1, Z1, 20, M1, 10, "Rate at each depth", "mg C per m^3 per day")
fig.text(X1 - 8, 50, "depth (m)")
p = lambda v, z: (X1 + W1 * v / M1, TOP + H * z / Z1)
curve = [(gross(z), z) for z in [Z1 * i / 70 for i in range(71)]]
net = [q for q in curve if q[1] < zc]
fig.path([p(*q) for q in net] + [p(R, zc), p(R, 0)], GREEN, 0.5, fill="#dfe8d2", close=True)
fig.path([p(*q) for q in curve], GREEN, 2.5)
fig.path([p(R, 0), p(R, Z1)], RED, 2, "6 4")
fig.circle(*p(R, zc), 4.5, fill=INK)
x, y = p(R, zc)
fig.text(x + 40, y + 32, f"compensation depth, {zc:.0f} m", anchor="start")
fig.line(x + 36, y + 27, x + 7, y + 6, width=1.1)
fig.text(X1 + 62, TOP + 45, "net gain", anchor="start")
fig.text(X1 + 118, TOP + 82, "gross", color=GREEN)
fig.text(X1 + 34, TOP + 245, "respiration", color=RED, anchor="start")

X2, W2, Z2, M2 = 405, 225, 200, 800
axes(X2, W2, Z2, 50, M2, 200, "Total from surface to depth Z", "mg C per m^2 per day")
q = lambda v, z: (X2 + W2 * v / M2, TOP + H * z / Z2)
fig.path([q(total(z), z) for z in [Z2 * i / 90 for i in range(91)]], GREEN, 2.5)
fig.path([q(0, 0), q(R * Z2, Z2)], RED, 2, "6 4")
x, y = q(total(zcr), zcr)
fig.circle(x, y, 4.5, fill=INK)
fig.text(X2 + 12, y + 22, f"critical depth, {zcr:.0f} m", anchor="start")
fig.line(X2 + 148, y + 15, x - 6, y + 3, width=1.1)
fig.text(X2 + 192, TOP + 75, "gross", color=GREEN, anchor="start")
fig.text(X2 + 14, TOP + 152, "respiration", color=RED, anchor="start")
fig.text(330, 408, "Model water column: light falls by a factor e every 10 m", color=BLUE)
fig.save(__file__)
