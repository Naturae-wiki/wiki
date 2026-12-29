import re
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))

from naturae import plt, np, INK, RED, BLUE, OCHRE, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 4.2))
F = 1 - np.linspace(0, 0.92, 24)
for D, c, ls, y in [(0, RED, "-", None), (0.5, OCHRE, "--", None), (1, INK, ":", None), (5, BLUE, "-.", None)]:
    a.semilogy(1 - F, F ** (D - 1), color=c, ls=ls)
a.text(0.62, 5.0, "$D=0$", color=RED, ha="right")
a.text(0.80, 1.45, "$D=0.5$", color=OCHRE)
a.text(0.80, 0.68, "$D=1$", color=INK)
a.text(0.52, 0.02, "$D=5$", color=BLUE, ha="right")
a.set(xlim=(0, 0.98), ylim=(1e-3, 20), xticks=[0, 0.5, 0.9], yticks=[1e-3, 1e-2, 0.1, 1, 10],
      xlabel="fraction crystallised, $1-F$", ylabel="$C/C_0$ in the melt")
a.set_yticklabels(["0.001", "0.01", "0.1", "1", "10"])
a.minorticks_off()

x = 1 + 4 * np.linspace(0, 1, 22) ** 1.8
b.plot(x, x ** -4.0, color=RED)
b.plot([1, 5], [1, 5 ** -4.0], color=BLUE, ls="--")
for f in (0.9, 0.7, 0.5, 0.3):
    b.plot(1 / f, f ** 4, "o", color=RED, ms=5)
    b.annotate(f"{round(100 * (1 - f))}%", (1 / f, f ** 4), xytext=(-5, -13), textcoords="offset points",
               fontsize=9, color=RED, ha="right") if f > 0.6 else b.annotate(
        f"{round(100 * (1 - f))}%", (1 / f, f ** 4), xytext=(0, 7), textcoords="offset points", fontsize=9, color=RED)
b.plot([1, 5], [1, 5 ** -4.0], "s", color=INK, ms=6)
b.text(3.1, 0.52, "mixing", color=BLUE)
b.text(1.55, 0.30, "crystallisation", color=RED)
b.text(1.12, 1.0, "parent")
b.annotate("evolved", (5, 0.0016), xytext=(4.75, 0.3), ha="center", arrowprops=dict(arrowstyle="-", color=INK, lw=0.8, shrinkB=5))
b.set(xlim=(0.6, 5.2), ylim=(0, 1.08), xticks=[1, 2, 3, 4, 5], yticks=[0, 0.5, 1],
      xlabel="incompatible element, $C/C_0$", ylabel="compatible element, $C/C_0$")
fig.tight_layout()
save(fig)
# Drop the indentation to keep the SVG light
svg = Path(__file__).with_suffix(".svg")
svg.write_text(re.sub(r"\n +", "\n", svg.read_text()))
