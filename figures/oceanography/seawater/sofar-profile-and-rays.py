import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

H, axis = 400.0, 974.0


def T(z):
    """Idealised temperature profile (deg C), z depth in metres."""
    return 2 + 18*np.exp(-z/H)


def c(z):
    """Mackenzie equation at salinity 35."""
    t = T(z)
    return 1448.96 + 4.591*t - 5.304e-2*t**2 + 2.374e-4*t**3 + 1.630e-2*z + 1.675e-7*z**2 - 7.139e-13*t*z**3


def ray(angle, length=120e3, dx=50.0):
    """Ray from the axis; s = (depth, downward angle), Snell's law in differential form, midpoint rule."""
    def f(s):
        return np.array([np.tan(s[1]), -(c(s[0] + 0.5) - c(s[0] - 0.5))/c(s[0])])
    s, out = np.array([axis, np.radians(angle)]), []
    for i in range(int(length/dx) + 1):
        if i % 16 == 0:
            out.append((i*dx/1e3, s[0]))
        s = s + dx*f(s + dx/2*f(s))
    return np.array(out).T


fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.9), sharey=True, gridspec_kw={"width_ratios": [1, 2]})
z = np.linspace(0, 4500, 151)
a.plot(c(z), z, color=INK)
a.axhline(axis, color=GREEN, ls=":", lw=1.4)
a.plot([c(0)]*2, [0, 3757], color=OCHRE, ls="--", lw=1.2)
a.set_ylim(4500, 0)
a.set_xlim(1470, 1540)
a.set_xlabel("sound speed (m/s)")
a.set_ylabel("depth (m)")
a.text(1498, axis - 90, "axis", color=GREEN, fontsize=9, ha="center")
a.text(1518, 2500, "critical\ndepth", color=OCHRE, fontsize=9, ha="right", va="center")
for ang, col in ((4, GREEN), (8, BLUE), (12, RED)):
    b.plot(*ray(ang), color=col, label=f"{ang}°")
b.axhline(axis, color=GREEN, ls=":", lw=1.4)
b.set_xlim(0, 120)
b.set_xlabel("horizontal distance (km)")
b.legend(title="angle at axis", ncol=3, loc="lower right", fontsize=9, title_fontsize=9)
fig.tight_layout()
save(fig)
