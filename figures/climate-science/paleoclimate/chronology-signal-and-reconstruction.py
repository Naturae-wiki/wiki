import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.4), gridspec_kw=dict(width_ratios=[1, 1.35]))
N = np.arange(1, 41)
for rho, c in ((0.5, RED), (0.3, BLUE), (0.1, OCHRE)):
    a.plot(N, N * rho / (1 + (N - 1) * rho), color=c, label=rf"$\rho={rho}$")
a.set(xlabel="number of trees $N$", ylabel="signal fraction $E$", xlim=(0, 40), ylim=(0, 1.02))
a.legend(loc="lower right", frameon=False)
a.text(0, 1.03, "(a) averaging trees", transform=a.transAxes, fontsize=10)

# Invented temperature history; proxy with correlation r = 0.7, calibrated by inverse regression
rng = np.random.default_rng(4)
t = np.arange(200)
T = 0.6 * np.sin(2 * np.pi * t / 100) + 0.35 * rng.standard_normal(200)
T = (T - T.mean()) / T.std()
n = rng.standard_normal(200)
n -= n.mean() + T * np.mean(n * T)  # noise exactly uncorrelated with T
n /= n.std()
r = 0.7
rec = r * (r * T + np.sqrt(1 - r**2) * n)
sm = lambda y: np.convolve(y, np.ones(21) / 21, mode="valid")
b.plot(t[10:-10], sm(T), color=INK, label="true")
b.plot(t[10:-10], sm(rec), color=RED, label="reconstructed")
b.set(xlabel="year", ylabel="temperature (scaled)", xlim=(0, 200), ylim=(-1.5, 2.1))
b.legend(loc="upper center", ncol=2, frameon=False)
b.text(0, 1.03, r"(b) 21-year means, $r=0.7$", transform=b.transAxes, fontsize=10)
fig.tight_layout()
save(fig)
