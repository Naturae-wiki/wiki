import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

A, ETA = 100.0, 1 / 1200                 # 1/s, V^2/Hz (two-sided); signal power 1 V^2
B = 5 * A
DT = 1e-4
rng = np.random.default_rng(4)
N = 400_000
r = np.exp(-A * DT)
e = rng.normal(size=N) * np.sqrt(1 - r * r)
s = np.empty(N)
s[0] = 0
for i in range(1, N):
    s[i] = r * s[i - 1] + e[i]
x = s + rng.normal(size=N) * np.sqrt(ETA / DT)
k = np.arange(-150, 151)
h = 240 * np.exp(-B * np.abs(k) * DT) * DT
y = np.convolve(x, h, "same")
if __name__ == "__main__":
    print("simulated mse", np.mean((y - s)[200:-200] ** 2), "gain", h.sum())
    fig, (a, b) = plt.subplots(2, 1, figsize=(6.4, 6.2))
    f = np.geomspace(2, 2000, 18)
    ss = 2 * A / (A**2 + (2 * np.pi * f) ** 2)
    a.loglog(f, ss * 1e6, color=INK, label="signal")
    a.loglog(f, ETA * 1e6 + 0 * f, color=RED, ls="--", label="noise")
    a.set(xlabel="frequency (Hz)", ylim=(10, 60000), xlim=(2, 2000), yticks=(1e2, 1e4))
    a.set_ylabel("density (mV²/Hz)")
    a.minorticks_off()
    c = a.twinx()
    c.spines["right"].set_visible(True)
    c.semilogx(f, ss / (ss + ETA), color=BLUE, ls="-.")
    c.set(ylabel="gain", ylim=(0, 1.05), yticks=(0, 0.5, 1))
    a.plot([], [], color=BLUE, ls="-.", label="gain")
    a.legend(loc="lower left", fontsize=10)
    i0, m = 100_000, 800
    t = np.arange(m) * DT * 1000
    xb = x[i0:i0 + m].reshape(-1, 10).mean(1)
    tb = t.reshape(-1, 10).mean(1)      # small dashes in one path keep the SVG light
    b.plot(np.c_[tb - 0.2, tb + 0.2, tb * np.nan].ravel(), np.c_[xb, xb, xb * np.nan].ravel(),
           color=RED, lw=2.5, label="observed")
    b.plot(t[::10], s[i0:i0 + m:10], color=INK, lw=1.3, label="signal")
    b.plot(t[::10], y[i0:i0 + m:10], color=BLUE, lw=2.2, ls="--", label="estimate")
    b.set(xlabel="time (ms)", ylabel="voltage (V)", ylim=(-5, 6.5), xlim=(0, 80),
          xticks=(0, 40, 80), yticks=(-4, 0, 4))
    b.legend(loc="upper center", ncol=3, fontsize=10)
    a.minorticks_off()
    c.minorticks_off()
    fig.tight_layout()
    save(fig)
