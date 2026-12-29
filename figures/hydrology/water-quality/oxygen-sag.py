import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

L0, C0, v = 11.0, 70 / 9, 0.4 * 86.4     # mg/L, mg/L, km/d


def cs(t):                               # Benson and Krause, fresh water, 1 atm
    T = t + 273.15
    return np.exp(-139.34411 + 1.575701e5 / T - 6.642308e7 / T**2 + 1.2438e10 / T**3 - 8.621949e11 / T**4)


t = np.linspace(0, 10, 150)
fig, ax = plt.subplots(figsize=(6.2, 3.8))
for T, c in ((20, BLUE), (28, RED)):
    k1 = 0.3 * 1.048 ** (T - 20)
    k2 = 2.148 * 0.4**0.878 * 1.5**-1.48 * 1.024 ** (T - 20)
    D0 = cs(T) - C0
    C = cs(T) - k1 * L0 / (k2 - k1) * (np.exp(-k1 * t) - np.exp(-k2 * t)) - D0 * np.exp(-k2 * t)
    tc = np.log(k2 / k1 * (1 - D0 * (k2 - k1) / (k1 * L0))) / (k2 - k1)
    ax.plot(v * t, C, color=c)
    ax.plot([v * tc], [cs(T) - k1 / k2 * L0 * np.exp(-k1 * tc)], "o", color=c)
    ax.axhline(cs(T), color=c, ls=":", lw=1.2)
ax.text(120, 6.75, "20 °C", color=BLUE, ha="right")
ax.text(165, 5.2, "28 °C", color=RED)
ax.set_xlabel("distance below the outfall (km)")
ax.set_ylabel("dissolved oxygen (mg/L)")
ax.set_xlim(0, 345)
ax.set_ylim(0, 10)
save(fig)
