import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# ion, meq/L, limiting equivalent conductance (µS/cm per meq/L)
ions = [("Ca$^{2+}$", 2.0, 59.50), ("Mg$^{2+}$", 0.8, 53.06), ("Na$^+$", 0.7, 50.11),
        ("HCO$_3^-$", 2.6, 44.5), ("SO$_4^{2-}$", 0.5, 80.0), ("Cl$^-$", 0.4, 76.35)]
v = [c * lam for _, c, lam in ions]
fig, ax = plt.subplots(figsize=(6, 3.4))
y = np.arange(6)[::-1]
ax.barh(y, v, color=[RED] * 3 + [BLUE] * 3, height=0.65)
for yy, x in zip(y, v):
    ax.text(x + 2, yy, f"{x:.0f}", va="center")
ax.set_yticks(y, [i[0] for i in ions])
ax.text(105, 3.75, "cations", color=RED)
ax.text(105, 0.6, "anions", color=BLUE)
ax.set_xlabel("contribution to conductance (µS/cm)")
ax.set_xlim(0, 135)
save(fig)
