"""Plane slider bearing: film and pressure."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

eta, U, L, h2, m = 0.03, 5.0, 0.05, 30e-6, 2.2
h1 = m * h2
x = np.linspace(0, L, 36)
h = h1 + (h2 - h1) * x / L
p = 6 * eta * U * L / (h1**2 - h2**2) * (h1 - h) * (h - h2) / h**2
fig, (a, b) = plt.subplots(2, 1, figsize=(7.2, 5.4), sharex=True)
a.plot(x * 1e3, p / 1e6, color=RED)
a.fill_between(x * 1e3, p / 1e6, color=RED, alpha=0.12, lw=0)
i = 0.6875 * L * 1e3
for q in (a, b):
    q.axvline(i, color=INK, ls=":", lw=1)
a.text(i - 0.8, 0.35, "$h = h^*$", ha="right")
a.set_ylabel("pressure (MPa)"); a.set_ylim(0, 2.4); a.set_yticks([0, 1, 2])
b.fill_between(x * 1e3, h * 1e6, 85, color="#cfc8bf", lw=0)
b.plot(x * 1e3, h * 1e6, color=INK)
b.fill_between([0, 50], -14, 0, color="#cfc8bf", lw=0)
b.axhline(0, color=INK)
for x0 in (0.004, 0.0344, 0.0452):     # velocity profiles, common scale
    hh = h1 + (h2 - h1) * x0 / L
    dp = 6 * eta * U * (hh - 2 * h1 * h2 / (h1 + h2)) / hh**3
    y = np.linspace(0, hh, 14)
    v = U * (1 - y / hh) - dp * y * (hh - y) / (2 * eta)
    b.plot(x0 * 1e3 + v * 0.75 , y * 1e6, color=BLUE)
    b.plot([x0 * 1e3] * 2, [0, hh * 1e6], color=BLUE, lw=0.8)
b.annotate("", xy=(24, -7), xytext=(16, -7), arrowprops=dict(arrowstyle="-|>", color=INK, lw=2))
b.text(24.6, -7, "$U$", va="center")
b.text(25, 66, "fixed pad", ha="center"); b.text(13, 25, "oil", ha="center")
b.set_xlim(0, 51); b.set_ylim(-14, 85); b.set_yticks([0, 30, 66]); b.set_xticks([0, 25, 50])
b.set_xlabel("position $x$ (mm)"); b.set_ylabel("height ($\\mathrm{\\mu m}$)")
fig.tight_layout()
save(fig)
