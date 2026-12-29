import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

RHO, A, CP, PR, VI, VO = 1.225, np.pi * 50**2, 0.45, 2.5e6, 3.0, 25.0


def power(v):
    v = np.asarray(v, float)
    return np.where((v >= VI) & (v <= VO), np.minimum(CP * 0.5 * RHO * A * v**3, PR), 0)


def ray(v, m):
    return np.pi * v / (2 * m * m) * np.exp(-np.pi * v * v / (4 * m * m))


if __name__ == "__main__":
    vr = (PR / (CP * 0.5 * RHO * A)) ** (1 / 3)
    f = np.linspace(0, 40, 40001)
    dv = f[1] - f[0]
    print("rated speed", vr)
    for m in (5, 6, 7, 8, 9):
        e = np.sum(power(f) * ray(f, m)) * dv
        print("mean", m, "avg MW", e / 1e6, "CF", e / PR, "GWh", e * 8760 / 1e9, "at rated h", 8760 * (np.exp(-np.pi * vr**2 / 4 / m**2) - np.exp(-np.pi * 625 / 4 / m**2)),
              "below cut-in", 1 - np.exp(-np.pi * 9 / 4 / m**2), "above out h", 8760 * np.exp(-np.pi * 625 / 4 / m**2))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.6, 4.2))
    w = np.linspace(0, 14, 29)
    pw = 0.5 * RHO * A * w**3 / 1e6
    a1.plot(w[pw < 4.2], pw[pw < 4.2], color=INK, ls=":")
    b = pw * 16 / 27
    a1.plot(w[b < 4.2], b[b < 4.2], color=BLUE, ls="--")
    s = np.linspace(VI, vr, 16)
    vv = np.r_[0, VI, s, VO, VO, 28]
    a1.plot(vv, np.r_[0, 0, power(s) / 1e6, 2.5, 0, 0], color=RED)
    a1.text(8.7, 3.75, "in the wind", fontsize=10, ha="right")
    a1.text(11.4, 3.75, "Betz limit", fontsize=10, color=BLUE)
    a1.text(17, 2.62, "turbine", fontsize=10, color=RED, ha="center")
    a1.annotate("cut-in", (3, 0.02), (1.0, 0.6), fontsize=10, arrowprops=dict(arrowstyle="-", lw=0.7))
    a1.annotate("rated", (vr, 2.5), (12, 1.9), fontsize=10, arrowprops=dict(arrowstyle="-", lw=0.7))
    a1.text(24.6, 1.2, "cut-out", fontsize=10, ha="right")
    a1.set(xlim=(0, 28), ylim=(0, 4.2), xticks=[0, 10, 20], yticks=[0, 2, 4], xlabel="wind speed (m/s)", ylabel="power (MW)", title="Power curve")
    v = np.linspace(0, 26, 53)
    m = 7
    a2.plot(v, 8760 * ray(v, m) / 1000, color=INK, ls="--")
    e = power(v) * 8760 * ray(v, m) / 1e9
    v2 = np.linspace(VI, VO, 45)
    a2.plot(v2, power(v2) * 8760 * ray(v2, m) / 1e9, color=RED)
    a2.text(1.0, 0.95, "time", fontsize=10)
    a2.text(12.8, 0.7, "energy", fontsize=10, color=RED)
    a2.set(xlim=(0, 26), ylim=(0, 1.35), xticks=[0, 10, 20], yticks=[0, 0.5, 1], xlabel="wind speed (m/s)", ylabel="1000 h or GWh, per m/s", title="One year, mean 7 m/s")
    fig.tight_layout()
    save(fig)
