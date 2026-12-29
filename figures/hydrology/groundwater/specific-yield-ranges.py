import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

data = [("clay", 0, 2, 5), ("sandy clay", 3, 7, 12), ("silt", 3, 8, 19), ("fine sand", 10, 21, 28),
        ("medium sand", 15, 26, 32), ("coarse sand", 20, 27, 35), ("gravelly sand", 20, 25, 35),
        ("fine gravel", 21, 25, 35), ("medium gravel", 13, 23, 26), ("coarse gravel", 12, 22, 26)]
fig, ax = plt.subplots(figsize=(6, 3.9))
for i, (name, lo, av, hi) in enumerate(data):
    ax.barh(i, hi - lo, left=lo, height=0.55, color=BLUE, alpha=0.4)
    ax.plot(av, i, "o", color=RED, ms=6)
ax.set_yticks(range(len(data)), [d[0] for d in data])
ax.invert_yaxis()
ax.set_xlim(0, 40)
ax.set_xlabel("specific yield (%)")
save(fig)
