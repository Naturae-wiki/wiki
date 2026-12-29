"""Left: fraction modern against radiocarbon age, clean and with 1 percent foreign carbon.
Right: probabilistic calibration on an ILLUSTRATIVE curve (slope, plateau, wiggle), not IntCal data."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.3))
t = np.linspace(0, 60, 16)                      # radiocarbon ka
F = np.exp(-t / 8.033)
a.semilogy(t, 100 * F, color=INK)
a.semilogy(t, 100 * (0.99 * F + 0.01), "--", color=RED)
a.text(33, 5.5, "1% modern", color=RED, fontsize=9)
a.text(23, 0.62, "clean", ha="right", va="top", fontsize=9)
a.annotate("", (28.5, 100 * np.exp(-28.5 / 8.033)), (20, 0.62), arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
a.axvline(50, color=BLUE, lw=1, ls=":")
a.text(49.2, 30, "limit", color=BLUE, rotation=90, va="center", ha="right", fontsize=9)
a.set(xlabel="radiocarbon age (ka)", ylabel="fraction modern (%)", xlim=(0, 60), ylim=(0.05, 100))
a.minorticks_off(); a.set_yticks([0.1, 1, 10, 100], ["0.1", "1", "10", "100"])

x = np.linspace(2000, 3000, 401)                # calendar years before 1950
kx = [2000, 2150, 2250, 2330, 2410, 2520, 2620, 2700, 2800, 3000]
ky = [2050, 2170, 2330, 2440, 2400, 2460, 2425, 2580, 2700, 2880]
from scipy.interpolate import PchipInterpolator
c = PchipInterpolator(kx, ky)(x)
for m, col, ls, base in [(2240, BLUE, "-", 1900), (2430, RED, "--", 1900)]:
    p = np.exp(-0.5 * ((c - m) / 25) ** 2)
    p /= p.sum()
    cum = np.cumsum(p)
    order = np.argsort(p)[::-1]
    keep = np.zeros(len(p), bool); keep[order[:np.searchsorted(np.cumsum(p[order]), 0.95) + 1]] = True
    print(m, "95% set from", x[keep].min(), "to", x[keep].max(), "pieces", (np.diff(keep.astype(int)) == 1).sum())
    s = (p > 2e-5)
    st = 5 if col == RED else 4
    xs, ps = x[s][::st], p[s][::st]
    b.fill_between(xs, base, base + 260 * ps / 0.02, color=col, alpha=0.25, lw=0)
    b.plot(xs, base + 260 * ps / 0.02, ls, color=col, lw=1.2)
    y = np.linspace(m - 80, m + 80, 17)
    b.plot(3000 - 110 * np.exp(-0.5 * ((y - m) / 25) ** 2), y, ls, color=col, lw=1.2)
    b.axhline(m, color=col, lw=0.7, ls=":")
b.plot(x[::8], c[::8], color=INK)
b.text(2160, 2252, "steep", color=BLUE, fontsize=9, ha="left", va="bottom")
b.text(2300, 2475, "flat", color=RED, fontsize=9, ha="right", va="bottom")
b.set(xlabel="calendar age (years BP)", ylabel="radiocarbon age", xlim=(3000, 2000), ylim=(1900, 2900))
b.set_xticks([3000, 2500, 2000]); b.set_yticks([2000, 2400, 2800])
a.set_xticks([0, 20, 40, 60])
b.set_title("illustrative curve", fontsize=10)
fig.tight_layout()
save(fig)
