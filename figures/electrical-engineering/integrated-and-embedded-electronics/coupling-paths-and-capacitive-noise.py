import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

# Left: couplings between two circuits with a shared return. Right: capacitive noise gain against frequency.
fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 4.4), gridspec_kw=dict(width_ratios=[1.35, 1]))


def ln(*p, c=INK, **k): a.plot(*zip(*p), color=c, lw=1.5, **k)


def res(x, y, vert=True, c=INK):
    w, h = (.3, .9) if vert else (.9, .3)
    a.add_patch(plt.Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec=c, lw=1.5, zorder=3))


# outer loop: source; inner loop: victim; the bottom conductor is the shared return
ln((1, 1), (1, 4.6), (9.4, 4.6), (9.4, 1), (1, 1)); ln((2.6, 1), (2.6, 2.9), (7.8, 2.9), (7.8, 1))
for x, y, s in ((1, 2.8, "$V_1$"), (2.6, 1.95, "$V_2$")):
    a.add_patch(plt.Circle((x, y), .42, fc="white", ec=INK, lw=1.5, zorder=3)); a.text(x, y, s, ha="center", va="center", zorder=4, fontsize=11)
res(9.4, 2.8); a.text(9.7, 2.8, "load", va="center", fontsize=10); res(7.8, 1.95); a.text(8.05, 1.95, "$R_L$", va="center")
a.text(7.95, 3.05, "$V_N$", color=RED)
ln((1, 1), (1, .6)); ln((.6, .6), (1.4, .6)); ln((.75, .48), (1.25, .48)); ln((.9, .36), (1.1, .36))
res(4.4, 1, False, GREEN); a.text(4.4, .45, "shared return $Z$", ha="center", va="center", color=GREEN, fontsize=10)
ln((6.4, 4.6), (6.4, 3.87), c=BLUE); ln((6.4, 3.63), (6.4, 2.9), c=BLUE); ln((6.05, 3.87), (6.75, 3.87), c=BLUE); ln((6.05, 3.63), (6.75, 3.63), c=BLUE)
a.text(6.95, 3.75, "$C_{12}$", va="center", color=BLUE)
ln((6.4, 2.9), (6.4, 2.07)); ln((6.4, 1.83), (6.4, 1)); ln((6.05, 2.07), (6.75, 2.07)); ln((6.05, 1.83), (6.75, 1.83)); a.text(5.9, 1.95, "$C_{2g}$", ha="right", va="center")
a.annotate("", xy=(4.2, 2.98), xytext=(4.2, 4.52), arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=1.4, ls=":")); a.text(4.4, 3.75, "$M$", va="center", color=RED)
a.text(5.2, 4.8, "source circuit", ha="center", fontsize=10); a.text(3.2, 3.05, "victim", ha="center", fontsize=10)
a.set(xlim=(.3, 10.6), ylim=(.1, 5.2)); a.set_aspect("equal"); a.axis("off")
f = np.logspace(5, 9.5, 34); w = 2j * np.pi * f
for R, st, c, n, p in ((1e3, "-", BLUE, "$R$ = 1 kΩ", (4e5, -34)), (50, "--", RED, "$R$ = 50 Ω", (2e7, -58))):
    b.semilogx(f, 20 * np.log10(abs(w * R * 1e-12 / (1 + w * R * 11e-12))), st, color=c, lw=2.1); b.text(*p, n, color=c)
b.axhline(20 * np.log10(1 / 11), ls=":", color=INK, lw=1.1); b.text(1.3e5, -19, "$C_{12}/(C_{12}+C_{2g})$", fontsize=10.5)
b.set(xlabel="frequency (Hz)", ylabel="$|V_N/V_1|$ (dB)", ylim=(-90, -10), yticks=[-80, -50, -20], xlim=(1e5, 3e9))
b.set_xticks([1e5, 1e7, 1e9]); b.minorticks_off()
fig.tight_layout(); save(fig)
