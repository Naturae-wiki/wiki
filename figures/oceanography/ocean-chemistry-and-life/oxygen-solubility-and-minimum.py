import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4), layout="constrained")
# solubility (umol/kg) computed once with gsw.O2sol_SP_pt (TEOS-10 toolbox)
T = [0, 5, 10, 15, 20, 25, 30]
SOL = {0: [457.0, 399.1, 352.8, 315.4, 284.6, 259.0, 237.2], 35: [347.9, 307.3, 274.6, 247.8, 225.5, 206.8, 190.7]}
for S, c in [(0, BLUE), (35, RED)]:
    a.plot(T, SOL[S], "o-", color=c, ms=4, label=f"salinity {S}")
a.set_xlim(0, 30)
a.set_ylim(150, 480)
a.set_xlabel("temperature (°C)")
a.set_ylabel("oxygen solubility (µmol/kg)")
a.legend()
z = np.linspace(0, 3000, 120)
b.axvspan(0, 61, color=OCHRE, alpha=0.2, lw=0)
for J, c, x in [(0, GREEN, "0"), (2.222, BLUE, "2.2"), (4.444, RED, "4.4")]:
    k = J * 300**2 / (1500 * (1 - 300 / 900))
    b.plot(150 + (70 - k) * np.exp(-z / 900) + k * np.exp(-z / 300), z, color=c, label=f"$J$ = {x}")
b.set_xlim(0, 240)
b.set_ylim(3000, 0)
b.set_xlabel("oxygen (µmol/kg)")
b.set_ylabel("depth below surface layer (m)")
b.legend(loc="lower right")
save(fig)
