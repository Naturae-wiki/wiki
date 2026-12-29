"""Subsidence of a stretched basin (McKenzie model) and flexure of a foreland plate."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

rm, rc, rw, aT, Tm, L, tc, kap = 3300, 2800, 1030, 3.2e-5, 1350, 125e3, 35e3, 8e-7
ra, rl = rm * (1 - aT * Tm), rm * (1 - aT * Tm * (1 + tc / L) / 2)
rcm = rc * (1 - aT * Tm * tc / L / 2)
tau = L**2 / np.pi**2 / kap / 3.156e13
E0 = 4 * L * rm * aT * Tm / (np.pi**2 * (rm - rw))
fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 4.3), layout="constrained")
t = np.array([0, 5, 10, 20, 30, 45, 60, 80, 100, 125, 150])
for beta, ls in ((1.25, ":"), (1.5, "--"), (2, "-"), (4, "-.")):
    s0 = (1 - 1 / beta) * (tc * (ra - rcm) - (L - tc) * (rl - ra)) / (ra - rw)
    s = s0 + E0 * beta / np.pi * np.sin(np.pi / beta) * (1 - np.exp(-t / tau))
    a.plot(np.r_[-6, 0, t], np.r_[0, 0, s] / 1000, color=BLUE if beta != 2 else INK, ls=ls, lw=2.2)
    a.text(153, s[-1] / 1000, f"β = {beta:g}", fontsize=9.5, va="center")
a.set(xlim=(-6, 185), ylim=(6, -0.2), xticks=[0, 50, 100, 150], yticks=[0, 2, 4, 6], xlabel="Time after rifting (Myr)", ylabel="Subsidence (km)")
a.set_title("(a)", fontsize=11, loc="left")

al = (4 * (70e9 * 30e3**3 / 12 / (1 - 0.0625)) / (900 * 9.81)) ** 0.25 / 1000
x = np.array([0, 15, 30, 50, 70, 90, 110, 130, 147, 165, 185, 205, 220, 240, 270, 300, 340, 380, 420])
w = 5 * np.exp(-x / al) * np.cos(x / al)
b.axhline(0, color=INK, lw=0.8, ls=":")
m = x <= 147
b.fill_between(x[m], 0, w[m], color=OCHRE, alpha=0.3, lw=0)
b.plot(x, w, color=INK, lw=2.4)
b.fill([0, 0, -60, -60], [0, 5, 6, -2], color=RED, alpha=0.35, lw=0)
b.text(-31, 2.2, "thrust\nload", color=RED, fontsize=9.5, ha="center", va="center")
b.text(43, 1.0, "foredeep", fontsize=9.5, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=1))
b.annotate("forebulge\n0.34 km high", (220, -0.34), (270, 1.6), fontsize=9.5, ha="center", va="center",
           arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
b.set(xlim=(-60, 420), ylim=(6, -2), xticks=[0, 100, 200, 300, 400], yticks=[0, 2, 4, 6], xlabel="Distance (km)", ylabel="Deflection (km)")
b.set_title("(b)", fontsize=11, loc="left")
save(fig)
