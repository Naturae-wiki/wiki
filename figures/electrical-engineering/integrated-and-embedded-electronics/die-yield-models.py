import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

# Yield against the mean number of killer defects per die: Poisson, Murphy, Seeds.
fig, ax = plt.subplots(figsize=(6.4, 3.8))
x = np.linspace(.001, 3, 40)
for y, s, c, n, p in ((1 / (1 + x), ":", GREEN, "Seeds", (2.2, .345)), (((1 - np.exp(-x)) / x)**2, "--", RED, "Murphy", (1.62, .275)),
                      (np.exp(-x), "-", BLUE, "Poisson", (1.2, .17))):
    ax.plot(x, y, s, color=c, lw=2.2); ax.text(*p, n, color=c)
for v, t in ((.1, "1 cm² die"), (.4, "4 cm² die")):
    ax.plot(v, np.exp(-v), "o", color=INK, ms=5); ax.annotate(t, (v, np.exp(-v)), (v + .22, np.exp(-v) + .06), arrowprops=dict(arrowstyle="-", lw=.8, color=INK))
ax.set(xlabel="mean number of killer defects per die, $AD_0$", ylabel="yield", xlim=(0, 3), ylim=(0, 1.02), xticks=[0, 1, 2, 3], yticks=[0, .5, 1])
fig.tight_layout(); save(fig)
