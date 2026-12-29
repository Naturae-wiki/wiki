"""Changes in nutrients and oxygen when organic matter of Redfield composition is respired."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

d = np.linspace(0, 1.5, 4)          # phosphorus released, umol/kg
fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3.6), layout="constrained")
a.plot(d, 106 * d, color=INK)
a.plot(d, -138 * d, color=RED)
a.axhline(0, color=INK, lw=0.6)
a.text(0.72, 100, "inorganic carbon", ha="right")
a.text(0.72, -140, "oxygen", ha="right", color=RED)
x = 120 / 138
a.plot([x, x], [106 * x, -138 * x], "o", color=OCHRE)
a.set_ylabel("change (µmol/kg)")
b.plot(d, 16 * d, color=BLUE)
b.plot(d, 15 * d, "--", color=GREEN)
b.plot(d, d, color=OCHRE)
b.plot([x], [16 * x], "o", color=OCHRE)
b.text(0.75, 14.5, "nitrate", ha="right", color=BLUE)
b.text(0.93, 11.2, "silicate, if fully\ndissolved (diatoms)", color=GREEN, va="top")
b.text(1.0, 2.2, "phosphate", color=OCHRE)
for ax in (a, b):
    ax.set_xlabel("phosphorus released (µmol/kg)")
save(fig)
