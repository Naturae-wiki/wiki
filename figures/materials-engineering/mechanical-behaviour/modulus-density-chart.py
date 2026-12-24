import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

# Typical room-temperature values: density (Mg/m^3), Young's modulus (GPa), label offset in points
CLASSES = [
    ("Metals", BLUE, "o", [("magnesium", 1.74, 45, (-8, 0), "right"), ("aluminium", 2.70, 70, (9, -7), "left"),
                           ("titanium alloy", 4.43, 114, (7, -12), "left"), ("steel", 7.85, 210, (0, 8), "center"),
                           ("copper", 8.96, 120, (9, -4), "left"), ("tungsten", 19.3, 400, (0, -16), "center")]),
    ("Ceramics and glass", RED, "s", [("alumina", 3.95, 380, (8, -3), "left"), ("silicon carbide", 3.2, 410, (0, 8), "center"),
                                      ("soda-lime glass", 2.5, 70, (-8, -1), "right")]),
    ("Polymers", GREEN, "^", [("polyethylene", 0.95, 1.0, (8, -4), "left"), ("nylon", 1.14, 2.5, (-8, 0), "right"),
                              ("epoxy", 1.20, 3.0, (0, 8), "center")]),
    ("Composites", OCHRE, "D", [("carbon-epoxy", 1.56, 139.2, (0, 8), "center"), ("glass-epoxy", 2.01, 44.4, (8, -7), "left"),
                                ("wood", 0.60, 12, (9, -7), "left")]),
]
fig, ax = plt.subplots(figsize=(7.4, 5.2))
rho = np.array([0.4, 30])
for c, name in ((26, "26"), (2.2, "2.2")):  # E/rho in MJ/kg, equal to GPa per Mg/m^3
    ax.plot(rho, c * rho, color=INK, lw=0.9, ls="--", zorder=1)
ax.text(0.43, 13.2, r"$E/\rho = 26$ MJ/kg", fontsize=9, rotation=22.5, rotation_mode="anchor")
ax.text(5.2, 13.5, r"$E/\rho = 2.2$ MJ/kg", fontsize=9, rotation=22.5, rotation_mode="anchor")
for name, col, mk, pts in CLASSES:
    ax.scatter([p[1] for p in pts], [p[2] for p in pts], color=col, marker=mk, s=42, label=name, zorder=3)
    for lab, x, y, off, ha in pts:
        ax.annotate(lab, (x, y), xytext=off, textcoords="offset points", ha=ha, fontsize=9, color=col)
ax.set(xscale="log", yscale="log", xlim=(0.4, 30), ylim=(0.5, 1000),
       xlabel=r"density $\rho$ (Mg/m$^3$)", ylabel=r"Young's modulus $E$ (GPa)")
ax.set_xticks([0.5, 1, 2, 5, 10, 20], ["0.5", "1", "2", "5", "10", "20"])
ax.set_yticks([1, 10, 100, 1000], ["1", "10", "100", "1000"])
ax.minorticks_off()
ax.legend(loc="lower right", fontsize=9, frameon=False)
save(fig)
