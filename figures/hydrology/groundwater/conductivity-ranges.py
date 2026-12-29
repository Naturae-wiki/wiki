import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# columns of the table after Bear (1972): decades of K in cm/s, first and last; exponents for m/s are lower by 2
data = [("well sorted gravel", 2, 1, BLUE), ("sand, sand and gravel", 0, -2, BLUE),
        ("very fine sand, silt, loess", -3, -6, BLUE), ("peat", -2, -3, GREEN),
        ("layered clay", -4, -6, GREEN), ("unweathered clay", -7, -10, GREEN),
        ("highly fractured rock", 2, -1, OCHRE), ("sandstone (fresh)", -5, -6, OCHRE),
        ("limestone, dolomite (fresh)", -7, -8, OCHRE), ("granite (fresh)", -9, -10, OCHRE)]
fig, ax = plt.subplots(figsize=(6.4, 4))
for i, (name, hi, lo, c) in enumerate(data):
    a, b = lo - 2 - 0.5, hi - 2 + 0.5
    ax.barh(i, b - a, left=a, height=0.55, color=c, alpha=0.75)
ax.set_yticks(range(len(data)), [d[0] for d in data])
ax.invert_yaxis()
t = np.arange(-12, 1, 2)
ax.set_xticks(t, [f"$10^{{{v}}}$" for v in t])
ax.set_xlim(-12.7, 0.7)
ax.set_xlabel("hydraulic conductivity $K$ (m/s)")
save(fig)
