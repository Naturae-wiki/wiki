import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.8))

# Excess temperature along an insulated-tip fin
x = np.linspace(0, 1, 25)
for mL, c, ls, y in [(0.5, INK, "-", 0.94), (1.0, BLUE, "--", 0.72), (3.0, RED, "-.", 0.19)]:
    a.plot(x, np.cosh(mL * (1 - x)) / np.cosh(mL), color=c, ls=ls, lw=2)
    a.text(0.72, y, f"mL = {mL:g}", color=c, ha="center")
a.set(xlim=(0, 1), ylim=(0, 1.05), xlabel="distance from base, x/L", ylabel="excess temperature / base value")

# Efficiency and relative heat flow
z = np.linspace(1e-3, 4, 45)
b.plot(z, np.tanh(z) / z, color=INK, lw=2.2)
b.plot(z, np.tanh(z), color=GREEN, ls="--", lw=2)
k, h, t, L = 200.0, 40.0, 0.0015, 0.030
mLc = np.sqrt(2 * h / (k * t)) * (L + t / 2)
b.plot([mLc], [np.tanh(mLc) / mLc], "o", color=RED)
b.annotate("worked example", (mLc, np.tanh(mLc) / mLc), (0.75, 1.06), color=RED, va="center",
           ha="left", arrowprops=dict(arrowstyle="-", color=RED, lw=0.8))
b.text(3.1, 0.40, r"efficiency", ha="center")
b.text(3.1, 0.90, "heat flow / limit", ha="center", color=GREEN)
b.set(xlim=(0, 4), ylim=(0, 1.1), xlabel="m × corrected length", ylabel="ratio")
a.set_xticks([0, 0.5, 1])
b.set_xticks(range(5))
for ax in (a, b):
    ax.set_yticks([0, 0.5, 1])
fig.tight_layout()
save(fig)
