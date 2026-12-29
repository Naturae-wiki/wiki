import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

def Q(phi, dec):
    h = np.arccos(np.clip(-np.tan(phi) * np.tan(dec), -1, 1))
    return 1361 / np.pi * (h * np.sin(phi) * np.sin(dec) + np.cos(phi) * np.cos(dec) * np.sin(h))


dec = np.radians(-23.44) * np.cos(2 * np.pi * (np.arange(365) + 10.5) / 365)
e = np.cumsum([0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31])
fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 3.5))
for lat, c, m in ((75, BLUE, "o"), (60, OCHRE, "s")):
    y = [Q(np.radians(lat), dec[e[i]:e[i + 1]]).mean() for i in range(12)]
    a.plot(range(1, 13), y, m + "-", color=c, ms=4)
a.text(6.0, 535, "75° N", color=BLUE, ha="center"); a.text(2.3, 260, "60° N", color=OCHRE, ha="right")
a.set_xticks(range(1, 13), list("JFMAMJJASOND")); a.set_ylim(0, 590)
a.set_ylabel("sunlight (W/m²)")
rows = [("Arctic\nsea ice", 3.74, 14.22, BLUE), ("Antarctic\nsea ice", 3, 18, GREEN), ("N. Hem.\nsnow", 2, 45, INK)]
for i, (n, lo, hi, c) in enumerate(rows):
    b.barh(i, hi - lo, left=lo, height=0.42, color=c, alpha=0.6)
    b.text(hi + 0.8, i, f"{lo:.2g}–{hi:.3g}", va="center", color=c)
b.set_yticks(range(3), [r[0] for r in rows]); b.set_xlim(0, 58); b.set_ylim(-0.5, 2.8)
b.set_xlabel("extent (million km²)")
for q, s in ((a, "(a)"), (b, "(b)")): q.text(0.03, 0.93, s, transform=q.transAxes)
fig.tight_layout()
save(fig)
