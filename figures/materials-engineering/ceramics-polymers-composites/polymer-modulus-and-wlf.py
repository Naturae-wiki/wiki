import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

# Left: illustrative model of the 10 s modulus (MPa) against T - Tg. Right: WLF shift factor, universal constants.
def log_a(d):
    return -17.44 * d / (51.6 + d)


d = np.linspace(-40, 160, 76)
la = np.where(d > -30, log_a(np.maximum(d, -30)), log_a(-30.0))
t_red = 10.0 / 10.0 ** la                      # reduced time at Tg, s
glass = 3000 * np.exp(-(t_red / 100) ** 0.5)   # glassy part relaxes in about 100 s at Tg
amorph = glass + 2 * np.exp(-t_red / 1e10)     # entanglement plateau, then flow
network = glass + 2 * (373 + d) / 373          # permanent cross-links
crystal = 4000 ** 0.5 * network ** 0.5         # half crystalline: mean of the logarithms
fig, (p, q) = plt.subplots(1, 2, figsize=(9, 4.2))
m = d <= 120
p.semilogy(d, amorph, color=RED, ls="--")
p.semilogy(d, network, color=INK, ls="-.")
p.semilogy(d[m], crystal[m], color=BLUE)
p.plot([120, 120], [crystal[m][-1], 0.1], color=BLUE, ls=":")
p.text(25, 150, "semicrystalline", color=BLUE)
p.text(122, 20, "melts", color=BLUE)
p.text(64, 4, "cross-linked", color=INK)
p.text(48, 0.35, "amorphous", color=RED, ha="right")
p.set(xlabel=r"$T - T_g$ (K)", ylabel="modulus after 10 s (MPa)", ylim=(0.1, 1e4), xlim=(-40, 160), xticks=[0, 50, 100, 150], yticks=[0.1, 10, 1e3])
p.minorticks_off()
x = np.linspace(0, 100, 41)
q.plot(x, log_a(x), color=BLUE)
for v in (10, 20):
    q.plot(v, log_a(v), "o", color=RED)
    q.text(v + 3, log_a(v), f"{v} K: {log_a(v):.2f}", color=RED, va="center")
q.set(xlabel=r"$T - T_g$ (K)", ylabel=r"$\log_{10}a_T$", xlim=(0, 100), ylim=(-12, 0), xticks=[0, 50, 100], yticks=[-12, -8, -4, 0])
fig.tight_layout()
save(fig)
