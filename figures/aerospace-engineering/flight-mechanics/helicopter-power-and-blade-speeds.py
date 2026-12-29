import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

# Light helicopter at sea level: power against speed, and the speed of the air over the blades.
G, RHO = 9.80665, 1.225
M, R, VT, NB, CH, CD0, KAP, F = 2200.0, 5.5, 210.0, 3, 0.35, 0.011, 1.15, 1.0
W, A = M * G, np.pi * R**2
SIG = NB * CH / (np.pi * R)
VH = np.sqrt(W / (2 * RHO * A))


def powers(V):
    vi = VH * np.sqrt(np.sqrt((V / VH)**4 / 4 + 1) - (V / VH)**2 / 2)
    mu = V / VT
    return KAP * W * vi, RHO * A * VT**3 * SIG * CD0 / 8 * (1 + 4.65 * mu**2), 0.5 * RHO * F * V**3


if __name__ == "__main__":
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.8, 3.7), layout="constrained")
    v = np.linspace(0, 70, 29)
    pi, p0, pp = (x / 1e3 for x in powers(v))
    a.plot(v, pi + p0 + pp, color=INK, lw=2.2)
    a.plot(v, pi, color=RED, ls="-.")
    a.plot(v, p0, color=BLUE, ls="--")
    a.plot(v, pp, color=OCHRE, ls=":", lw=2)
    a.text(40, 226, "total", ha="center")
    a.text(17, 150, "induced", color=RED, ha="left", va="center")
    a.text(1, 72, "blade profile", color=BLUE, va="center")
    a.text(53, 78, "fuselage", color=OCHRE, ha="left", va="top")
    a.set(xlabel=r"forward speed $V$ (m/s)", ylabel="power (kW)", xlim=(0, 70), ylim=(0, 420), xticks=[0, 20, 40, 60], yticks=[0, 100, 200, 300, 400])
    mu = 60 / VT
    t = np.linspace(0, 2 * np.pi, 61)
    b.plot(np.cos(t), np.sin(t), color=INK, lw=1.2)
    b.fill(-mu / 2 + mu / 2 * np.cos(t[::3]), mu / 2 * np.sin(t[::3]), color=OCHRE, alpha=0.45, lw=0)
    # nose up the page, rotation anticlockwise seen from above, advancing side on the right
    b.plot([-1, 1], [0, 0], color=INK, lw=2.5)
    for x in (0.25, 0.5, 0.75, 1.0):
        arrow(b, (x, 0), (0, 0.45 * (x + mu)), RED, lw=1.5)
        if x > mu:
            arrow(b, (-x, 0), (0, -0.45 * (x - mu)), RED, lw=1.5)
    arrow(b, (0, 1.08), (0, 0.42), INK)
    b.text(0.08, 1.3, "flight", va="center")
    b.text(1.08, 0.16, f"{VT + 60:.0f} m/s", color=RED, ha="left", va="center")
    b.text(-1.08, -0.16, f"{VT - 60:.0f} m/s", color=RED, ha="right", va="center")
    b.text(1.08, -0.08, "advancing", ha="left", va="center")
    b.text(-1.08, 0.08, "retreating", ha="right", va="center")
    b.annotate("reversed flow", (-mu / 2, -0.07), xytext=(0.05, -0.55), ha="center", color=INK, arrowprops=dict(arrowstyle="-", color=INK, lw=0.7))
    b.annotate("", (-0.5, 0.95 * 0.866 * 1.0), (0.5, 0.95 * 0.866), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.5, connectionstyle="arc3,rad=0.28"))
    b.text(0, 0.74, "rotation", color=BLUE, ha="center", va="center")
    b.set(xlim=(-1.75, 1.75), ylim=(-1.1, 1.55))
    bare(b)
    save(fig)
