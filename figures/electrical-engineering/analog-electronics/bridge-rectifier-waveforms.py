"""Bridge rectifier with reservoir capacitor: circuit, output voltage and rectifier current."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))

from naturae import plt, np, INK, RED, BLUE, save

Vs, Vd, I, C, f = 12 * 2**0.5, 0.9, 0.5, 2200e-6, 50
w = 2 * np.pi * f
T2 = 0.5 / f


def source(t):
    return Vs * abs(np.sin(w * t)) - 2 * Vd


# diodes stop when the source falls as fast as the load discharges C
t0 = T2 / 2 + np.arcsin(I / (C * w * Vs)) / w
v0 = source(t0)
lo, hi = T2 + 1e-4, 1.5 * T2
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if source(mid) < v0 - I * (mid - t0) / C else (lo, mid)
t1 = hi

fig, (a, b, c) = plt.subplots(3, 1, figsize=(6.6, 8.4), height_ratios=[1.35, 1.3, 1])


def wire(*p):
    a.plot(*zip(*p), color=INK, lw=1.4)


def diode(p, q, name, off):
    p, q = np.array(p, float), np.array(q, float)
    u = (q - p) / np.hypot(*(q - p))
    n = np.array([-u[1], u[0]])
    m = (p + q) / 2
    wire(p, m - 0.16 * u)
    wire(m + 0.16 * u, q)
    a.fill(*zip(m - 0.16 * u + 0.17 * n, m - 0.16 * u - 0.17 * n, m + 0.16 * u), color=INK)
    wire(m + 0.16 * u + 0.17 * n, m + 0.16 * u - 0.17 * n)
    a.text(*(m + off), name, ha="center", va="center")


top, bot, lef, rig = (3, 2.4), (3, 0), (1.8, 1.2), (4.2, 1.2)
diode(lef, top, "D1", (-0.32, 0.3))
diode(rig, top, "D2", (0.32, 0.3))
diode(bot, lef, "D3", (-0.32, -0.3))
diode(bot, rig, "D4", (0.32, -0.3))
# source, joined to the left and right corners
wire((0.3, 1.52), (0.3, 2.9), (1.5, 2.9), (1.5, 1.2), lef)
wire((0.3, 0.88), (0.3, -0.5), (4.5, -0.5), (4.5, 1.2), rig)
a.add_patch(plt.Circle((0.3, 1.2), 0.32, fill=False, ec=INK, lw=1.4))
s = np.linspace(-0.18, 0.18, 14)
a.plot(0.3 + s, 1.2 + 0.1 * np.sin(s * np.pi / 0.18), color=INK, lw=1.2)
a.text(-0.15, 1.2, "$v_s$", ha="right", va="center")
# output side: positive rail above, return rail below
wire(top, (3, 3.2), (7.4, 3.2), (7.4, 1.75))
wire((7.4, 0.65), (7.4, -0.9), (3, -0.9), (3, -0.58))
wire((3, -0.42), bot)
a.add_patch(plt.matplotlib.patches.Arc((3, -0.5), 0.16, 0.16, theta1=90, theta2=270, ec=INK, lw=1.4))
wire((5.8, 3.2), (5.8, 1.3))
wire((5.8, 1.1), (5.8, -0.9))
wire((5.5, 1.3), (6.1, 1.3))
wire((5.5, 1.1), (6.1, 1.1))
a.add_patch(plt.Rectangle((7.2, 0.65), 0.4, 1.1, fill=False, ec=INK, lw=1.4))
a.plot([1.8, 3, 3, 4.2, 5.8, 5.8], [1.2, 2.4, 0, 1.2, 3.2, -0.9], "o", color=INK, ms=3.5)
a.text(5.4, 1.2, "$C$", ha="right", va="center")
a.text(7.8, 1.2, "load, $I$", va="center")
a.text(7.55, 3.1, "+")
a.text(7.55, -1.0, "−")
a.set_xlim(-0.8, 9)
a.set_ylim(-1.1, 3.4)
a.set_aspect("equal")
a.axis("off")

t = np.linspace(0, 3 * T2, 91)
b.plot(t * 1e3, np.maximum(source(t), 0), "--", color=BLUE, lw=1.2, label="without $C$")
for k in range(-1, 3):
    ch = np.linspace(t1 - T2, t0, 8) + k * T2
    b.plot(np.r_[ch, t1 + k * T2] * 1e3, np.r_[source(ch), source(t1)], color=RED, lw=2,
           label="with $C$" if k == 0 else None)
    x = np.linspace(t1 - T2, t0, 10) + k * T2
    i = C * w * Vs * np.cos(w * (x - k * T2)) + I
    c.fill_between(x * 1e3, i, color=RED, alpha=0.3, lw=0)
    c.plot(np.r_[x[0], x, x[-1]] * 1e3, np.r_[0, i, 0], color=RED, lw=1.8)
c.axhline(I, color=INK, ls=":", lw=1.3)
c.text(7.3, I + 0.2, "load $I$")
b.set_ylabel("output voltage (V)")
c.set_ylabel("diode current (A)")
c.set_xlabel("time (ms)")
b.set_ylim(0, 21)
c.set_ylim(0, 6.6)
b.legend(loc="upper center", ncol=2, frameon=False)
for ax in (b, c):
    ax.set_xlim(0, 30)
fig.tight_layout()
save(fig)
