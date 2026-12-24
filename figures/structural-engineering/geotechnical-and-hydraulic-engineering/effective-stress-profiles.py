import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

GW, GSAT = 9.81, 20.0
fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 4.4))
# Left: hydrostatic profile, moist sand 17 kN/m^3 to 3 m, then saturated
z = np.array([0, 3, 8.0])
s = np.array([0, 51, 51 + GSAT * 5])
u = np.array([0, 0, GW * 5])
a.plot(s, z, color=INK)
a.plot(u, z, "--", color=BLUE)
a.plot(s - u, z, color=RED, lw=3)
a.axhline(3, color=BLUE, lw=0.8, ls=":")
a.text(163, 2.85, "water table", color=BLUE, ha="right")
a.text(133, 6.3, "total σ", color=INK)
a.text(37, 6.3, "pore u", color=BLUE)
a.text(86, 7.0, "effective σ′", color=RED, ha="right")
a.set(xlim=(0, 165), ylim=(8, 0), xlabel="stress (kPa)", ylabel="depth (m)")
# Right: 2 m of saturated sand with upward flow, water level at the sand surface
zz = np.array([0, 2.0])
for i, ls, lab, y0 in ((0, "-", "i = 0", 1.35), (0.5, "--", "i = 0.5", 1.35), (1, "-.", "i = 1", 1.35)):
    k = GSAT - GW - i * GW
    b.plot(k * zz, zz, ls=ls, color=RED)
    b.text(k * y0 + 0.5, y0, lab, color=RED)
b.set(xlim=(0, 24), ylim=(2, 0), xlabel="effective stress (kPa)", ylabel="depth in sand (m)")
fig.tight_layout(w_pad=3)
save(fig)
