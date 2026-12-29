"""Left: star formation rate of a galaxy with 1e10 solar masses of cold gas, depletion time 2 Gyr, returned
fraction 0.4 and wind loading 1, when its gas supply continues, is cut off, or 95 percent of its gas is also ejected
at time zero while the supply stops. Right: quenched fraction 1 - (1 - e) exp(-M/M_q) with M_q = 5e10 solar masses,
for environmental quenched fractions e = 0 and 0.4 (illustrative).
Used by extragalactic-astronomy/galaxy-evolution-and-surveys/galaxy-evolution-and-quenching."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

plt.rcParams["svg.fonttype"] = "none"
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4.1))
tau = 2 / (1 - 0.4 + 1)
a.semilogy([-1, 4], [5, 5], color=BLUE)
t = np.array([0, 4])
a.semilogy(t, 5 * np.exp(-t / tau), color=RED, ls="--")
a.semilogy([0, 0, 2], [5, 0.25, 0.25 * np.exp(-2 / tau)], color=GREEN, ls=":")
a.text(1.6, 6.2, "supply continues", color=BLUE)
a.text(2.35, 1.05, "supply cut off", color=RED)
a.text(0.75, 0.17, "gas ejected and\nsupply cut off", color=GREEN, va="bottom")
a.plot([-1, 4], [0.5, 0.5], color=INK, lw=0.8)
a.text(-0.95, 0.56, "1/10", va="bottom")
a.set(xlim=(-1, 4), ylim=(0.04, 11), xlabel="time (Gyr)", ylabel="star formation rate (solar masses / yr)")
a.set_yticks([0.1, 1, 10], ["0.1", "1", "10"])
a.minorticks_off()
lm = np.linspace(9, 11.6, 50)
s = np.exp(-(10**lm) / 5e10)
b.plot(lm, 1 - s, color=RED)
b.plot(lm, 1 - 0.6 * s, color=BLUE, ls="--")
b.text(9.05, 0.6, "dense surroundings", color=BLUE)
b.text(10.55, 0.25, "isolated", color=RED)
b.set(xlim=(9, 11.6), ylim=(0, 1.03), xlabel="stellar mass (solar masses)", ylabel="quenched fraction")
b.set_xticks([9, 10, 11], ["10⁹", "10¹⁰", "10¹¹"])
fig.tight_layout(w_pad=2.5)
save(fig)
