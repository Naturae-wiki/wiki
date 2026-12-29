import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

# Airliner: Breguet range at constant speed and lift-to-drag ratio; all fuel burnt in cruise.
G, HF, V, CT, E = 9.80665, 43e6, 230.0, 16e-6, 17.0   # CT in kg/(N s)
MTO, OEW, PMAX, FMAX = 78.0, 42.5, 20.0, 19.0          # tonnes
X = V * E / (G * CT) / 1e3                             # range factor, km


def rng(m0, m1):
    return X * np.log(m0 / m1)


if __name__ == "__main__":
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.0, 3.6), layout="constrained")
    f = np.linspace(0, 0.6, 16)
    a.plot(f, -np.log(1 - f), color=INK, lw=2.2)
    a.plot(f, 2 * (1 - np.sqrt(1 - f)), color=RED, ls="-.")
    a.plot(f, f, color=BLUE, ls="--")
    a.text(0.50, 0.80, "cruise-climb", ha="right")
    a.text(0.62, 0.735, "constant altitude,\nfalling speed", color=RED, va="center")
    a.text(0.62, 0.59, "battery,\nconstant mass", color=BLUE, va="center")
    a.set(xlabel=r"fuel (or battery) fraction $\zeta$", ylabel=r"range $/\,X$", xlim=(0, 1.0), ylim=(0, 0.95),
          xticks=[0, 0.2, 0.4, 0.6], yticks=[0, 0.4, 0.8])
    p = np.linspace(PMAX, MTO - OEW - FMAX, 8)
    r1 = rng(MTO, OEW + p)
    q = np.linspace(p[-1], 0, 8)
    r2 = rng(OEW + q + FMAX, OEW + q)
    b.plot(np.r_[0, r1, r2] / 1e3, np.r_[PMAX, p, q], color=INK, lw=2.2)
    pts = [(r1[0], PMAX, "A"), (r1[-1], p[-1], "B"), (r2[-1], 0, "C")]
    for x, y, s in pts:
        b.plot(x / 1e3, y, "o", color=INK, clip_on=False, zorder=5)
        b.text(x / 1e3 + 0.2, y + 0.6, s, fontweight="bold")
    b.text(2.4, 18.6, "payload limit", ha="center", va="top")
    b.annotate("take-off\nmass limit", (6.0, 18.2), xytext=(4.4, 14.2), ha="center", va="top", color=RED,
               arrowprops=dict(arrowstyle="-", color=RED, lw=0.7))
    b.text(7.0, 7, "tanks full", ha="right", color=BLUE)
    b.set(xlabel="range (1000 km)", ylabel="payload (t)", xlim=(0, 10.6), ylim=(0, 23), xticks=[0, 5, 10], yticks=[0, 10, 20])
    save(fig)
