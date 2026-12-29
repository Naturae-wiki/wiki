"""Power-law sinking flux, and effect of the two particulate pumps on surface carbon dioxide."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

z = np.geomspace(100, 3700, 80)
fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3.8), layout="constrained")
for ratio, c in ((10, BLUE), (20, RED)):
    e = np.log(ratio) / np.log(37)
    a.plot((z / 100) ** -e, z, color=c, label=f"b = {e:.2f}")
a.axhline(1000, ls=":", color=INK)
a.set_ylim(3800, 0)
a.set_xlim(0, 1)
a.set_xlabel("flux / flux at 100 m")
a.set_ylabel("depth (m)")
a.legend(loc="lower right", frameon=False)
x = np.linspace(0, 0.03, 30)


def co2(d, alk):
    return (2 * d - alk) ** 2 / (alk - d)


c0 = co2(2.0, 2.3)
b.plot(1000 * x, 100 * (co2(2 - x, 2.3) / c0 - 1), color=GREEN)
b.plot(1000 * x, 100 * (co2(2 - x, 2.3 - 2 * x) / c0 - 1), color=OCHRE)
b.plot([20, 20], [100 * (co2(1.98, 2.3) / c0 - 1), 100 * (co2(1.98, 2.26) / c0 - 1)], "o", color=INK)
b.axhline(0, color=INK, lw=0.6)
b.text(18, 8, "as carbonate", ha="right", color=OCHRE)
b.text(15, -11.5, "as organic matter", ha="right", color=GREEN)
b.set_xlabel("carbon removed (µmol/kg)")
b.set_ylabel("change of dissolved CO$_2$ (%)")
save(fig)
