"""Computed indicator diagrams of a spark-ignition engine: mean effective pressure, and the pumping loop at part load.

Single-zone model: ideal gas, gamma = 1.3, compression ratio 10, no heat loss, Wiebe burning from 20 degrees before to
40 degrees after top dead centre. Pressures of intake and exhaust strokes are taken constant.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

G, R = 1.3, 10.0
def volume(deg):  # V/Vd, crank angle from top dead centre, rod/crank = 3.5
    a = np.radians(deg)
    return 1 / (R - 1) + 0.5 * (1 - np.cos(a) + 3.5 - np.sqrt(3.5**2 - np.sin(a)**2))
def burnt(deg):
    x = np.clip((deg + 20) / 60, 0, 1)
    return 1 - np.exp(-5 * x**3)
def closed(p1, q):  # q = heat released / Vd, bar; returns angle, volume, pressure from BDC to BDC
    th = np.linspace(-180, 180, 7201)
    v, xb = volume(th), burnt(th)
    p = np.empty_like(v); p[0] = p1
    for i in range(len(v) - 1):  # d(pV)/(g-1) + p dV = dQ, trapezoidal in p
        dv, dq = v[i + 1] - v[i], q * (xb[i + 1] - xb[i])
        p[i + 1] = (p[i] * (v[i] / (G - 1) - dv / 2) + dq) / (v[i + 1] / (G - 1) + dv / 2)
    return th, v, p
def work(v, p):
    return float(np.sum((p[1:] + p[:-1]) / 2 * np.diff(v)))

def thin(v, p):
    k = np.r_[0:2400:200, 2400:4800:60, 4800:7201:200]
    return v[k], p[k]

fig, (a, b) = plt.subplots(2, 1, figsize=(6.6, 8.8))
th, v, p = closed(0.9, 26.0)
w = work(v, p)
print("full load: gross imep %.2f bar, eta %.3f, peak %.1f bar at %.0f deg" % (w, w / 26, p.max(), th[p.argmax()]))
x, y = thin(v, p)
a.fill(x, y, color=BLUE, alpha=0.13, lw=0)
a.plot(x, y, color=BLUE, lw=2)
v0, v1 = v.min(), v.max()
a.add_patch(plt.Rectangle((v0, 0), 1, w, fill=False, ec=RED, lw=1.8, ls="--"))
a.text(0.83, w + 1.6, "equal area, height %.1f bar" % w, color=RED, fontsize=10.5, va="bottom", ha="center")
a.text(0.27, 42, "expansion", color=BLUE, fontsize=11)
a.set_yticks([0, 20, 40, 60]); a.set_xticks([0, 0.5, 1]); a.set(xlim=(0, 1.2), ylim=(0, 72), xlabel="volume / swept volume", ylabel="pressure (bar)")
a.set_title("full load", fontsize=12)

pi, pe = 0.45, 1.05
th, v, p = closed(pi, 12.0)
w2, pump = work(v, p), pe - pi
print("part load: gross %.2f, pumping %.2f, share %.3f, peak %.1f" % (w2, pump, pump / w2, p.max()))
x, y = thin(v, p)
b.loglog(x, y, color=BLUE, lw=2)
b.fill([v0, v1, v1, v0], [pi, pi, pe, pe], color=RED, alpha=0.15, lw=0)
b.plot([v1, v1, v0, v0, v1], [y[-1], pe, pe, pi, pi], color=RED, lw=1.8, ls="--")
b.text(0.33, 0.66, "pumping loop", color=RED, ha="center", va="center", fontsize=10.5)
b.text(0.33, 1.13, "exhaust", color=RED, ha="center", va="bottom", fontsize=10)
b.text(0.33, 0.425, "intake", color=RED, ha="center", va="top", fontsize=10)
b.text(0.19, 3.3, "compression", color=BLUE, ha="right", va="top", fontsize=10.5)
b.text(0.44, 9.5, "expansion", color=BLUE, fontsize=10.5)
b.set(xlim=(0.09, 1.3), ylim=(0.28, 60), xlabel="volume / swept volume", ylabel="pressure (bar)")
b.set_xticks([0.1, 1], ["0.1", "1"]); b.set_yticks([1, 10], ["1", "10"])
b.minorticks_off()
b.set_title("part load (log scales)", fontsize=12)
fig.tight_layout(h_pad=1.5)
save(fig)
