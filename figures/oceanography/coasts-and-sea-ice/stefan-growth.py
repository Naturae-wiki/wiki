import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

k, ri, L, dT = 2.2, 910, 334e3, 28
t = np.linspace(0, 120, 121) ** 2 / 120
def h(t, R):
    return -k * R + np.sqrt((k * R) ** 2 + 2 * k * dT * t * 86400 / (ri * L))
fig, ax = plt.subplots(figsize=(6.6, 4), layout="constrained")
for R, c, s, lab, d in [(0, INK, "-", "Stefan's law", (1, 10, 100)), (1 / 20, BLUE, "--", "with air resistance", (1, 100)),
                        (1 / 20 + 0.1 / 0.3, RED, "-", "with 10 cm of snow", (100,))]:
    ax.plot(t, h(t, R), s, color=c, label=lab)
    ax.plot(d, [h(q, R) for q in d], "o", color=c, ms=4)
ax.set_xlim(0, 120)
ax.set_ylim(0, 2.2)
ax.set_xlabel("time (days)")
ax.set_ylabel("ice thickness (m)")
ax.legend(loc="lower right")
save(fig)
