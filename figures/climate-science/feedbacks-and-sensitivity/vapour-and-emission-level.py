"""(a) L/(Rv T^2) in percent per kelvin. (b) Vapour above height z for surface 288 and 291 K,
relative humidity 0.75, lapse rate 6.5 K/km; dots where 1 kg/m^2 remains above."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

L, RV, G, RH = 2.5e6, 461.5, 6.5e-3, 0.75
es = lambda T: 611 * np.exp(L / RV * (1 / 273.15 - 1 / T))
fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3.5))
T = np.linspace(240, 305, 60)
a.plot(T, 100 * L / (RV * T**2), color=BLUE)
a.plot(288, 100 * L / (RV * 288**2), "o", color=RED)
a.annotate("288 K: 6.5 %", (288, 6.53), (264, 6.1), color=RED)
a.set(xlabel="temperature (K)", ylabel="increase of $e_s$ (% per K)", ylim=(5, 10))
z = np.arange(0, 15001, 50.0)
for Ts, c in ((288, BLUE), (291, RED)):
    t = Ts - G * z
    f = RH * es(t) / (RV * t)
    W = np.append(np.cumsum(((f[1:] + f[:-1]) * 25)[::-1])[::-1], 0)
    k = z <= 8000
    b.plot(W[k][::2], z[k][::2] / 1000, color=c, label=f"surface {Ts} K")
    z1 = np.interp(1, W[::-1], z[::-1])
    b.plot(1, z1 / 1000, "o", color=c)
    print(Ts, z1, Ts - G * z1, W[0])
b.text(2.3, 6.35, "249 K in both cases")
b.set(xlabel="vapour above (kg/m$^2$)", ylabel="height (km)", xlim=(0, 28), ylim=(0, 8))
b.legend(frameon=False, loc="center right")
for x, s in ((a, "(a)"), (b, "(b)")):
    x.set_title(s, loc="left")
fig.tight_layout()
save(fig)
