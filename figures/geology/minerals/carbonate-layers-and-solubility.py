"""Left: order of the cation and carbonate layers along c in calcite and dolomite (repeat heights to scale). Right: computed solubility against CO2 pressure."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.4), gridspec_kw=dict(wspace=0.25, width_ratios=[1.25, 1]))
for x0, c, cats, name in ((0, 17.061, ["Ca"] * 7, "calcite"), (9.2, 16.002, ["Ca", "Mg"] * 3 + ["Ca"], "dolomite")):
    for i, el in enumerate(cats):
        y = c * i / 6
        a.plot(x0 + np.arange(4) * 1.2, [y] * 4, "o", ms=12 if el == "Ca" else 8, mfc="#c9d6df" if el == "Ca" else RED, mec=INK, mew=0.8)
        if i < 2: a.text(x0 + 4.35, y, el, fontsize=10, va="center")
        if i < 6:
            a.plot(x0 + np.arange(4) * 1.2, [y + c / 12] * 4, "_", ms=13, mew=3, color=BLUE)
    a.text(x0 + 1.8, c + 1.1, f"{name}, {c / 10:.2f} nm", ha="center", fontsize=10.5)
a.text(4.35, 17.061 / 12, "CO₃", fontsize=9, va="center"); a.text(13.55, 16.002 / 12, "CO₃", fontsize=9, va="center")
a.set_xlim(-1.2, 15.2); a.set_ylim(-0.9, 19.2); a.set_aspect("equal"); a.axis("off")

p = np.geomspace(1e-4, 1, 12)
s = lambda p, r=1: 1e3 * (r * 8.7e-9 * 4.3e-7 * 0.034 / 4.7e-11 * p / 4) ** (1 / 3)
b.loglog(p, s(p), color=INK); b.loglog(p, s(p, 1.40), color=RED, ls="--")
for q, lab in ((4.2e-4, "open air"), (4.2e-2, "soil air")):
    b.plot(q, s(q), "o", color=INK, ms=6)
    b.annotate(lab, (q, s(q)), (q * 1.4, s(q) * 0.70), fontsize=9.5, va="top")
b.text(1.6e-2, 3.6, "aragonite", ha="right", fontsize=10.5); b.text(0.25, 4.3, "calcite", fontsize=10.5)
b.set(xlim=(1e-4, 1), ylim=(0.3, 12), xlabel="CO₂ pressure (bar)", ylabel="Ca (mmol/L)", yticks=[1, 10], xticks=[1e-4, 1e-2, 1])
b.set_yticklabels(["1", "10"]); b.set_xticklabels(["10⁻⁴", "10⁻²", "1"]); b.minorticks_off()
save(fig)
