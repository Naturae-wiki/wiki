import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

cw = 1025 * 3990
rows = [("land, yearly cycle", 2e6 * np.sqrt(1e-6 * 3.156e7 / np.pi), GREEN),
        ("atmosphere", 1e5 / 9.81 * 1004, OCHRE),
        ("upper 50 m of ocean", 0.71 * 50 * cw, BLUE),
        ("whole ocean", 1.338e18 * cw / 5.1e14, BLUE)]
def lab(s):
    d = s / 86400
    return f"{d:.0f} days" if d < 365 else (f"{d / 365.25:.1f} years" if d < 3650 else f"{d / 365.25:.0f} years")
fig, ax = plt.subplots(figsize=(7, 3), layout="constrained")
for i, (n, C, c) in enumerate(rows):
    ax.barh(i, C, color=c, height=0.55, left=0)
    ax.text(C * 1.25, i, lab(C / 3.75), va="center")
ax.set_yticks(range(4), [r[0] for r in rows])
ax.set_xscale("log")
ax.set_xlim(1e6, 3e11)
ax.set_xlabel(r"heat capacity per unit area (J m$^{-2}$ K$^{-1}$)")
save(fig)
