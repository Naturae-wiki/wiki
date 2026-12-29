import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

fig = plt.figure(figsize=(10, 5))
gs = fig.add_gridspec(2, 2, width_ratios=[1, 1.25])
a = fig.add_subplot(gs[:, 0])

# Left: surface wind from a balance of pressure force, Coriolis force and linear drag
K, OM = 2e-5, 7.292e-5
Y0 = 8.0                                             # latitude of the pressure trough


def wind(lat):
    f = 2 * OM * np.sin(np.radians(lat))
    G = 1.6e-4 * np.tanh((Y0 - lat) / 4)             # pressure force per unit mass, towards the trough
    return G * f / (K**2 + f**2), G * K / (K**2 + f**2)


lats = np.array([-20, -15, -10, -5, 0, 4.4, 12, 16, 21.0])
for lat in lats:
    u, v = wind(lat)
    s = np.hypot(u, v)
    # 0.25 of the x axis and 2.4 degrees are the same length on the page, so angles are true
    for x0 in (0.7, 2.2, 3.7):
        a.annotate("", (x0 + 0.25 * u / s, lat + 2.4 * v / s), (x0 - 0.25 * u / s, lat - 2.4 * v / s),
                   arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.4))
a.axhspan(Y0 - 1.3, Y0 + 1.3, color=RED, alpha=0.25, lw=0)
a.text(2.2, Y0, "ITCZ: low pressure", ha="center", va="center", fontsize=9)
a.axhline(0, color=INK, lw=0.8, ls=":")
a.set(xlim=(-0.3, 4.7), ylim=(-24, 26), yticks=[-20, 0, 8, 20], xticks=[])
a.set_yticklabels(["20° S", "0°", "8° N", "20° N"])

# Right: east-west sections along the equatorial Pacific (sketch)
for i, (name, rise, west, east) in enumerate((("Normal", 1.9, -1.9, -0.5),
                                              ("El Niño", 4.8, -1.4, -0.95))):
    b = fig.add_subplot(gs[i, 1])
    b.axhline(0, color=INK, lw=1.5)
    b.plot([0, 10], [west, east], "--", color=BLUE, lw=2)
    b.text(5.0, (west + east) / 2 - 0.2, "thermocline", color=BLUE, fontsize=9, ha="center", va="top")
    b.text(0.2, -0.75, "warm water", fontsize=9, color=RED)
    b.text(9.8, -1.85, "cold water", fontsize=9, color=BLUE, ha="right")
    lw = 2.4 if i == 0 else 1.2
    kw = dict(arrowstyle="-|>", color=INK, lw=lw)
    b.annotate("", (rise, 2.7), (rise, 0.4), arrowprops=kw)
    b.annotate("", (9.2, 0.4), (9.2, 2.7), arrowprops=kw)
    b.annotate("", (8.8, 3.0), (rise + 0.5, 3.0), arrowprops=kw)
    b.annotate("", (rise + 0.5, 0.25), (8.8, 0.25), arrowprops=kw)
    b.text((rise + 9.2) / 2, 0.45, "trades" if i == 0 else "weaker trades", ha="center", fontsize=9)
    b.text(rise - 0.2, 1.5, "rain", ha="right", fontsize=9)
    b.text(9.0, 1.5, "dry", ha="right", fontsize=9)
    b.set(xlim=(0, 10), ylim=(-2.5, 3.4), xticks=[], yticks=[], title=name)
    b.text(0, -2.6, "west", ha="left", va="top", fontsize=9)
    b.text(10, -2.6, "east", ha="right", va="top", fontsize=9)
fig.tight_layout()
save(fig)
