"""QPSK, 16-PSK and 16-QAM constellations drawn with the same mean symbol energy."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

gray = {-3: "00", -1: "01", 1: "11", 3: "10"}
qpsk = np.exp(1j * np.pi * (np.arange(4) / 2 + 0.25))
psk = np.exp(2j * np.pi * np.arange(16) / 16)
qam = np.array([a + 1j * b for a in gray for b in gray]) / np.sqrt(10)
fig, ax = plt.subplots(1, 3, figsize=(10, 4.1), sharey=True)
c = np.exp(2j * np.pi * np.linspace(0, 1, 37))
for a, p, name in zip(ax, (qpsk, psk, qam), ("QPSK", "16-PSK", "16-QAM")):
    d = min(abs(u - v) for u in p for v in p if u != v)
    print(name, "Es", np.mean(abs(p) ** 2), "dmin", d, "peak/mean", max(abs(p) ** 2))
    a.axhline(0, color=INK, lw=0.5)
    a.axvline(0, color=INK, lw=0.5)
    a.plot(c.real, c.imag, "--", color=INK, lw=0.8)
    a.plot(p.real, p.imag, "o", color=BLUE, ms=6)
    a.set(aspect="equal", xlim=(-1.45, 1.45), ylim=(-1.45, 1.45), xticks=[-1, 0, 1], yticks=[-1, 0, 1],
          xlabel=r"$I/\sqrt{E_s}$")
    a.set_title(rf"{name}, {d:.2f}")
ax[0].set_ylabel(r"$Q/\sqrt{E_s}$")
for z, b in zip(qpsk, ("11", "01", "00", "10")):
    ax[0].text(z.real * 1.35, z.imag * 1.35, b, ha="center", va="center")
for i, u in gray.items():
    for q, v in gray.items():
        ax[2].text(i / 10**.5, q / 10**.5 + 0.09, u + v, ha="center", va="bottom", fontsize=8,
                   bbox=dict(fc="white", ec="none", pad=0.6))
for a, u, v in ((ax[0], qpsk[2], qpsk[3]), (ax[1], psk[0], psk[1]), (ax[2], (1 - 3j) / 10**.5, (3 - 3j) / 10**.5)):
    a.plot([u.real, v.real], [u.imag, v.imag], color=RED, lw=2.5)
fig.tight_layout()
save(fig)
