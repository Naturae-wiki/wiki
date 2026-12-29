"""Flattening f against the rotational parameter m = omega^2 a^3 / GM for the two limiting
first-order models: a uniform fluid body (f = 5m/4) and a body with all its mass at the centre
(f = m/2). Earth is placed at its computed m with its measured flattening (22 km of 6378 km).
Used by planetary-science/planetary-interiors/hydrostatic-shape-of-rotating-planets."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

plt.rcParams["svg.fonttype"] = "none"  # real text keeps the file small
m = np.array([1e-3, 0.12])
fig, ax = plt.subplots(figsize=(6.0, 3.8))
ax.plot(m, 1.25 * m, color=RED, lw=2)
ax.plot(m, 0.5 * m, color=BLUE, lw=2, ls="--")
ax.text(0.0013, 0.04, "uniform density, f = 5m/4", color=RED, fontsize=11, ha="left")
ax.text(0.012, 0.0028, "point mass at centre, f = m/2", color=BLUE, fontsize=11, ha="left")
PLANETS = {"Earth": (0.003457, 22 / 6378)}
for name, (mm, ff) in PLANETS.items():
    ax.plot(mm, ff, "o", color=INK, ms=7)
    ax.text(mm * 0.87, ff * 1.0, f"{name}", ha="right", fontsize=11, va="center")
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlim(1e-3, 0.15); ax.set_ylim(4e-4, 0.2)
ax.set_xlabel("rotational parameter m")
ax.set_ylabel("flattening f")
save(fig)
