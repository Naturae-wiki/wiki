import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

from matplotlib.ticker import MaxNLocator

# Model steel: Hooke's law with E, then true stress = K * (true strain)^n (MPa)
E, K, n = 210e3, 800.0, 0.20
e0 = (K / E) ** (1 / (1 - n))


def true_stress(t):
    return np.where(t < e0, E * t, K * np.maximum(t, 1e-12) ** n)


fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4.3), gridspec_kw=dict(width_ratios=[1.35, 1]))
t = np.concatenate([[0, e0], np.linspace(0.0015, 0.02, 12), np.linspace(0.025, n, 24)])
s = true_stress(t)
a.plot(np.exp(t) - 1, s * np.exp(-t), color=BLUE)
a.plot(t, s, color=RED, lw=1.6)
su, eu = K * n**n * np.exp(-n), np.exp(n) - 1
# after necking: engineering curve is a smooth sketch from (eu, su) to the measured fracture point
ef, sf = 0.32, 24000 / (25 * np.pi)
x = np.linspace(eu, ef, 20)
a.plot(x, su - (su - sf) * ((x - eu) / (ef - eu)) ** 2, color=BLUE, ls="--")
a.plot(ef, sf, "x", color=BLUE, ms=9, mew=2)
a.plot(eu, su, "o", color=BLUE)
a.plot(n, K * n**n, "s", color=RED)
a.annotate("maximum load,\nnecking starts", (eu, su), xytext=(0.235, 520), fontsize=9)
a.text(ef, sf - 45, "fracture", ha="center", fontsize=9, color=BLUE)
a.text(0.075, 515, "true", color=RED, ha="right")
a.text(0.1, 385, "engineering", color=BLUE)
a.set(xlim=(0, 0.36), ylim=(0, 660), xlabel="strain", ylabel="stress (MPa)", title="whole test")

z = np.concatenate([[0, e0], np.linspace(0.001, 0.0065, 15)])
b.plot(np.exp(z) - 1, true_stress(z) * np.exp(-z), color=BLUE)
b.plot([0.002, 0.002 + 300 / E], [0, 300], color=INK, ls="--", lw=1.2)
sp = 252.7  # intersection of the offset line with the engineering curve
b.plot(0.002 + sp / E, sp, "o", color=INK)
b.annotate(r"$R_{p0.2}$", (0.002 + sp / E, sp), xytext=(7, -15), textcoords="offset points")
b.text(0.0026, 60, "slope $E$, shifted\nby 0.002", fontsize=9, va="center", ha="left")
b.set(xlim=(0, 0.0065), ylim=(0, 340), xlabel="engineering strain", title="start of the test")
b.xaxis.set_major_locator(MaxNLocator(4))
fig.tight_layout()
save(fig)
