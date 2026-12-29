"""Balanced pendulum (linear model, l = 0.5 m) under state feedback, for two choices of closed-loop poles."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

A0, B0 = 9.81 / 0.5, -1 / 0.5                       # theta'' = A0 theta + B0 u
t = 1.6 * np.linspace(0, 1, 70) ** 1.5
fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.2, 3.9))
for scale, col, ls in [(1, BLUE, "-"), (2, RED, "--")]:
    s, w = 4 * scale, 3 * scale                     # poles -s +- j w
    k1, k2 = (-(s**2 + w**2) - A0) / -B0, -2 * s / -B0
    th = 0.1 * np.exp(-s * t) * (np.cos(w * t) + s / w * np.sin(w * t))
    om = -0.1 * np.exp(-s * t) * (s**2 + w**2) / w * np.sin(w * t)
    ax.plot(t, th, ls, color=col, lw=2)
    bx.plot(t, -k1 * th - k2 * om, ls, color=col, lw=2)
for a in (ax, bx):
    a.axhline(0, color=INK, lw=0.8)
    a.set(xlim=(0, 1.6), xticks=[0, 0.5, 1, 1.5], xlabel="time (s)")
ax.text(0.42, 0.045, r"poles $-4\pm3\mathrm{j}$", color=BLUE)
ax.text(0.03, -0.017, r"poles $-8\pm6\mathrm{j}$", color=RED)
ax.set(ylim=(-0.025, 0.105), yticks=[0, 0.05, 0.1], title="Tilt angle (rad)")
bx.text(0.40, 1.0, r"poles $-4\pm3\mathrm{j}$", color=BLUE)
bx.text(0.13, 4.0, r"poles $-8\pm6\mathrm{j}$", color=RED)
bx.set(yticks=[0, 2, 4, 6], title=r"Pivot acceleration (m/s$^2$)")
fig.tight_layout()
save(fig)
