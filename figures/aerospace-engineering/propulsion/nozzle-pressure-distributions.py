import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

# Air (gamma = 1.4), exit area three times the throat area, flow computed as one-dimensional.
g = 1.4
machs = np.concatenate([np.linspace(0.05, 1, 4000), np.linspace(1, 4, 4000)[1:]])


def area(m):
    return ((2 / (g + 1)) * (1 + (g - 1) / 2 * m * m)) ** ((g + 1) / (2 * (g - 1))) / m


def pressure(m):
    return (1 + (g - 1) / 2 * m * m) ** (-g / (g - 1))


SUB, SUP = machs[:4000], machs[3999:]


def mach(a, supersonic):
    """Mach number at A/A* = a on the chosen branch."""
    if supersonic:
        return np.interp(a, area(SUP), SUP)
    return np.interp(a, area(SUB)[::-1], SUB[::-1])


def stagnation_ratio(m):
    """p02/p01 across a normal shock."""
    return (((g + 1) / 2 * m * m / (1 + (g - 1) / 2 * m * m)) ** (g / (g - 1))
            * (2 * g / (g + 1) * m * m - (g - 1) / (g + 1)) ** (-1 / (g - 1)))


def profile(x):
    return np.where(x < 0, 1 + x**2, 1 + x**2 / 2)


xc, xd = np.linspace(-1, 0, 22), np.linspace(0, 2, 36)
fig, (top, ax) = plt.subplots(2, 1, figsize=(7, 6.6), sharex=True, height_ratios=[1, 2.3])
x = np.concatenate([xc, xd])
r = np.sqrt(profile(x))
for s in (1, -1):
    top.plot(x, s * r, color=INK, lw=2.5)
top.axhline(0, color=INK, lw=0.7, ls="-.")
top.text(-0.55, 0.12, "M < 1", ha="center")
top.text(0, 1.2, "throat, M = 1", ha="center")
top.text(1.2, 0.12, "M > 1 (design)", ha="center")
top.set_ylim(-1.9, 1.9)
top.axis("off")

ax.plot(xc, pressure(mach(profile(xc), False)), color=INK)
ax.plot(xd, pressure(mach(profile(xd), False)), color=BLUE, ls="--")
ax.plot(xd, pressure(mach(profile(xd), True)), color=RED)
# weak flow, not choked: sonic area 0.8 of the throat
ax.plot(x, pressure(mach(profile(x) / 0.8, False)), color=GREEN, ls=":")
# normal shock where M = 2
a2 = area(2.0)
xs = np.sqrt(2 * (a2 - 1))
q = stagnation_ratio(2.0)
xa = np.linspace(xs, 2, 20)
after = q * pressure(mach(profile(xa) * q, False))
ax.plot([xs, *xa], [pressure(2.0), *after], color=OCHRE, ls="-.")
exit_shock = pressure(mach(3.0, True))
m = mach(3.0, True)
ps = exit_shock * (1 + 2 * g / (g + 1) * (m * m - 1))
ax.plot([2, 2], [exit_shock, ps], color=INK, lw=1)
ax.plot([2], [ps], "s", color=INK, ms=5)
for y, t in ((1.005, "a  not choked"), (0.945, "b  just choked"), (after[-1], "c  shock inside"), (ps, "d  shock at exit"),
             (exit_shock, "e  design")):
    ax.text(2.06, y, t, va="center")
ax.axhline(pressure(1.0), color=INK, lw=0.7, ls=":")
ax.text(-0.98, pressure(1.0) + 0.015, "0.528")
ax.set_xlim(-1, 2.75)
ax.set_xticks([-1, 0, 1, 2])
ax.set_ylim(0, 1.05)
ax.set_xlabel("distance from the throat (throat radii)")
ax.set_ylabel("pressure $p/p_0$")
save(fig)
