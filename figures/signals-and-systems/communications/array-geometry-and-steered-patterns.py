"""Path difference in a uniform linear array, and patterns of 8 elements."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save

fig = plt.figure(figsize=(8, 8.6))
g = fig.add_gridspec(3, 1, height_ratios=[1.15, 1, 1])
a = fig.add_subplot(g[0])
t = np.radians(30)
u = np.array([np.sin(t), np.cos(t)])
for n in range(4):
    a.plot(n, 0, "o", color=INK, ms=9)
    a.text(n, -0.3, f"{n}", ha="center", va="top")
    s = (3 - n) * np.sin(t)  # path to the wavefront through element 3
    a.plot([n, n + 2.3 * u[0]], [0, 2.3 * u[1]], color=INK, lw=0.9)
    if n < 3:
        a.plot([n, n + s * u[0]], [0, s * u[1]], color=RED, lw=3)
w = np.array([-np.cos(t), np.sin(t)])
a.plot([3 - 0.85 * w[0], 3 + 2.75 * w[0]], [-0.85 * w[1], 2.75 * w[1]], "--", color=BLUE, lw=1.8)
a.text(3.85, -0.45, "wavefront", color=BLUE, va="center")
a.plot([0, 0], [0, 2.1], ":", color=INK, lw=1.2)
p = np.linspace(0, t, 12)
a.plot(1.8 * np.sin(p), 1.8 * np.cos(p), color=INK, lw=1)
a.text(0.36, 1.98, r"$\theta$")
a.annotate(r"$d\,\sin\theta$", (2.2, 0.33), (3.5, 0.75), color=RED, va="center", arrowprops=dict(arrowstyle="-", color=RED, lw=0.8))
a.annotate("", (0, -0.85), (1, -0.85), arrowprops=dict(arrowstyle="<|-|>", color=INK, shrinkA=0, shrinkB=0))
a.text(0.5, -0.95, "$d$", ha="center", va="top")
a.set(xlim=(-1.2, 4.8), ylim=(-1.25, 2.3), aspect="equal")
a.axis("off")

def pat(d, th, t0, N=8):
    v = 2 * np.pi * d * (np.sin(np.radians(th)) - np.sin(np.radians(t0)))
    x = abs(np.exp(1j * np.outer(v, np.arange(N))).sum(1)) / N
    return np.maximum(20 * np.log10(x + 1e-9), -32)

th = np.degrees(np.arcsin(np.linspace(-1, 1, 161)))  # hits the nulls exactly
b, c = fig.add_subplot(g[1]), fig.add_subplot(g[2])
b.plot(th, pat(0.5, th, 0), "--", color=BLUE, lw=1.3)
b.plot(th, pat(0.5, th, 30), color=RED, lw=2)
b.text(-12, -4, "broadside", color=BLUE, ha="right")
b.text(43, -4, r"steered to 30$\degree$", color=RED)
b.set_title(r"$d=\lambda/2$", loc="left")
c.plot(th, pat(1, th, 30), color=RED, lw=2)
c.text(36, -4, "main beam")
c.text(-24, -4, "grating lobe")
c.set_title(r"$d=\lambda$, steered to 30$\degree$", loc="left")
for q in (b, c):
    q.set(xlim=(-90, 90), ylim=(-30, 2), xticks=[-60, -30, 0, 30, 60], yticks=[-30, -15, 0], ylabel="dB")
b.set_xticklabels([])
c.set_xlabel(r"angle from broadside $\theta$ (degrees)")
fig.tight_layout()
save(fig)
