import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

rng = np.random.default_rng(3)
m, s0, n = 10, 400, 30
d = np.sort(s0 * rng.weibull(m, n))
P = (np.arange(1, n + 1) - 0.5) / n
fig, (a, c) = plt.subplots(1, 2, figsize=(9.2, 4), layout="constrained")
a.set_yticks([0, 0.5, 1]); a.set_xticks([200, 300, 400, 500]); c.set_yticks([-4, -2, 0, 2])
s = np.linspace(150, 560, 50)
for v, ls, col in ((1, "-", BLUE), (100, "--", RED)):
    a.plot(s, 1 - np.exp(-v * (s / s0) ** m), ls, color=col)
a.text(415, 0.42, "volume $V_0$", color=BLUE); a.text(160, 0.62, "$100\\,V_0$", color=RED)
a.set(xlim=(150, 560), ylim=(0, 1.02), xlabel="uniform tensile stress (MPa)", ylabel="probability of failure")
c.plot(np.log(d), np.log(-np.log(1 - P)), "o", color=INK, ms=4)
fit = np.polyfit(np.log(d), np.log(-np.log(1 - P)), 1)
x = np.log(np.array([245, 480]))
c.plot(x, m * (x - np.log(s0)), color=BLUE)
c.text(np.log(370), -2.5, "slope $m=10$", color=BLUE)
c.set_xticks(np.log([200, 250, 300, 400, 500]), ["200", "250", "300", "400", "500"])
c.set(xlim=np.log([195, 500]), ylim=(-5, 2), xlabel="strength (MPa, log scale)", ylabel=r"$\ln[-\ln(1-P_f)]$")
print("fit m", fit[0], "s0", np.exp(-fit[1] / fit[0]), d[0], d[-1])
save(fig)
