import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.5), layout="constrained")
C = np.linspace(278, 900, 100)
F = lambda c: 5.35 * np.log(c / 278)
a.plot(C, F(C), color=RED)
for c, t in ((410, "410 ppm (2019)"), (556, "556 ppm (doubling)")):
    a.plot(c, F(c), "o", color=INK, ms=5)
    a.annotate(f"{t}\n{F(c):.2f}", (c, F(c)), xytext=(12, -22), textcoords="offset points")
a.set(xlabel="CO$_2$ concentration (ppm)", ylabel="forcing (W/m$^2$)", xlim=(260, 900), ylim=(0, 7))
# IPCC AR6 chapter 7, effective radiative forcing 1750-2019
d = [("CO$_2$", 2.16, 1.90, 2.41), ("CH$_4$", .54, .43, .65), ("halogenated", .41, .33, .49), ("N$_2$O", .21, .18, .24),
     ("ozone", .47, .24, .71), ("land use", -.20, -.30, -.10), ("human total", 2.72, 1.96, 3.48)]
for i, (n, m, lo, hi) in enumerate(d):
    b.barh(-i, m, color=INK if i == 6 else (RED if m > 0 else BLUE), alpha=.65, height=.6)
    b.errorbar(m, -i, xerr=[[m - lo], [hi - m]], color=INK, capsize=3, lw=1)
b.set_yticks([-i for i in range(7)], [x[0] for x in d])
b.axvline(0, color=INK, lw=.8)
b.set(xlabel="effective forcing, 1750-2019 (W/m$^2$)", xlim=(-.6, 3.7))
save(fig)
