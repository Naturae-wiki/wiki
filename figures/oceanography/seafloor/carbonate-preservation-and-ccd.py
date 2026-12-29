import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

Fc, Fn, zl, zc = 9.0, 1.0, 3.5, 4.5
z = np.concatenate([[2.5], np.linspace(zl, zc, 120), [5.5]])
D = np.clip(Fc * (z - zl) / (zc - zl), 0, Fc)
X = (Fc - D) / (Fc - D + Fn)

fig, (a, b) = plt.subplots(1, 2, figsize=(8.2, 3.7), gridspec_kw={"width_ratios": [1.1, 1]})
a.plot(100 * X, z, color=BLUE, lw=2)
a.plot(100 * (1 - D / Fc), z, color=OCHRE, lw=1.4, ls="--")
for y, s in ((zl, "lysocline"), (zc, "CCD")):
    a.axhline(y, color=INK, lw=0.8, ls=":")
    a.text(4, y + 0.05, s, va="top")
a.text(74, 4.4, "content", color=BLUE, ha="left", va="bottom", fontsize=9)
a.text(47, 3.92, "preserved", color=OCHRE, ha="right", va="bottom", fontsize=9)
a.set_xlim(0, 105)
a.set_ylim(5.5, 2.5)
a.set_xlabel("carbonate (%)")
a.set_ylabel("depth (km)")

names = ["Pacific", "equatorial\nPacific", "Indian", "Atlantic"]
lo = [4.2, 5.0, 4.3, 5.0]
hi = [4.5, 5.0, 4.3, 5.0]
for i, (l, h) in enumerate(zip(lo, hi)):
    if h > l:
        b.plot([i, i], [l, h], color=RED, lw=7, solid_capstyle="butt")
    else:
        b.plot([i - 0.2, i + 0.2], [l, l], color=RED, lw=4, solid_capstyle="butt")
b.set_xticks(range(4), names, fontsize=9)
b.set_xlim(-0.5, 3.5)
b.set_ylim(5.5, 3.5)
b.set_ylabel("CCD (km)")
fig.tight_layout()
save(fig)
