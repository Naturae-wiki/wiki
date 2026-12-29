"""Spectra of five OFDM subcarriers, and the receiver window with a delayed echo."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

fig, (a, b) = plt.subplots(2, 1, figsize=(8, 6.6), gridspec_kw=dict(height_ratios=[1.1, 1]))
f = np.linspace(-3, 3, 73)
for k in range(-2, 3):
    m = k == 0
    a.plot(f, np.sinc(f - k), color=RED if m else INK, lw=2.4 if m else 0.9, ls="-" if m else "--")
a.plot(range(-2, 3), [1] * 5, "o", color=INK, ms=5)
a.axhline(0, color=INK, lw=0.5)
a.set(xlim=(-3, 3), ylim=(-0.3, 1.15), xlabel="frequency / spacing", ylabel="spectrum", yticks=[0, 1])
Tu, Tg, d = 1.0, 0.2, 0.12
T = Tu + Tg
for y, sh, name in ((1.5, 0, "direct"), (0.4, d, "echo")):
    for i, lab in ((-1, "symbol 0"), (0, "symbol 1"), (1, "symbol 2")):
        x = i * T + sh
        b.add_patch(plt.Rectangle((x, y), Tg, 0.6, fc="#d9d2c7", ec=INK, hatch="///", lw=1))
        b.add_patch(plt.Rectangle((x + Tg, y), Tu, 0.6, fc="white", ec=INK, lw=1))
        if i < 1:
            b.text(max(x + Tg, -0.55) / 2 + (x + T) / 2, y + 0.3, lab, ha="center", va="center")
    b.text(-0.6, y + 0.3, name, ha="right", va="center")
for x in (Tg, T):
    b.plot([x, x], [0.15, 2.45], color=RED, lw=2)
b.annotate("", (Tg, 2.4), (T, 2.4), arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=1.6, shrinkA=0, shrinkB=0))
b.text(Tg + 0.5, 2.5, r"receiver window $T_u$", color=RED, ha="center")
b.text(Tg / 2, 2.17, "prefix", ha="center")
b.annotate("", (0, 0.2), (d, 0.2), arrowprops=dict(arrowstyle="-", color=BLUE, lw=3, shrinkA=0, shrinkB=0))
b.text(d / 2, -0.02, "delay", color=BLUE, ha="center", va="top")
b.set(xlim=(-0.55, 1.75), ylim=(-0.3, 2.8))
b.axis("off")
fig.tight_layout()
save(fig)
