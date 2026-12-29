import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Simulated record: 40 annual maxima from a Gumbel law with mu = 300, beta = 90 m3/s
G = 0.5772156649
x = np.sort(np.random.default_rng(2).gumbel(300, 90, 40))
n = len(x)
F = np.arange(1, n + 1) / (n + 1)
red = lambda F: -np.log(-np.log(F))
s = x.std(ddof=1)
b = s * np.sqrt(6) / np.pi
m = x.mean() - G * b

y = np.linspace(-1.4, 7.0, 60)
K = (y - G) * np.sqrt(6) / np.pi
se = s / np.sqrt(n) * np.sqrt(1 + 1.14 * K + 1.10 * K**2)

fig, ax = plt.subplots(figsize=(6.2, 4.2))
ax.fill_between(y, m + b * y - 1.645 * se, m + b * y + 1.645 * se, color=BLUE, alpha=0.15, lw=0)
ax.plot(y, m + b * y, color=BLUE, label="fit by moments, 90% band")
ax.plot(y, 300 + 90 * y, color=RED, ls="--", label="true law")
ax.plot(red(F), x, "o", ms=4, color=INK, label="simulated record")
T = np.array([1.1, 2, 5, 10, 50, 100, 1000])
ax.set_xticks(red(1 - 1 / T), ["1.1", "2", "5", "10", "50", "100", "1000"])
ax.set_xlim(-1.4, 7.0)
ax.set_ylim(0, 1100)
ax.set_xlabel("return period $T$ (years), scale linear in $y$")
ax.set_ylabel("annual maximum discharge (m³/s)")
ax.legend(loc="upper left", frameon=False)
save(fig)
if __name__ == "__main__":
    print(x.round(0), x.mean(), s, b, m)
    for t in (2, 10, 100, 1000):
        Y = red(1 - 1 / t); k = (Y - G) * 6**.5 / np.pi
        print(t, Y, k, m + b * Y, 300 + 90 * Y, s / n**.5 * (1 + 1.14 * k + 1.1 * k * k)**.5)
    print("T of largest", (n + 1), "fit T of max", 1 / (1 - np.exp(-np.exp(-(x[-1] - m) / b))), "fitT of true100", 1/(1-np.exp(-np.exp(-(714-m)/b))))
