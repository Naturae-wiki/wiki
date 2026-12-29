import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

# density (Mg/m^3), Young's modulus (GPa), colour, marker, label offset
M = {"steel": (7.85, 210, BLUE, "o", (6, -14)), "titanium": (4.43, 114, INK, "v", (-52, 7)),
     "aluminium": (2.70, 70, RED, "s", (-62, 7)), "carbon-epoxy": (1.56, 139, OCHRE, "D", (-72, 9)),
     "wood": (0.60, 12, GREEN, "^", (8, -10)), "nylon": (1.14, 2.5, INK, "*", (-14, -17))}
fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.4))
rho = np.array([0.3, 20])
for n, ls in ((1, "-"), (2, "--"), (3, ":")):
    a.plot(rho, 210 * (rho / 7.85) ** n, color=INK, lw=1.2, ls=ls)
for name, (r, E, c, m, off) in M.items():
    a.plot(r, E, m, color=c, ms=8)
    a.annotate(name, (r, E), xytext=off, textcoords="offset points", color=c)
a.plot([], [], "-", color=INK, lw=1.2, label="tie")
a.plot([], [], "--", color=INK, lw=1.2, label="beam")
a.plot([], [], ":", color=INK, lw=1.2, label="panel")
a.legend(frameon=False, fontsize=9, loc="upper left")
a.set(xscale="log", yscale="log", xlim=(0.4, 12), ylim=(1, 1500), xlabel=r"$\rho$ (Mg/m$^3$)",
      ylabel=r"$E$ (GPa)")
a.set_xticks([0.5, 1, 2, 5, 10], ["0.5", "1", "2", "5", "10"])
a.set_yticks([1, 10, 100, 1000], ["1", "10", "100", "1000"])
a.minorticks_off()
pos = np.arange(3)
for name in ("steel", "titanium", "aluminium", "carbon-epoxy", "wood"):
    r, E, c, m, _ = M[name]
    v = [(r / 7.85) * (210 / E) ** (1 / n) for n in (1, 2, 3)]
    print(name, np.round(v, 3))
    b.plot(pos, v, marker=m, color=c, ms=8, lw=1, ls=":")
    b.annotate(name, (2, v[2]), xytext=(9, {"wood": -10, "carbon-epoxy": 2}.get(name, -4)), textcoords="offset points", color=c)
b.set_xticks(pos, ["tie", "beam", "panel"])
b.set(xlim=(-0.2, 3.0), ylim=(0, 1.5), yticks=[0, 0.5, 1, 1.5], ylabel="mass / steel mass")
fig.tight_layout()
save(fig)
