"""Cavity power against cooling luminosity for galaxy groups, page
extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/agn-feedback.

Points: sum over the cavities of each group of 4pV / t_buoy, computed here from pV, the
buoyancy ages and the cooling luminosities in Table A1 of Eckert et al. (2021), Universe 7, 142
(CC BY 4.0). Dashed: power equal to cooling. Solid: the power law fitted in that review
to a larger sample, log P43 = 0.41 + 0.70 log L43.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

# name: (L_cool in 1e42 erg/s, [(pV in 1e56 erg, t_buoy in Myr), ...])
G = {
    "HCG 62": (1.8, [(2.9, 15), (2.1, 16)]),
    "NGC 193": (0.11, [(22.7, 20.4)]),
    "NGC 507": (1.37, [(308, 229), (90, 17.4)]),
    "NGC 1550": (2.79, [(6.70, 27.9), (2.00, 52.6)]),
    "NGC 4261": (0.11, [(31.02, 36.6), (32.78, 31.8)]),
    "NGC 4636": (0.18, [(0.28, 20.2), (0.47, 17.0), (0.88, 31.2), (0.38, 21.5)]),
    "NGC 5044": (4.72, [(2.17, 14.4), (0.62, 16.4)]),
    "NGC 5846": (0.27, [(0.35, 1.2), (0.35, 1.4)]),
    "NGC 6269": (0.78, [(22.4, 14.3), (27.2, 17.1)]),
    "NGC 6338": (4.56, [(20.38, 5.6), (10.20, 14.7), (12.98, 33.5)]),
    "VII Zw 700": (0.54, [(0.24, 41.7), (0.43, 29.3)]),
    "A 1991": (60.4, [(496, 28), (535, 29)]),
    "NGC 1600": (0.12, [(0.15, 1.6), (0.11, 2.1)]),
    "NGC 3608": (0.008, [(0.04, 15.9), (0.02, 14.8)]),
}
MYR = 3.156e13
fig, ax = plt.subplots(figsize=(6.2, 4.6))
x = np.array([1e32, 1e38])
ax.plot(x, x, "--", color=INK, lw=1.3)
ax.plot(x, 1e36 * 10**0.41 * (x / 1e36)**0.70, color=RED, lw=1.8)
above = 0
for name, (L, cav) in G.items():
    P = sum(4 * pv * 1e56 / (t * MYR) for pv, t in cav) * 1e-7
    L = L * 1e35
    above += P > L
    print(f"{name:11s} L={L:.2e} W  P={P:.2e} W  P/L={P / L:.2f}")
    hl = name == "HCG 62"
    ax.plot(L, P, "s" if hl else "o", color=BLUE, ms=9 if hl else 6, mfc=BLUE if hl else "white", mew=1.5)
    lab = {"HCG 62": (0, 22, "center"), "A 1991": (0, 9, "right"), "NGC 5044": (9, -9, "left"),
           "NGC 4261": (0, 9, "right"), "NGC 3608": (4, -20, "right")}
    if name in lab:
        dx, dy, ha = lab[name]
        ax.annotate(name, (L, P), (dx, dy), textcoords="offset points", fontsize=11, ha=ha)
print(above, "of", len(G), "above equality")
ax.text(1.3e32, 9e34, "fit of the review", color=RED, fontsize=11)
ax.text(4e36, 1e36, "power = cooling", fontsize=11)
ax.set(xscale="log", yscale="log", xlim=(1e32, 3e37), ylim=(1e32, 3e38),
       xlabel="cooling luminosity (W)", ylabel="cavity power, 4pV / age (W)")
ax.set_xticks([1e32, 1e34, 1e36])
ax.set_yticks([1e32, 1e34, 1e36, 1e38])
ax.minorticks_off()
save(fig)
