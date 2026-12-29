import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

H = 3260
z = H * (1 - np.geomspace(1, 0.0018, 120))
fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.7), sharey=True)
for acc, c in ((0.025, BLUE), (0.22, RED)):
    a.plot(H / acc * np.log(H / (H - z)) / 1000, z, color=c)
    b.plot(1000 * acc * (1 - z / H), z, color=c)
a.text(330, 2650, "0.025 m/yr", color=BLUE); a.text(110, 3480, "0.22 m/yr", color=RED)
b.text(4.5, 1500, "0.025 m/yr", color=BLUE, ha="right"); b.text(110, 2350, "0.22 m/yr", color=RED, ha="left")
for q in (a, b): q.axhline(H, color=INK, lw=0.8, ls="--")
a.set_ylim(3600, 0); a.set_xlim(0, 850); a.set_ylabel("depth (m)"); a.set_xlabel("age (thousand years)")
b.set_xscale("log"); b.set_xlim(0.04, 2000); b.set_xlabel("annual layer (mm)")
b.text(500, 3480, "bed", color=INK)
a.text(0.92, 0.93, "(a)", transform=a.transAxes); b.text(0.03, 0.93, "(b)", transform=b.transAxes)
fig.tight_layout()
save(fig)
