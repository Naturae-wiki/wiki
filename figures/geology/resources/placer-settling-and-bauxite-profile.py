"""Left: settling speed of spheres in water. Right: sketch of a bauxite profile over granite."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save


def speed(D, rho):
    """Ferguson-Church interpolation for spheres (C1 = 18, C2 = 0.4), water at 20 C."""
    s = 9.81 * (rho - 1000) / 1000
    return s * D**2 / (18 * 1e-6 + np.sqrt(0.75 * 0.4 * s * D**3))


fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.3), gridspec_kw=dict(width_ratios=[1.25, 1]))
D = np.logspace(-1.7, 1.0, 22)
for rho, c, ls, name, xy in [(19300, OCHRE, "-", "gold", (11, 2.2)), (7000, GREEN, "-.", "cassiterite", (11, 1.2)),
                             (2650, INK, "--", "quartz", (11, 0.65))]:
    a.loglog(D, speed(D * 1e-3, rho), color=c, ls=ls)
    a.text(*xy, name, color=c)
v = speed(2e-4, 2650)
d = [0.2 / 3.571, 0.2 / 1.991, 0.2]
a.plot([d[0], d[2]], [v, v], color=RED, lw=1)
a.plot(d, [v] * 3, "o", color=RED, ms=5)
a.annotate("settle\ntogether", (d[2], v), (0.75, 0.0042), color=RED, fontsize=10, arrowprops=dict(arrowstyle="-", color=RED, lw=0.7))
a.set(xlabel="grain diameter (mm)", ylabel="settling speed (m/s)", xlim=(0.02, 10), ylim=(1e-3, 3))
a.set_xticks([0.1, 1, 10], ["0.1", "1", "10"]); a.set_yticks([0.001, 0.01, 0.1, 1], ["0.001", "0.01", "0.1", "1"])
a.minorticks_off(); a.set_title("Spheres falling in water", fontsize=10); b.set_title("Bauxite profile (sketch)", fontsize=10)

zones = [(0, 1.2, 30, "iron crust", 0.45), (1.2, 4.2, 50, "bauxite", 0), (4.2, 7.6, 30, "kaolinite clay", 0.22),
         (7.6, 10, 15, "granite", 0.08)]
for top, bot, al, name, h in zones:
    b.barh((top + bot) / 2, al, height=bot - top, color=(0.17, 0.15, 0.14, h), edgecolor=INK, lw=1)
    b.text(al + 2, (top + bot) / 2, name, va="center")
b.text(3, 2.7, "ore", va="center", color=RED)
b.set(xlim=(0, 85), ylim=(10, 0), xlabel="Al₂O₃ (% by mass)", ylabel="depth (not to scale)")
b.set_xticks([0, 25, 50]); b.set_yticks([])
fig.tight_layout()
save(fig)
svg = Path(__file__).with_suffix(".svg")  # drop indentation to keep the file small
svg.write_text("\n".join(l.strip() for l in svg.read_text().splitlines()) + "\n")
