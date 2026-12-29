import re
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))

from naturae import plt, np, INK, RED, BLUE, OCHRE, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 4.3))
F = 0.01 + 0.29 * np.linspace(0, 1, 22) ** 1.6
for D, c, ls in [(0, RED, "-"), (0.01, OCHRE, "--"), (0.1, BLUE, "-.")]:
    a.semilogy(100 * F, 1 / (D + F * (1 - D)), color=c, ls=ls, label=f"$D={D}$")
a.axvspan(2, 4, color=INK, alpha=0.12, lw=0)
a.axvspan(8, 11, color=INK, alpha=0.12, lw=0)
a.text(3, 1.15, "highly alkaline", rotation=90, ha="center", va="bottom", fontsize=9)
a.text(9.5, 1.15, "alkali basalt", rotation=90, ha="center", va="bottom", fontsize=9)
a.legend(loc="upper right")
a.set(xlim=(0, 30), ylim=(1, 110), xticks=[0, 10, 20, 30], yticks=[1, 10, 100],
      xlabel="degree of melting $F$ (%)", ylabel="melt / source concentration")
a.set_yticklabels(["1", "10", "100"])
a.minorticks_off()

h = np.sqrt(3) / 2


def xy(A, Fe, M):
    s = A + Fe + M
    return np.array([M / s + 0.5 * Fe / s, h * Fe / s])


b.plot([0, 1, 0.5, 0], [0, 0, h, 0], color=INK, lw=1.2)
b.text(-0.02, -0.03, "A\n$\\mathrm{Na_2O+K_2O}$", ha="center", va="top", fontsize=10)
b.text(1.02, -0.03, "M\nMgO", ha="center", va="top", fontsize=10)
b.text(0.5, h + 0.02, "F: iron oxides", ha="center", fontsize=10)


def curve(p, **k):
    p = np.array([xy(*q) for q in p])
    u = np.linspace(0, 1, 12)[:, None]
    c = (1 - u) ** 3 * p[0] + 3 * u * (1 - u) ** 2 * p[1] + 3 * u ** 2 * (1 - u) * p[2] + u ** 3 * p[3]
    b.plot(c[:, 0], c[:, 1], **k)
    b.annotate("", xy=c[-1], xytext=c[-2], arrowprops=dict(arrowstyle="-|>", color=k["color"], lw=1.5, shrinkA=0, shrinkB=0))


curve([(8, 48, 44), (12, 82, 6), (30, 78, 0), (72, 26, 2)], color=RED, lw=1.8)
curve([(10, 46, 44), (30, 44, 26), (48, 36, 16), (66, 25, 9)], color=BLUE, lw=1.8, ls="--")
b.text(0.24, 0.60, "tholeiitic", color=RED, ha="right", fontsize=10)
b.text(0.40, 0.19, "calc-alkaline", color=BLUE, fontsize=10)
for n, q, m, off in [("1", (1.9, 12.3, 20.8), "^", (-13, -4)), ("2", (4.5, 11.9, 4.1), "o", (6, -4)),
                     ("3", (4.8, 8.1, 3.9), "s", (6, -4)), ("4", (8.0, 2.3, 0.4), "D", (1, -14))]:
    b.plot(*xy(*q), m, color=INK, ms=5)
    b.annotate(n, xy(*q), xytext=off, textcoords="offset points", fontsize=10)
b.text(0.78, 0.92, "1 picrite\n2 basalt\n3 andesite\n4 rhyolite", va="top", fontsize=9)
b.set_aspect("equal")
b.axis("off")
b.set(xlim=(-0.2, 1.15), ylim=(-0.17, 0.95))
fig.tight_layout()
save(fig)
# Drop the indentation to keep the SVG light
svg = Path(__file__).with_suffix(".svg")
svg.write_text(re.sub(r"\n +", "\n", svg.read_text()))
