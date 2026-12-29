import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.5), layout="constrained")
N = np.geomspace(20, 1000, 90)
def albedo(N, H, w=3e-4):
    n = N * 1e6
    r = (3 * w / (4 * np.pi * 1000 * n))**(1 / 3)
    y = np.sqrt(3) / 2 * .15 * 2 * np.pi * r**2 * n * H
    return y / (1 + y)
for H, c in ((600, INK), (300, BLUE), (100, GREEN)):
    a.plot(N, albedo(N, H), color=c)
    a.text(24, albedo(24, H) + .07, f"{H} m", color=c)
a.plot([100, 200], albedo(np.array([100, 200]), 300), "o", color=RED, ms=5)
a.set_xscale("log"); a.set_xticks([20, 100, 200, 1000], ["20", "100", "200", "1000"]); a.minorticks_off()
a.set(xlabel="droplets per cm$^3$", ylabel="cloud albedo $A$", ylim=(0, 1), xlim=(20, 1000))
A = np.linspace(0, 1, 80)
b.plot(A, A * (1 - A) / 3, color=RED)
b.plot([.5, .5], [0, 1 / 12], color=INK, lw=.8, ls="--")
b.text(.5, .087, "1/12", ha="center")
b.set(xlabel="cloud albedo $A$", ylabel=r"$\partial A/\partial\ln N$", xlim=(0, 1), ylim=(0, .1))
save(fig)
