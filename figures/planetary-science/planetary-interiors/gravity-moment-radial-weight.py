"""Radial weight r^(n+2) with which a spherical shell of given density enters the mass (n = 0) and the
zonal moments J2, J4 and J6, normalised to 1 at the surface. Higher moments sample only the outer layers.
Used by planetary-science/planetary-interiors/planetary-gravity-fields."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

plt.rcParams["svg.fonttype"] = "none"  # real text keeps the file small
x = np.linspace(0, 1, 41)
fig, ax = plt.subplots(figsize=(6.0, 3.6))
styles = [(0, "mass, n = 0", INK, "-"), (2, "J2", RED, "--"), (4, "J4", BLUE, "-."), (6, "J6", GREEN, ":")]
for n, lab, c, ls in styles:
    ax.plot(x, x ** (n + 2), color=c, ls=ls, lw=2, label=f"{lab}: weight (r/a) to the power {n + 2}")
ax.legend(loc="upper left", fontsize=11, frameon=False)
ax.set_xlabel("radius / equatorial radius")
ax.set_ylabel("relative weight of a shell")
ax.set_xlim(0, 1.02); ax.set_ylim(0, 1.05)
save(fig)
