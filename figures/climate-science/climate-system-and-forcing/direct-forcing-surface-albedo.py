import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6, 3.7), layout="constrained")
R = np.linspace(0, .9, 80)
k = 1361 / 2 * .76**2 * .4
for w, c in ((1, BLUE), (.95, GREEN), (.8, OCHRE), (.23, RED)):
    f = -k * (w * .2 * (1 - R)**2 - 2 * (1 - w) * R)
    ax.plot(R, f, color=c, label=rf"$\omega={w:g}$")
ax.axhline(0, color=INK, lw=.8)
ax.legend(loc="upper left")
ax.text(.88, 5, "warming", ha="right"); ax.text(.88, -13, "cooling", ha="right")
ax.set(xlabel="surface reflectivity $R$", ylabel=r"$\Delta F/\tau$ (W/m$^2$)", xlim=(0, .9), ylim=(-40, 100))
save(fig)
