import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

L = 600.0
dx = 1.0
x = np.arange(0, L, dx) + dx / 2            # km
env = np.exp(-(((x - 300) / 85) ** 2))
h = 2.6 * env * (0.62 + 0.38 * np.cos(2 * np.pi * (x - 300) / 60)) + 0.1   # km, idealised


def cells(w):
    n = int(L / w)
    m = int(w / dx)
    edges = np.arange(n + 1) * w
    return edges, h.reshape(n, m).mean(axis=1)


fig, (a, b) = plt.subplots(2, 1, figsize=(6.8, 5), sharex=True)
s = slice(None, None, 4)
for ax, f in ((a, lambda y: y), (b, lambda y: 15 - 6.5 * y)):
    ax.plot(x[s], f(h)[s], color=INK, lw=1, label="terrain")
    for w, c in ((12, BLUE), (150, RED)):
        e, v = cells(w)
        ax.stairs(f(v), e, baseline=None, color=c, lw=1.8, label=f"{w} km")
print(h.max(), cells(150)[1], cells(12)[1].max())
a.set_ylabel("height (km)")
a.set_ylim(0, 3)
a.legend(loc="upper right")
b.set_ylabel("temperature (°C)")
b.set_xlabel("distance (km)")
b.set_xlim(0, L)
a.set_title("(a)", loc="left")
b.set_title("(b)", loc="left")
fig.tight_layout()
save(fig)
