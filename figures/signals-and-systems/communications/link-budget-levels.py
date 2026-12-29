"""Level diagram of a 10 km, 5.8 GHz link, with the noise and the levels needed by three constellations."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

fig, ax = plt.subplots(1, 2, figsize=(8.4, 4.8), gridspec_kw=dict(width_ratios=[1.35, 1]))
a, b = ax
loss = 20 * np.log10(4 * np.pi * 1e4 * 5.8e9 / 299792458)
lev = np.cumsum([20, -1, 16, -loss, 16])
a.step(np.arange(6) - 0.5, np.r_[lev, lev[-1]], where="post", color=INK, lw=2.4)
names = ["transmitter", "cable $-1$", "antenna $+16$", f"path $-{loss:.1f}$", "antenna $+16$"]
for i, (y, n) in enumerate(zip(lev, names)):
    a.text(i, y + 4, f"{y:.1f}".replace("-", "\u2212"), ha="center", fontsize=11)
noise = 10 * np.log10(1.380649e-23 * 290 * 8e6 * 1e3) + 1.382
a.axhline(noise, color=RED, ls="--", lw=1.8)
a.text(-0.4, noise + 3, "noise", color=RED)
a.set(xlim=(-0.5, 4.5), ylim=(-115, 52), ylabel="power (dBm)", yticks=[-100, -50, 0, 50])
a.set_xticks(range(5), names, rotation=35, ha="right", fontsize=10)
P = lev[-1]
b.axhline(P, color=INK, lw=2.4)
b.text(0.03, P + 0.7, "received", va="bottom")
b.axhline(noise, color=RED, ls="--", lw=1.8)
b.text(0.03, noise + 0.6, "noise", color=RED)
for i, (n, need) in enumerate((("QPSK", 13.54), ("16-QAM", 20.42), ("64-QAM", 26.56))):
    x = 0.17 + 0.33 * i
    b.bar(x, need, 0.2, bottom=noise, color=BLUE, alpha=0.35, lw=0)
    b.plot([x - 0.1, x + 0.1], [noise + need] * 2, color=BLUE, lw=2)
    m = P - noise - need
    b.text(x, noise + need - 1, n, ha="center", va="top", fontsize=9.5)
    if m > 2:
        b.annotate("", (x, P), (x, noise + need), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.2, shrinkA=0, shrinkB=0))
        b.text(x + 0.02, P - m / 2, f"{m:.1f} dB", va="center", fontsize=10)
b.set(xlim=(0, 1), ylim=(-106, -73), xticks=[], yticks=[-100, -90, -80], title="at the receiver")
fig.tight_layout()
save(fig)
print(lev, noise, P - noise)
