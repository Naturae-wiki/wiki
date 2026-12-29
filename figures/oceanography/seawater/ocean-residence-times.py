import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

d = [("chloride", 1e8), ("sodium", 6.8e7), ("magnesium", 1.3e7), ("potassium", 1.2e7),
     ("sulfate", 1.1e7), ("calcium", 1e6), ("carbonate", 1.1e5), ("silicon", 2e4),
     ("water", 4100), ("manganese", 1300), ("aluminium", 600), ("iron", 200)]
fig, ax = plt.subplots(figsize=(6.6, 4.2))
for i, (n, t) in enumerate(d[::-1]):
    c = BLUE if t >= 1e6 else (GREEN if n == "water" else (RED if t < 2000 else OCHRE))
    ax.plot([10, t], [i, i], color=c, lw=1.5)
    ax.plot([t], [i], "o", color=c, ms=7)
ax.axvline(1000, color=INK, lw=1, ls="--")
ax.set_xscale("log")
ax.set_xlim(10, 1e9)
ax.set_yticks(range(len(d)), [n for n, _ in d[::-1]])
ax.set_xlabel("residence time (years)")
save(fig)
