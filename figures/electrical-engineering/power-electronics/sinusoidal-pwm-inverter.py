"""H-bridge, sinusoidal PWM waveforms with 15 carrier periods per cycle, and the spectra of square wave and PWM."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))

from naturae import plt, np, INK, RED, BLUE, save

m, N = 0.8, 15
fig, (h, a, b, c) = plt.subplots(4, 1, figsize=(6.8, 10), height_ratios=[1.35, 1, 1, 1.25])


lines = []


def wire(*p):
    lines.extend([*p, (np.nan, np.nan)])


def switch(x, y, name):
    """Switch between y and y + 1.2 with its antiparallel diode."""
    wire((x, y), (x, y + 0.35), (x - 0.25, y + 0.85))
    wire((x, y + 0.85), (x, y + 1.2))
    wire((x, y + 0.1), (x + 0.55, y + 0.1), (x + 0.55, y + 0.45))
    h.fill([x + 0.4, x + 0.7, x + 0.55], [y + 0.45, y + 0.45, y + 0.75], color=INK)
    wire((x + 0.4, y + 0.75), (x + 0.7, y + 0.75))
    wire((x + 0.55, y + 0.75), (x + 0.55, y + 1.1), (x, y + 1.1))
    h.text(x - 0.4, y + 0.6, name, ha="right", va="center")


for x, up, lo in ((2.6, "S1", "S2"), (7.2, "S3", "S4")):
    switch(x, 1.6, up)
    switch(x, 0, lo)
    wire((x, 1.2), (x, 1.6))
    wire((x, 2.8), (x, 3.0))
    wire((x, 0), (x, -0.2))
wire((7.2, 3.0), (0, 3.0), (0, 1.5))
wire((0, 1.3), (0, -0.2), (7.2, -0.2))
wire((-0.35, 1.5), (0.35, 1.5))
wire((-0.18, 1.3), (0.18, 1.3))
wire((2.6, 1.4), (4.3, 1.4))
wire((5.5, 1.4), (7.2, 1.4))
wire((4.3, 1.2), (5.5, 1.2), (5.5, 1.6), (4.3, 1.6), (4.3, 1.2))
h.plot(*zip(*lines), color=INK, lw=1.4)
h.plot([2.6, 7.2], [1.4, 1.4], "o", color=INK, ms=3.5)
h.text(4.9, 1.72, "load", ha="center")
h.text(4.1, 1.0, "+", ha="center", va="center")
h.text(5.7, 1.0, "−", ha="center", va="center")
h.text(4.9, 0.9, "$v$", ha="center", va="center")
h.text(2.35, 1.4, "A", ha="right", va="center")
h.text(7.4, 1.4, "B", va="center")
h.text(-0.5, 1.4, "$V_{dc}$", ha="right", va="center")
h.set_xlim(-1.6, 8.6)
h.set_ylim(-0.3, 3.1)
h.set_aspect("equal")
h.axis("off")

t = np.linspace(0, 1, 33)
k = np.arange(-0.25, N + 0.5, 0.5) / N
tri = np.where(np.arange(len(k)) % 2 == 0, -1, 1)


def carrier(x):
    return np.interp(x, k, tri)


a.plot(k, tri, color=INK, lw=0.9)
a.plot(t, m * np.sin(2 * np.pi * t), color=RED, lw=2.2)
a.set_ylabel("control")
a.set_yticks([-1, 0, 1])

x = (np.arange(300000) + 0.5) / 300000
pwm = np.where(m * np.sin(2 * np.pi * x) > carrier(x), 1, -1)
e = np.flatnonzero(np.diff(pwm)) + 1
b.step(np.r_[0, x[e], 1], np.r_[pwm[0], pwm[e], pwm[-1]], where="post", color=BLUE, lw=1.2)
b.plot(t, m * np.sin(2 * np.pi * t), "--", color=RED, lw=2.2)
b.set_ylabel("$v/V_{dc}$")
b.set_yticks([-1, 0, 1])
b.set_xlabel("time / period", labelpad=1)
for ax in (a, b):
    ax.set_xlim(0, 1)
    ax.set_ylim(-1.15, 1.15)
    ax.set_xticks([0, 1])
a.set_xticks([])

amp = 2 * abs(np.fft.rfft(pwm)) / len(x)
n = np.arange(1, 34)
sq = n[n % 2 == 1]
def stems(x, y, **kw):
    c.plot(np.repeat(x, 3), np.c_[0 * y, y, np.nan * y].ravel(), **kw)


stems(sq - 0.18, 4 / np.pi / sq, color=INK, lw=1.6)
c.plot(sq - 0.18, 4 / np.pi / sq, "o", mfc="white", mec=INK, ms=5, label="square wave")
p = n[amp[n] > 0.02]
stems(p + 0.18, amp[p], color=BLUE, lw=2.4)
c.plot(p + 0.18, amp[p], "s", color=BLUE, ms=5, label="PWM")
c.legend(loc="upper right")
c.set_xticks([1, 5, 15, 30])
c.set_xlim(0, 34)
c.set_ylim(0, 1.4)
c.set_yticks([0, 1])
c.set_xlabel("order")
c.set_ylabel("amplitude / $V_{dc}$")
fig.tight_layout()
save(fig)
