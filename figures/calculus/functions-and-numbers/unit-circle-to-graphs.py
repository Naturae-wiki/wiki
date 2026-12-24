"""Unit circle at t = 1 and the graphs of sine and cosine over one period."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.5), gridspec_kw=dict(width_ratios=[1, 1.5]))
s = np.linspace(0, 2 * np.pi, 120)
t = 1.0
c, h = np.cos(t), np.sin(t)
bare(a)
a.plot(np.cos(s), np.sin(s), color=INK, lw=1.2)
a.plot([-1.2, 1.25], [0, 0], color=INK, lw=0.8)
a.plot([0, 0], [-1.2, 1.25], color=INK, lw=0.8)
u = np.linspace(0, t, 30)
a.plot(np.cos(u), np.sin(u), color=OCHRE, lw=4)
a.plot([0, c], [0, h], color=INK, lw=1.2)
a.plot([0, c], [0, 0], color=BLUE, lw=3)
a.plot([c, c], [0, h], color=RED, lw=3)
a.plot([c], [h], "o", color=INK, ms=6)
a.text(0.96, 0.52, "$t$", color=OCHRE, fontsize=14)
a.text(c / 2, -0.17, r"$\cos t$", color=BLUE, ha="center")
a.text(c + 0.035, 0.2, r"$\sin t$", color=RED, fontsize=8.5)
a.text(c + 0.06, h + 0.07, r"$(\cos t,\ \sin t)$")
a.text(1.04, -0.17, "1")
a.set_xlim(-1.25, 1.6)
b.plot(s, np.sin(s), color=RED)
b.plot(s, np.cos(s), color=BLUE, ls="--")
b.plot([t, t], [0, h], color=INK, lw=0.8, ls=":")
b.plot([t], [h], "o", color=RED, ms=6)
b.plot([t], [c], "o", color=BLUE, ms=6)
b.axhline(0, color=INK, lw=0.8)
b.text(2.05, 1.0, r"$\sin t$", color=RED)
b.text(5.05, 0.75, r"$\cos t$", color=BLUE, ha="right")
b.set_xticks([0, 1, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi],
             ["0", "1", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$"])
b.set_yticks([-1, 0, 1])
b.set_xlabel("$t$ (radians)")
save(fig)
