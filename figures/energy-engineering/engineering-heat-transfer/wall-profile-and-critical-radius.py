import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.9), gridspec_kw={"width_ratios": [1.25, 1]})

# Insulated wall: (name, thickness in m, resistance in m^2 K/W), from inside to outside
hi, ho, Ti, To = 8.0, 25.0, 20.0, -5.0
layers = [("plaster", 0.015, 0.50), ("brick", 0.25, 0.70), ("wool", 0.10, 0.035), ("render", 0.010, 0.80)]
R = [1 / hi] + [t / k for _, t, k in layers] + [1 / ho]
q = (Ti - To) / sum(R)
x, T = [0.0], [Ti - q * R[0]]
for (_, t, _), r in zip(layers, R[1:-1]):
    x.append(x[-1] + t)
    T.append(T[-1] - q * r)
x = np.array(x) * 100
for i, shade in enumerate(["0.80", "0.90", "0.97", "0.80"]):
    a.axvspan(x[i], x[i + 1], color=shade, lw=0)
    a.axvline(x[i], color=INK, lw=0.6)
a.axvline(x[-1], color=INK, lw=0.6)
a.plot(x, T, color=RED, lw=2, marker="o", ms=4)
s = np.linspace(0, 1, 15)
film = np.exp(-5 * s)
a.plot(-6 * s, Ti - (Ti - T[0]) * film, color=RED, lw=2, ls="--")
a.plot(x[-1] + 6 * s, To + (T[-1] - To) * film, color=RED, lw=2, ls="--")
a.text(14, 8, "brick", ha="center")
a.text(31.5, 14, "wool", ha="center")
a.text(-3.6, 21, "room", ha="center")
a.text(41.2, -3.2, "outside", ha="center")
a.set(xlim=(-7, 45), ylim=(-7, 24), xlabel="position (cm)", ylabel="temperature (°C)")

# Insulated cable: resistance per metre of length
r1, k, h = 0.003, 0.15, 10.0
r = np.geomspace(r1, 0.06, 50)
ins, film = np.log(r / r1) / (2 * np.pi * k), 1 / (2 * np.pi * r * h)
b.plot(r * 1e3, ins + film, color=INK, lw=2.2)
b.plot(r * 1e3, ins, color=BLUE, ls="--")
b.plot(r * 1e3, film, color=RED, ls=":", lw=2)
rc = k / h
Rc = np.log(rc / r1) / (2 * np.pi * k) + 1 / (2 * np.pi * rc * h)
b.plot([rc * 1e3], [Rc], "o", color=INK)
b.annotate("critical radius\n15 mm", (rc * 1e3, Rc), (19, 4.1), arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
b.text(48, 3.55, "total", ha="center")
b.text(48, 2.3, "insulation", ha="center", color=BLUE)
b.text(46, 0.6, "surface film", ha="center", color=RED)
b.set(xlim=(0, 62), ylim=(0, 5.8), xlabel="outer radius (mm)", ylabel="resistance (m K/W)")
fig.tight_layout()
save(fig)
