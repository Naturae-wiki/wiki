"""First-order motor identified from noisy data: simulated model on new data, and error against model order."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

T, A0 = 0.05, np.exp(-0.1)
B0 = 2 * (1 - A0)


def data(n, seed):
    """Random +-1 V input held for 5 samples; equation noise of standard deviation 0.05."""
    rng = np.random.default_rng(seed)
    u, y = np.repeat(rng.choice([-1.0, 1.0], n // 5 + 1), 5)[:n], np.zeros(n)
    for k in range(n - 1):
        y[k + 1] = A0 * y[k] + B0 * u[k] + 0.05 * rng.standard_normal()
    return u, y


def regressors(u, y, n):
    return np.array([np.r_[y[k - n:k][::-1], u[k - n:k][::-1]] for k in range(n, len(y))]), y[n:]


ue, ye = data(200, 1)
uv, yv = data(200, 2)
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.4), width_ratios=(1.5, 1))
F, Y = regressors(ue, ye, 1)
th = np.linalg.lstsq(F, Y, rcond=None)[0]
s = np.zeros(200)
for k in range(199):
    s[k + 1] = th[0] * s[k] + th[1] * uv[k]
m = 80
t = np.arange(m) * T
a.step(t, uv[:m] * 0.25 - 2.6, where="post", color=INK, lw=1)
a.text(4.05, -2.68, "input")
a.plot(t, yv[:m], ".", color=BLUE, ms=5, label="new data")
a.plot(t, s[:m], color=RED, lw=1.6, label="model")
a.set(xlabel="$t$ (s)", ylabel="speed (rad/s)", ylim=(-3, 2.7), xlim=(0, 4))
a.set_yticks([-1, 0, 1])
a.set_xticks([0, 2, 4])
a.legend(loc="upper center", ncol=2)
O = [1, 2, 5, 10, 20, 30, 40]
E1, E2 = [], []
for n in O:
    F, Y = regressors(ue, ye, n)
    q = np.linalg.lstsq(F, Y, rcond=None)[0]
    G, Z = regressors(uv, yv, n)
    E1.append(np.sqrt(np.mean((Y - F @ q) ** 2)))
    E2.append(np.sqrt(np.mean((Z - G @ q) ** 2)))
b.plot(O, E1, color=BLUE, marker="s", ms=4, ls="--")
b.plot(O, E2, color=RED, marker="o", ms=4)
b.axhline(0.05, color=INK, ls=":", lw=1.2)
b.text(40, 0.0505, "noise", ha="right", va="bottom")
b.text(24, 0.0625, "new data", color=RED, ha="right")
b.text(17, 0.034, "fitted data", color=BLUE, ha="right")
b.set(xlabel="model order $n$", ylabel="rms error (rad/s)", ylim=(0.02, 0.07), xlim=(0, 41))
b.set_xticks([1, 20, 40])
b.set_yticks([0.03, 0.05, 0.07])
fig.tight_layout()
save(fig)
