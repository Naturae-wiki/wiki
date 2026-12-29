import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

rng = np.random.default_rng(3)
b0, se, sT = 0.10, 0.04, 0.30


def norm(v): return (v - v.mean()) / v.std()


# 60 calibration years: noise made exactly uncorrelated, so r = 0.6
T = norm(rng.normal(size=60)); n = rng.normal(size=60); n = norm(n - T * (n * T).mean())
T, p = sT * T, b0 * sT * T + se * n
slope = (p * T).mean() / (p**2).mean()
fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 3.6))
a.plot(T, p, "+", ms=5, color=INK, alpha=0.6)
x = np.array([-1.0, 1.0])
a.plot(x, b0 * x, color=BLUE); a.plot(slope * x * 0.17, x * 0.17, color=RED)
a.text(0.97, -0.03, "inversion", color=BLUE, ha="right"); a.text(0.42, 0.165, "regression", color=RED, ha="right")
a.set_xlim(-1, 1); a.set_ylim(-0.19, 0.19)
a.set_xlabel("temperature anomaly (°C)"); a.set_ylabel("ring-width anomaly (mm)")
yr = np.arange(200)  # one value per year
true = -0.5 * ((yr >= 70) & (yr < 130))
q = b0 * true + rng.normal(0, se, 200)
k = np.ones(11) / 11; m = yr[5:-5]
b.plot(m[::2], np.convolve(q / b0, k, "valid")[::2], color=BLUE)
b.plot(m[::2], np.convolve(q * slope, k, "valid")[::2], color=RED)
b.step(yr, true, color=INK, lw=1.2, ls="--")
b.text(2, 0.42, "inversion", color=BLUE); b.text(75, 0.42, "regression", color=RED); b.text(155, 0.42, "true", color=INK)
b.set_ylim(-0.95, 0.62); b.set_xlabel("year"); b.set_ylabel("temperature anomaly (°C)")
a.text(0.03, 0.93, "(a)", transform=a.transAxes); b.text(0.03, 0.05, "(b)", transform=b.transAxes)
fig.tight_layout()
save(fig)
