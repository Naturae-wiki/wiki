import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.8))
w = np.linspace(0, 4, 30)
a.plot(w, 100 * (1.07**w - 1), color=RED)
a.fill_between(w, 100 * (1.01**w - 1), 100 * (1.03**w - 1), color=BLUE, alpha=0.3, lw=0)
a.plot(w, 100 * (1.02**w - 1), color=BLUE)
a.text(2.4, 21, "vapour", color=RED, ha="right")
a.text(2.6, 11.5, "precipitation", color=BLUE, ha="left")
a.set_xlabel("warming (K)")
a.set_ylabel("increase (%)")
a.set_xlim(0, 4)
a.set_ylim(0, 32)
a.set_title("(a)", loc="left")

# idealised symmetric profile whose area-weighted mean is zero
lat = np.linspace(-80, 80, 161)
c = np.cos(np.radians(lat))
eq = np.exp(-((lat / 8) ** 2))
rest = -np.exp(-(((abs(lat) - 24) / 10) ** 2)) + 0.6 * np.exp(-(((abs(lat) - 56) / 14) ** 2))
A = -np.sum(rest * c) / np.sum(eq * c)
pe = A * eq + rest
print("equatorial amplitude", A)
b.axhline(0, color=INK, lw=0.8)
b.plot(lat, pe, color=BLUE, label="now")
b.plot(lat, pe * 1.07**3, "--", color=RED, label="3 K warmer")
b.set_xlabel("latitude (degrees)")
b.set_ylabel("$P-E$ (m per year)")
b.set_xticks([-60, -30, 0, 30, 60])
b.set_ylim(-1.6, 3.4)
b.legend(loc="upper left")
b.set_title("(b)", loc="left")
fig.tight_layout()
save(fig)
