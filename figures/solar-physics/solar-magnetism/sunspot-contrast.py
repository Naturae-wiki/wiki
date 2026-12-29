"""Brightness of an umbra at 3800 K relative to a photosphere at 5800 K, both taken as black bodies, against
wavelength (ratio of Planck functions), with the ratio for all wavelengths together. Used by sunspots.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

C2 = 1.438777e-2                                   # hc/k in m K
planck = lambda nm, T: 1 / np.expm1(C2 / (nm * 1e-9 * T))
ratio = lambda nm: planck(nm, 3800) / planck(nm, 5800)

plt.rcParams.update({"font.size": 12, "xtick.labelsize": 12, "ytick.labelsize": 12})
fig, ax = plt.subplots(figsize=(6.6, 3.7))
x = np.linspace(300, 2000, 50)
ax.plot(x, ratio(x), color=BLUE)
total = (3800 / 5800) ** 4
ax.plot([300, 2000], [total, total], "--", color=RED, lw=1.5)
ax.text(1990, total - 0.012, "all wavelengths: 0.18", color=RED, ha="right", va="top")
for nm, dx in ((500, 45), (1600, 45)):
    ax.plot(nm, ratio(nm), "o", color=INK)
    ax.text(nm + dx, ratio(nm) - 0.03, f"{nm} nm: {ratio(nm):.2f}", va="center")
ax.set(xlabel="wavelength (nm)", ylabel="umbra / photosphere", xlim=(280, 2020), ylim=(0, 0.5),
       xticks=[500, 1000, 1500, 2000], yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5])
save(fig)
