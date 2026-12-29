import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

q0, r = 15.0, 0.0030 / 0.028
Fc = q0 / 4 * r
fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.8))
F = Fc * (1 - np.linspace(1, 0, 60)**2)
s = np.sqrt(1 - F / Fc)
a.plot(F, q0 / 2 * (1 + s), color=BLUE)
a.plot(F, q0 / 2 * (1 - s), color=BLUE, ls="--")
G = np.linspace(0, 0.6, 60)
a.plot(G, -(q0 / 2) * (np.sqrt(1 + G / Fc) - 1), color=RED)
a.axvline(Fc, color=INK, lw=0.8, ls=":")
a.axhline(0, color=INK, lw=0.6)
a.text(0.05, 9.5, "sinking in the north", color=BLUE, fontsize=10)
a.text(0.12, -4.9, "sinking in the tropics", color=RED, fontsize=10)
a.text(Fc + 0.012, 12.5, r"$F_c$")
a.set(xlabel="freshwater flux F (Sv)", ylabel="overturning q (Sv)", xlim=(0, 0.6), ylim=(-6, 16))
a.text(0.0, 1.03, "a", transform=a.transAxes, weight="bold")

# (b) see-saw: period 3000 yr, north warm for 1500 yr, southern reservoir tau = 1000 yr
t = np.linspace(-6, 6, 181)
north = np.where(np.mod(t, 3) < 1.5, 1.0, -1.0)
ph = np.mod(t, 3)
A = np.tanh(0.75)
south = np.where(ph < 1.5, -1 + (1 + A) * np.exp(-ph), 1 - (1 + A) * np.exp(-(ph - 1.5)))
m = t >= 0
b.step(t[m], north[m] + 1.6, color=BLUE, where="post")
b.plot(t[m], south[m] - 1.6, color=RED)
b.set(xlabel="time (thousand years)", ylabel="temperature (arbitrary units)", yticks=[], ylim=(-3, 3.4), xlim=(0, 6))
b.text(0.1, 2.85, "north", color=BLUE)
b.text(0.1, -0.55, "south", color=RED)
b.text(0.0, 1.03, "b", transform=b.transAxes, weight="bold")
fig.tight_layout()
save(fig)
