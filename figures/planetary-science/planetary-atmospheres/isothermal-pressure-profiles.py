"""Pressure, as a fraction of the reference-level pressure, against height for isothermal atmospheres
with the scale heights H = RT/(mu g) computed on the page for Venus, Earth, Mars and Jupiter.
Used by planetary-science/planetary-atmospheres/vertical-structure-of-planetary-atmospheres."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

plt.rcParams["svg.fonttype"] = "none"  # real text keeps the file small
R = 8.314
planets = [("Earth, H = 7.3 km", 250, 0.02896, 9.81, INK, "-"),
           ("Mars, H = 10.8 km", 210, 0.04322, 3.728, RED, "--"),
           ("Venus, H = 15.1 km", 700, 0.04322, 8.927, OCHRE, "-."),
           ("Jupiter, H = 20.5 km", 140, 0.002286, 24.80, BLUE, ":")]
z = np.linspace(0, 100, 21)  # km
fig, ax = plt.subplots(figsize=(6.0, 3.8))
for lab, T, mu, g, c, ls in planets:
    H = R * T / (mu * g) / 1000
    ax.plot(np.exp(-z / H), z, color=c, ls=ls, lw=2, label=lab)
ax.set_xscale("log")
ax.set_xlim(1e-6, 1.5)
ax.set_ylim(0, 100)
ax.set_xlabel("pressure / reference pressure")
ax.set_ylabel("height above reference level (km)")
ax.legend(loc="lower left", fontsize=11, frameon=False)
save(fig)
