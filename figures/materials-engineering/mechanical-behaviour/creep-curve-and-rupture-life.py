import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

def strain(t, tr, rate):
    """Model creep strain (%): instantaneous + primary + steady + tertiary part."""
    x = t / tr
    return 0.10 + 0.5 * (1 - np.exp(-x / 0.05)) + 100 * rate * t + 2.0 * np.maximum(x - 0.6, 0) ** 2 / 0.16

fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.2))
t = np.concatenate([np.linspace(0, 200, 25), np.linspace(220, 1000, 30)])
y = strain(t, 1000, 2.0e-5)
a.plot(t, y, color=INK, lw=2.2)
a.plot(t[-1], y[-1], "x", color=RED, ms=9, mew=2.2)
a.plot([0, 1000], [0.6, 2.6], color=BLUE, lw=1.2, ls="--")
for x in (200, 600):
    a.axvline(x, color=INK, lw=0.8, ls=":")
for x, s in ((100, "primary"), (400, "steady state"), (800, "tertiary")):
    a.text(x, 4.9, s, ha="center")
a.annotate("rupture", (1000, y[-1]), xytext=(-62, -4), textcoords="offset points", color=RED)
a.text(560, 1.25, "steady rate", color=BLUE, fontsize=10)
a.set(xlim=(0, 1050), ylim=(0, 5.3), xlabel="time (h)", ylabel="strain (%)")
hours = np.array([1e2, 1e6])
for TC, ls, col in ((600, "-", RED), (540, "--", INK), (500, "-.", BLUE)):
    P = (TC + 273) * (20 + np.log10(hours)) / 1000
    b.plot(hours, 150 * 10 ** ((20.079 - P) / 4.2), ls=ls, color=col, lw=2, label=f"{TC} °C")
b.axhline(150, color=INK, lw=0.8, ls=":")
b.plot([1000, 49822], [150, 150], "o", color=INK, ms=6)
b.set(xscale="log", yscale="log", xlim=(1e2, 1e6), ylim=(30, 600), xlabel="rupture time (h)", ylabel="stress (MPa)")
b.set_yticks([50, 100, 150, 300, 600], ["50", "100", "150", "300", "600"])
b.minorticks_off()
b.legend(frameon=False, loc="lower left")
fig.tight_layout()
save(fig)
