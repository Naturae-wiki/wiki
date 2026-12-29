"""Fringes of a modelled Gaussian subsidence bowl seen by a C-band radar (illustrative, not measured)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

lam, inc = 0.056, np.radians(35)
u0, w = 0.10, 1.2                                    # m of subsidence, km
los = lambda r: u0 * np.exp(-(r / w) ** 2) * np.cos(inc)  # increase in range
fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.4), gridspec_kw=dict(width_ratios=[1, 1.25]))
a.add_patch(plt.Rectangle((-3, -3), 6, 6, color="black", lw=0)); a.set_aspect("equal"); a.set_xlim(-3, 3); a.set_ylim(-3, 3)
N = 6                                                # grey steps per cycle of phase
for n in range(1, int(N * los(0) / (lam / 2)) + 1):
    r = w * np.sqrt(np.log(los(0) / (n * lam / 2 / N)))  # radius where the range change is n/N fringes
    a.add_patch(plt.Circle((0, 0), r, color=str((n % N) / (N - 1)), lw=0))
a.plot([-3, 3], [0, 0], color=RED, lw=1.6, ls="--")
a.set_xticks([-3, 0, 3]); a.set_yticks([-3, 0, 3]); a.set_xlabel("km"); a.set_ylabel("km")
a.set_title("Phase (black 0, white 2π)")
x = np.linspace(-3, 3, 41)
b.plot(x, 100 * los(np.abs(x)), color=INK, lw=2.4)
for n in (1, 2):
    b.axhline(100 * n * lam / 2, color=BLUE, lw=1.2, ls="--")
    b.text(3.0, 100 * n * lam / 2 + 0.15, f"{n} fringe" + ("s" if n > 1 else ""), color=BLUE, ha="right")
b.set_xticks([-3, 0, 3]); b.set_yticks([0, 2.8, 5.6, 8.2]); b.set_xlim(-3, 3); b.set_ylim(0, 9)
b.set_xlabel("km"); b.set_ylabel("cm")
b.set_title("Range change")
fig.tight_layout()
save(fig)
