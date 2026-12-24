import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

# Balanced star source, 400 V line to line; load 20 ohm per phase, power factor 0.8 lagging
VP = 400 / np.sqrt(3)
IP = VP / 20
PHI = np.arccos(0.8)

fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.1), gridspec_kw=dict(width_ratios=[1, 1.35]))

pt = {k: np.array([np.cos(np.radians(d)), np.sin(np.radians(d))]) for k, d in dict(a=0, b=-120, c=120).items()}
for k, v in pt.items():
    arrow(a, (0, 0), v, INK)
    a.text(*(v * 1.2), f"$V_{k}$", ha="center", va="center", color=INK)
for p, q, off in (("a", "b", (0.2, -0.13)), ("b", "c", (-0.2, 0)), ("c", "a", (0.2, 0.13))):
    d = pt[p] - pt[q]
    a.annotate("", xy=pt[p], xytext=pt[q], arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.6, ls="--", shrinkA=0, shrinkB=0))
    m = pt[q] + d / 2
    a.text(m[0] + off[0], m[1] + off[1], f"$V_{{{p}{q}}}$", color=RED, ha="center", va="center")
a.set_xlim(-0.95, 1.4)
a.set_ylim(-1.25, 1.25)
bare(a)

t = np.linspace(0, 20, 121)
for d, ls, k, col in ((0, "-", "a", BLUE), (-120, "--", "b", BLUE), (120, ":", "c", BLUE)):
    th = 2 * np.pi * t / 20 + np.radians(d)
    b.plot(t, VP * IP * (np.cos(PHI) + np.cos(2 * th - PHI)) / 1e3, ls=ls, color=col, lw=1.6, label=f"phase {k}")
b.plot(t, np.full_like(t, 3 * VP * IP * np.cos(PHI) / 1e3), color=RED, lw=2.6, label="total")
b.axhline(0, color=INK, lw=0.8)
b.set(xlabel="time (ms)", ylabel="power (kW)", xlim=(0, 20), ylim=(-1, 8.6))
b.legend(ncol=4, loc="upper center", frameon=False, fontsize=9, handlelength=1.8, columnspacing=1.1)
fig.tight_layout()
save(fig)
