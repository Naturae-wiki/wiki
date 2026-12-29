import sys
from math import erfc
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

x, T = 500.0, 3e-3
t = np.logspace(2, 10, 161)              # s
fig, ax = plt.subplots(figsize=(6.4, 3.7))
for S, c, name, tx in ((1e-4, RED, "confined\n$S=10^{-4}$", 2.2e3), (0.2, BLUE, "unconfined\n$S_y=0.20$", 4.4e6)):
    D = T / S
    ax.plot(t, [erfc(x / (2 * np.sqrt(D * a))) for a in t], color=c)
    th = x**2 / (4 * 0.476936**2 * D)
    ax.plot(th, 0.5, "o", color=c)
    ax.text(tx, 0.62, name, color=c, ha="center")
ax.axhline(0.5, color=INK, lw=0.7, ls=":")
ax.set_xscale("log")
ticks = {3600: "1 hour", 86400: "1 day", 30 * 86400: "30 days", 3.156e7: "1 year", 3.156e9: "100 years"}
ax.set_xticks(list(ticks), list(ticks.values()))
ax.minorticks_off()
ax.set_xlim(2e2, 1e10)
ax.set_ylim(0, 1.02)
ax.set_xlabel("time after the rise of the river (log scale)")
ax.set_ylabel("rise of head, $s/s_0$")
save(fig)
