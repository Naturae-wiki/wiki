import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# two linear reservoirs: quick store (two in series, 4 h each), slow store (K = 10 d)
dt = 0.5
t = np.arange(-24, 24 * 12, dt)
A = 100e6
rain = np.where((t >= 0) & (t < 6), 40 / 6, 0.0)  # mm/h
quick = 0.32 * rain * 1e-3 * A / 3600
slow = 0.35 * rain * 1e-3 * A / 3600
Kq, Ks = 4.0, 240.0
q1 = q2 = 0.0
b = 3.0
Q, B = [], []
for i in range(len(t)):
    Q.append(q2 + b)
    B.append(b)
    f = np.exp(-dt / Kq)
    q1n = q1 * f + quick[i] * (1 - f)
    q2 = q2 * f + (q1 + q1n) / 2 * (1 - f)
    q1 = q1n
    s = np.exp(-dt / Ks)
    b = b * s + slow[i] * (1 - s)
Q, B = np.array(Q), np.array(B)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.8, 3.7), gridspec_kw=dict(width_ratios=[1.35, 1]))
m = t <= 60
ax.plot(t[m], Q[m], color=INK, label="total flow")
ax.plot(t[m], B[m], color=BLUE, ls="--", label="slow store")
i0, i1 = np.argmin(abs(t)), np.argmin(abs(t - 40))
ax.plot([t[i0], t[i1]], [Q[i0], Q[i1]], color=RED, ls=":", label="straight line")
top = 40
ax.bar(np.arange(6) + .5, 40 / 6, 0.9, bottom=top - 40 / 6, color=BLUE, alpha=.5)
ax.text(7, top - 4, "rain", color=BLUE)
ax.set(xlabel="time from start of rain (h)", ylabel="discharge (m³/s)", xlim=(-24, 60), ylim=(0, top))
ax.legend(loc="center right", bbox_to_anchor=(1.02, .6), fontsize=10)
k = slice(None, None, 4)
bx.semilogy(t[k] / 24, Q[k], color=INK)
bx.semilogy(t[k] / 24, Q[-1] * np.exp((t[-1] - t[k]) / Ks), color=BLUE, ls="--")
bx.set(xlabel="time (days)", ylabel="discharge (m³/s)", ylim=(1, 50), xlim=(-1, 12))
bx.set_yticks([1, 2, 5, 10, 20, 50], ["1", "2", "5", "10", "20", "50"])
bx.minorticks_off()
fig.tight_layout()
save(fig)
