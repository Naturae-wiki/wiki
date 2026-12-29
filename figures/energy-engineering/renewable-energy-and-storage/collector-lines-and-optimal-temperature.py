import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

SB, TA = 5.670e-8, 300.0


def total(T, c, g=900.0, al=0.95, ep=0.9):
    rec = al - ep * SB * (T**4 - TA**4) / (c * g)
    return rec, rec * (1 - TA / T)


if __name__ == "__main__":
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.6, 4.2))
    x = np.array([0, 0.25])
    for e0, u, col, ls, name, p in ((0.76, 3.8, INK, "-", "flat plate", (0.105, 0.38)), (0.65, 1.2, BLUE, "--", "evacuated", (0.10, 0.57)),
                                    (0.90, 15, RED, "-.", "no cover", (0.06, 0.18))):
        xx = np.array([0, min(0.2, e0 / u)])
        a1.plot(xx, e0 - u * xx, color=col, ls=ls)
        a1.text(*p, name, color=col, fontsize=10, ha="left")
    a1.plot(0.05, 0.57, "o", color=INK, ms=6)
    a1.set(xlim=(0, 0.2), ylim=(0, 1), xticks=[0, 0.1, 0.2], yticks=[0, 0.5, 1],
           xlabel=r"$(T_m - T_a)/G$  (K m²/W)", ylabel="efficiency", title="Flat collectors")
    T = np.arange(300, 1901, 5.0)
    for c, col, ls, dy in ((50, BLUE, "--", -0.08), (500, INK, "-", -0.08), (2000, RED, "-.", -0.08)):
        r, e = total(T, c)
        k = int(e.argmax())
        print(c, T[k], e[k], r[k], T[r > 0].max())
        s = e >= 0
        tt, ee = np.append(T[s][::12], T[s][-1]), np.append(e[s][::12], e[s][-1])
        a2.plot(tt, ee, color=col, ls=ls)
        a2.plot(T[k], e[k], "o", color=col, ms=5)
        a2.text(T[k], e[k] + dy, f"C = {c}", color=col, ha="center", fontsize=10)
    a2.plot(T[::10], 1 - TA / T[::10], color=INK, lw=0.9, ls=":")
    a2.text(1300, 0.80, "Carnot", fontsize=10, ha="center")
    a2.set(xlim=(300, 1900), ylim=(0, 1), xticks=[300, 1100, 1900], yticks=[0, 0.5, 1],
           xlabel="receiver $T$ (K)", ylabel="efficiency", title="Concentrating receiver")
    fig.tight_layout()
    save(fig)
