import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

Q = np.array([10.0, 60.0, 300.0])        # m³/s
d = np.array([300.0, 60.0, 5.0])         # days
rows = [("time", d), ("water", Q * d), ("sediment", Q**2.2 * d)]
fig, ax = plt.subplots(figsize=(6.2, 2.9))
for y, (name, w) in zip((2, 1, 0), rows):
    s = 100 * w / w.sum()
    left = 0
    for x, c in zip(s, (GREEN, BLUE, RED)):
        ax.barh(y, x, left=left, color=c, height=0.6)
        if x > 5:
            ax.text(left + x / 2, y, f"{x:.0f}%", color="white", ha="center", va="center")
        left += x
ax.set_yticks((2, 1, 0), [r[0] for r in rows])
for x, c, q in ((0, GREEN, 10), (35, BLUE, 60), (70, RED, 300)):
    ax.text(x, 2.5, f"{q} m³/s", color=c)
ax.set_xlabel("share of the yearly total (%)")
ax.set_xlim(0, 100)
ax.set_ylim(-0.5, 2.9)
save(fig)
