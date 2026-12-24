"""Moody chart from f = 64/Re and the Colebrook equation. Used by content/energy-engineering/fluid-machinery/pressure-losses-in-pipes.md."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save  # noqa: E402,F401


def colebrook(Re, rough):
    x = 8.0
    for _ in range(60):
        x = -2 * np.log10(rough / 3.7 + 2.51 * x / Re)
    return 1 / x**2


fig, ax = plt.subplots(figsize=(7, 4.4))
lam = np.array([600, 2300])
ax.loglog(lam, 64 / lam, color=RED)
ax.text(560, 0.024, "laminar\n64/Re", color=RED, fontsize=9, ha="left", va="center")
ax.axvspan(2300, 4000, color=INK, alpha=0.12, lw=0)
ax.text(3030, 0.0088, "transition", fontsize=8, rotation=90, ha="center", va="bottom")
Re = np.logspace(np.log10(4000), 8, 40)
for rough, name, ls in [(0, "smooth", "--"), (1e-4, "0.0001", "-"), (4.5e-4, "0.00045", "-"),
                        (2e-3, "0.002", "-"), (1e-2, "0.01", "-"), (3e-2, "0.03", "-")]:
    f = colebrook(Re, rough)
    ax.loglog(Re, f, color=BLUE, ls=ls, lw=2.4 if rough == 4.5e-4 else 1.4)
    if rough:
        ax.text(1.25e8, f[-1], name, fontsize=8.5, va="center")
    else:
        ax.text(3.5e6, 0.0083, name, fontsize=8.5, ha="right")
ax.text(1.25e8, 0.078, r"$\varepsilon/D$", fontsize=10)
R0 = 152483
ax.plot([R0], [colebrook(R0, 4.5e-4)], "o", color=INK, ms=7, zorder=5)
ax.annotate("worked example", (R0, colebrook(R0, 4.5e-4)), (2.2e4, 0.0115), fontsize=9,
            arrowprops=dict(arrowstyle="-", color=INK, lw=0.8, shrinkB=4))
ax.set(xlim=(500, 1e8), ylim=(0.007, 0.12), xlabel="Reynolds number Re", ylabel="Darcy friction factor $f$")
ax.set_yticks([0.01, 0.02, 0.03, 0.05, 0.1], ["0.01", "0.02", "0.03", "0.05", "0.1"])
ax.minorticks_off()
save(fig)
