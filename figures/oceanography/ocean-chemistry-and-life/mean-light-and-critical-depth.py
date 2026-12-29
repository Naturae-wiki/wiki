"""Mean light in a mixed layer relative to the compensation light (Sverdrup)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

K = 0.10


def m(r, z):
    return r / (K * z) * (1 - np.exp(-K * z))


z = np.linspace(8, 180, 120)
fig, ax = plt.subplots(figsize=(6.4, 3.8), layout="constrained")
for r, c in ((5, BLUE), (12, GREEN)):
    ax.plot(z, m(r, z), color=c)
ax.axhline(1, ls="--", color=INK, lw=1)
for zc, c in ((49.7, BLUE), (120, GREEN)):
    ax.plot([zc, zc], [0, 1], ":", color=c)
for r, zz, c in ((5, 150, BLUE), (12, 150, GREEN), (12, 50, GREEN)):
    ax.plot(zz, m(r, zz), "o", color=c)
ax.text(56, 2.5, "spring light", color=GREEN)
ax.text(3, 1.12, "winter\nlight", color=BLUE)
ax.text(178, 1.12, "growth", ha="right")
ax.text(51, 0.12, "50 m", color=BLUE)
ax.text(121.5, 0.12, "120 m", color=GREEN)
ax.set_xlabel("mixed-layer depth (m)")
ax.set_ylabel("mean light / compensation light")
ax.set_ylim(0, 6)
ax.set_xlim(0, 180)
save(fig)
