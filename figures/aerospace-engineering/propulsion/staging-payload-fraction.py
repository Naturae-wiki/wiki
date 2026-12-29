import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

def payload(dv, c, eps):
    """Payload ratio of one stage."""
    return (np.exp(-dv / c) - eps) / (1 - eps)


fig, (a, b) = plt.subplots(1, 2, figsize=(9.5, 4.3))
c, eps = 3.5, 0.10
for n, col, ls, top in ((1, RED, "-", 8.0), (2, BLUE, "--", 13), (3, GREEN, "-.", 13)):
    dv = top - (top - 2) * np.linspace(1, 0, 26) ** 2
    a.semilogy(dv, 100 * payload(dv / n, c, eps) ** n, color=col, ls=ls, label=f"{n} stage" + "s" * (n > 1))
dv = np.linspace(2, 13, 12)
a.semilogy(dv, 100 * np.exp(-dv / (c * (1 - eps))), color=INK, ls=":", label="many stages")
a.axvline(9.4, color=INK, lw=0.8)
a.text(9.55, 42, "orbit\n9.4", va="center")
a.set_ylim(0.3, 70)
a.set_yticks([1, 10], ["1", "10"])
a.minorticks_off()
a.set_xlabel("total $\\Delta v$ (km/s)")
a.set_ylabel("payload (%)")
a.legend(loc="lower left", frameon=False)

x = np.linspace(1.4, 7.4, 41)
for c1, e1, c2, e2, col, ls, lab in ((3.5, .10, 3.5, .10, BLUE, "--", "equal\nstages"),
                                     (3.0, .07, 4.4, .10, RED, "-", "better\nupper stage")):
    y = 100 * payload(x, c1, e1) * payload(9.4 - x, c2, e2)
    ok = (payload(x, c1, e1) > 0) & (payload(9.4 - x, c2, e2) > 0)
    b.plot(x[ok], y[ok], color=col, ls=ls)
    i = np.argmax(np.where(ok, y, 0))
    b.plot(x[i], y[i], "o", color=col)
    b.text(x[i], y[i] + 0.12, f"{x[i]:.1f}", ha="center", color=col)
b.text(3.1, 1.6, "equal\nstages", color=BLUE)
b.text(5.6, 3.55, "better\nupper stage", color=RED)
b.set_ylim(0, 5.4)
b.set_xlabel("first stage $\\Delta v$ (km/s)")
fig.tight_layout()
save(fig)
