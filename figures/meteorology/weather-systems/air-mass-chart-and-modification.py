"""Air masses: illustrative positions on a temperature-moisture chart, and exponential warming over a warmer sea."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 4.1))

# saturation mixing ratio at 1000 hPa over liquid water
T = np.linspace(-35, 29, 24)
e = 6.112 * np.exp(17.67 * T / (T + 243.5))
a.plot(T, 622 * e / (1000 - e), color=INK)
a.text(18.5, 19.5, "saturation", ha="right", color=INK, fontsize=10)
for name, t, q, off in [("cA", -28, 0.25, 1.1), ("cP", -12, 1.0, 1.4), ("mP", 8, 5.3, -2.0),
                        ("mT", 25, 16.5, -2.2), ("cT", 37, 5, 1.3)]:
    a.plot(t, q, "o", color=RED if name[1] == "T" else BLUE, ms=7)
    a.text(t, q + off, name, ha="center", va="center", fontsize=12, fontweight="bold")
a.annotate("", xy=(6.5, 4.7), xytext=(-10.6, 1.25),
           arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4, ls="--"))
a.text(-9, 4.6, "warmer sea", fontsize=9.5, ha="center")
a.set(xlabel="temperature (°C)", ylabel="water vapour (g/kg)", xlim=(-35, 42), ylim=(0, 25),
      xticks=[-20, 0, 20, 40], yticks=[0, 10, 20])

x = np.linspace(0, 2000, 21)
CH = 1.3e-3
for h, ls, c in [(500, "-", RED), (1000, "--", INK), (2000, ":", BLUE)]:
    y = 10 - 20 * np.exp(-CH * x * 1e3 / h)
    b.plot(x, y, ls=ls, color=c)
b.text(560, 6.5, "500 m", color=RED, ha="right", fontsize=10)
b.text(1130, 3.0, "1000 m", color=INK, fontsize=10)
b.text(1300, -1.8, "2000 m", color=BLUE, fontsize=10)
b.axhline(10, color=INK, lw=0.8)
b.text(1980, 10.4, "sea", ha="right", fontsize=10)
b.set(xlabel="distance over the sea (km)", ylabel="air temperature (°C)", xlim=(0, 2000), ylim=(-10, 12.5),
      xticks=[0, 500, 1000, 1500, 2000], yticks=[-10, 0, 10])
for ax in (a, b):
    ax.xaxis.label.set_size(10.5)
    ax.yaxis.label.set_size(10.5)
fig.tight_layout()
save(fig)
