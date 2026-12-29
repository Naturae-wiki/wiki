"""Left: H/C and O/C of kerogen types. Right: model of kerogen conversion against depth."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

R, YEAR = 8.314, 3.156e7


def converted(E0, sd, A, rate, T0=15.0, Tmax=230.0):
    """First-order conversion for a Gaussian spread of activation energies; rate in K per million years."""
    T = np.linspace(T0, Tmax, 2000)
    E = E0 + sd * np.linspace(-3, 3, 61)
    w = np.exp(-((E - E0) / sd) ** 2 / 2)
    k = A * np.exp(-E[:, None] / (R * (T + 273.15))) * YEAR * 1e6
    I = np.concatenate([np.zeros((61, 1)), np.cumsum((k[:, 1:] + k[:, :-1]) / 2 * np.diff(T), axis=1)], axis=1) / rate
    return T, 1 - (w / w.sum()) @ np.exp(-I)


KER, OIL = (208e3, 8e3, 1e14), (232e3, 4e3, 1e14)

if __name__ == "__main__":
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.4))
    t = np.linspace(0, 1, 12)
    end = np.array([0.02, 0.42])
    for p0, mid, c, ls, name, xy in [
        ((0.075, 1.62), (0.03, 1.45), BLUE, "-", "I (lake algae)", (0.085, 1.6)),
        ((0.155, 1.22), (0.05, 1.12), RED, "--", "II (marine plankton)", (0.105, 1.26)),
        ((0.27, 0.90), (0.09, 0.72), GREEN, "-.", "III (land plants)", (0.185, 0.93)),
    ]:
        p0, mid = np.array(p0), np.array(mid)
        q = np.outer((1 - t) ** 2, p0) + np.outer(2 * t * (1 - t), mid) + np.outer(t**2, end)
        a.plot(q[:, 0], q[:, 1], color=c, ls=ls, lw=2)
        a.annotate("", xy=q[7], xytext=q[6], arrowprops=dict(arrowstyle="-|>", color=c, lw=2))
        a.text(*xy, name, color=c, fontsize=9.5)
    a.plot(12 / 215, 330 / 215, "o", color=INK, ms=6)
    a.annotate("Green River", (12 / 215, 330 / 215), (0.10, 1.43), fontsize=8.5,
               arrowprops=dict(arrowstyle="-", color=INK, lw=0.7))
    a.axhspan(0, 0.5, color=INK, alpha=0.09, lw=0)
    a.text(0.13, 0.22, "type IV: inert", fontsize=9.5)
    a.set(xlim=(0, 0.3), ylim=(0, 1.8), xlabel="O/C, atomic ratio", ylabel="H/C, atomic ratio")
    a.set_xticks([0, 0.1, 0.2, 0.3]); a.set_yticks([0, 0.5, 1, 1.5])
    a.set_title("Kerogen types (sketch)", fontsize=10)

    for prm, c, ls, name, xy in [(KER, RED, "-", "kerogen\nconverted", (0.6, 3.35)), (OIL, BLUE, "--", "oil cracked\nto gas", (0.32, 6.25))]:
        T, x = converted(*prm, 1.25)
        T, x = T[::25], x[::25]
        b.plot(x, (T - 15) / 25, color=c, ls=ls, lw=2)
        b.text(*xy, name, color=c, fontsize=9.5)
    b.set(xlim=(0, 1), ylim=(7.5, 0), xlabel="fraction", ylabel="depth (km)")
    b.set_xticks([0, 0.5, 1]); b.set_yticks([0, 2, 4, 6])
    s = b.secondary_yaxis("right", functions=(lambda z: 15 + 25 * z, lambda T: (T - 15) / 25))
    s.set_yticks([15, 60, 120, 200]); s.set_ylabel("temperature (°C)")
    b.axhspan((60 - 15) / 25, (120 - 15) / 25, color=OCHRE, alpha=0.18, lw=0)
    b.text(0.36, 2.35, "most oil generation", fontsize=9)
    b.set_title("Model of steady burial", fontsize=10)
    fig.tight_layout()
    save(fig)
    svg = Path(__file__).with_suffix(".svg")  # drop indentation to keep the file small
    svg.write_text("\n".join(l.strip() for l in svg.read_text().splitlines()) + "\n")
