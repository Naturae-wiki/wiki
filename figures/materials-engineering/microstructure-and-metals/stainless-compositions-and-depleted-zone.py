import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 4.6))
# Typical chromium and nickel contents (wt %) of common grades.
for m, c, g, x, y in [("o", RED, "304", 18, 8.5), ("o", RED, "316", 17, 11), ("s", BLUE, "430", 17, 0), ("^", INK, "420", 13, 0),
                      ("D", GREEN, "2205", 22, 5.5), ("D", GREEN, "2507", 25, 7), ("P", "#B07A2A", "17-4 PH", 16, 4)]:
    a.plot(x, y, m, color=c, ms=9, clip_on=False, zorder=3)
    a.text(x + 0.5, y + 0.3, g, color=c)
for x, y, c, name in [(19.3, 9.8, RED, "austenitic"), (19.8, 0.3, BLUE, "ferritic"), (13.3, 1.2, INK, "martensitic"), (23, 4.6, GREEN, "duplex")]:
    a.text(x, y, name, color=c)
a.axvline(10.5, color=INK, lw=1, ls=":")
a.text(10.3, 9.2, "10.5 %", ha="right")
a.set(xlim=(0, 28), ylim=(0, 12.5), xlabel="chromium (wt %)", ylabel="nickel (wt %)", xticks=[0, 5, 10, 15, 20, 25], yticks=[0, 4, 8, 12])

b.plot([-2, -0.5, -0.5, 0.5, 0.5, 2], [18, 18, 8, 8, 18, 18], color=INK)
b.axhline(10.5, color=RED, lw=1.2, ls="--")
b.text(-1.95, 10.8, "10.5 %", color=RED)
b.axvline(0, ymin=0.4, color=BLUE, lw=2.5, ls=":")
b.text(0.06, 19.3, "grain boundary", color=BLUE)
b.annotate("", (0.5, 7.0), (-0.5, 7.0), arrowprops=dict(arrowstyle="<->", color=INK, shrinkA=0, shrinkB=0))
b.text(0, 5.2, "2w = 1 µm", ha="center")
b.set(xlim=(-2, 2), ylim=(0, 21), xlabel="distance (µm)", ylabel="chromium (wt %)", xticks=[-2, 0, 2], yticks=[0, 10, 20])
fig.tight_layout()
save(fig)
