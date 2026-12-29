"""Two solutions of a photometric redshift. Left: two idealised templates, an old galaxy at z = 0.35 with
the 400 nm break and a young one at z = 3.42 with the Lyman breaks, over four flat-topped bands.
Right: likelihood against redshift from the three red bands and from all four. Same model as the code on
the page extragalactic-astronomy/galaxy-evolution-and-surveys/photometric-redshifts, which uses it."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

BANDS = {"u": (320, 400), "g": (400, 550), "r": (550, 700), "i": (700, 820)}


def old(x):
    return np.where(x < 400, 0.5, 1.0)


def young(x):
    return np.where(x < 91.2, 0.0, np.where(x < 121.6, 0.5, 1.0))


def likelihood(names, z):
    seen = lambda t, s: np.array([t(np.linspace(*BANDS[b], 600) / (1 + s)).mean() for b in names])
    data, best = seen(old, 0.35), []
    for s in z:
        fits = []
        for t in (old, young):
            m = seen(t, s)
            a = data @ m / (m @ m)
            fits.append(np.exp(-(((data - a * m) / 0.08) ** 2).sum() / 2))
        best.append(max(fits))
    return np.array(best)


fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.9))
for k, (name, (lo, hi)) in enumerate(BANDS.items()):
    a.axvspan(lo, hi, color=INK, alpha=0.05 if k % 2 else 0.13, lw=0)
    a.text((lo + hi) / 2, 1.27, name, ha="center", fontsize=12)
a.plot([320, 540, 540, 820], [0.5, 0.5, 1, 1], color=RED)
a.plot([320, 91.2 * 4.42, 91.2 * 4.42, 121.6 * 4.42, 121.6 * 4.42, 820], [0, 0, 0.47, 0.47, 0.97, 0.97], color=BLUE, ls="--")
a.text(575, 0.72, "old, z = 0.35\n(solid)", color=RED, fontsize=11)
a.text(575, 0.26, "young, z = 3.42\n(dashed)", color=BLUE, fontsize=11)
a.set_xlim(320, 820)
a.set_ylim(-0.03, 1.38)
a.set_xticks([400, 600, 800])
a.set_yticks([0, 0.5, 1])
a.set_xlabel("wavelength (nm)")
a.set_ylabel("flux")
z = np.arange(0, 4.501, 0.075) + 0.05
b.plot(z, likelihood("ugri", z), color=RED, lw=3)
b.plot(z, likelihood("gri", z), color=INK, ls="--", lw=1.4)
b.set_xlabel("redshift z")
b.set_ylabel("likelihood")
b.set_xticks([0, 1, 2, 3, 4])
b.set_yticks([0, 1])
b.set_ylim(0, 1.15)
b.text(0.85, 0.84, "with u\n(solid)", color=RED, fontsize=11)
b.text(2.85, 0.60, "g, r, i only\n(dashed)", color=INK, fontsize=11, ha="right")
fig.tight_layout(w_pad=2)
save(fig)
