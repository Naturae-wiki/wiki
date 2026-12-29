import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 4.8), gridspec_kw=dict(width_ratios=[1.35, 1]))
# Left: sketch of a diagram for a eutectoid steel (nose near 1 s and 540 C), with three cooling paths.
T = np.array([710, 680, 640, 590, 540, 490, 440, 390, 340, 290, 240])
start = np.array([3.6, 2.0, 1.0, 0.3, 0.0, 0.3, 0.75, 1.2, 1.7, 2.3, 3.0])
width = np.array([1.1, 1.0, 0.9, 0.85, 0.85, 1.0, 1.1, 1.2, 1.35, 1.5, 1.6])
fine = np.linspace(240, 710, 41)
from scipy.interpolate import PchipInterpolator as P
s = P(T[::-1], start[::-1])(fine)
f = P(T[::-1], (start + width)[::-1])(fine)
a.plot(10 ** s, fine, color=INK)
a.plot(10 ** f, fine, color=INK, ls="--")
a.fill_betweenx(fine, 10 ** s, 10 ** f, color=INK, alpha=0.08, lw=0)
a.axhline(727, color=INK, lw=1, ls=":")
a.text(1.2e5, 735, "A₁", ha="right")
a.axhline(191, color=BLUE, lw=1.5)
a.text(1.2e5, 199, "Ms", ha="right", color=BLUE)
a.text(3000, 590, "pearlite", ha="left")
a.text(3000, 400, "bainite", ha="left")
a.text(60, 90, "martensite", ha="center", color=BLUE)
u = np.r_[0, 0.1, np.logspace(-0.8, 0.8, 22), 9]  # time / tau
a.plot(np.r_[u, 1e5], 20 + 830 * np.exp(-np.r_[u, 99]), color=RED, lw=1.8)
a.plot(np.r_[0.1, 5, 12, 25, 40, 600 * u[1:], 1e5], 20 + 830 * np.exp(-np.r_[0, 5, 12, 25, 40, 600 * u[1:], 6e4] / 600), color=RED, lw=1.8)
a.plot(np.r_[0.5 * u, 2e4, 2.5e4], np.r_[340 + 510 * np.exp(-u), 340, 20], color=RED, lw=1.8)
for x, y, n in [(3.4, 60, "1"), (5, 355, "2"), (150, 755, "3")]:
    a.text(x, y, n, color=RED, weight="bold", ha="center")
a.set(xscale="log", xlim=(0.1, 1.3e5), ylim=(0, 860), xlabel="time (s)", ylabel="temperature (°C)", yticks=[0, 200, 400, 600], xticks=[1, 100, 10000])
a.minorticks_off()

x = np.sort(np.r_[np.linspace(-200, 400, 30), 191.48, 330.36])
for Ms, c, ls, lab, xy in [(330.36, INK, "-", "0.40 % C", (290, 0.74)), (191.48, BLUE, "--", "0.80 % C", (-75, 0.80))]:
    y = np.where(x < Ms, 1 - np.exp(-0.011 * np.clip(Ms - x, 0, None)), 0)
    b.plot(x, y, color=c, ls=ls)
    b.plot(20, 1 - np.exp(-0.011 * (Ms - 20)), "o", color=c)
    b.text(*xy, lab, color=c, ha="center")
b.axvline(20, color=RED, lw=1, ls=":")
b.text(28, 0.03, "20 °C", color=RED)
b.set(xlim=(-200, 400), ylim=(0, 1.03), xlabel="temperature (°C)", ylabel="martensite", xticks=[-200, 0, 200, 400], yticks=[0, 0.5, 1])
fig.tight_layout()
save(fig)
