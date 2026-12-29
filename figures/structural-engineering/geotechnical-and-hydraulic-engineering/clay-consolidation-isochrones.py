"""Terzaghi consolidation: isochrones of excess pore pressure and settlement against time."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

M = np.arange(1, 200, 2)
def u(Z, T):
    return sum(4 / (np.pi * m) * np.sin(m * np.pi * Z / 2) * np.exp(-(m * np.pi / 2)**2 * T) for m in M)
def U(T):
    return 1 - sum(8 / (np.pi * m)**2 * np.exp(-(m * np.pi / 2)**2 * T) for m in M)
H, e0, Cc, s0, ds, k = 4.0, 1.10, 0.30, 60.0, 50.0, 7e-10
s = H * Cc / (1 + e0) * np.log10((s0 + ds) / s0)
mv = s / H / ds
cv = k / (mv * 9.81)
yr = 365.25 * 86400
print("s", s, "mv", mv, "cv", cv, cv * yr)
for T in (.197, .848):
    print(T, U(T), T * 4 / (cv * yr), T * 16 / (cv * yr))
for t in (.25, .5, 1, 2, 5):
    print(t, "yr double", 1e3 * s * U(cv * yr * t / 4), U(cv * yr * t / 4), "single", 1e3 * s * U(cv * yr * t / 16))
print("umid", [(T, u(1, T)) for T in (.05, .2, .5, .848)])
fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.4, 3.7), width_ratios=[1, 1.25])
Z = np.linspace(0, 2, 31)
for T, c, ls in ((.05, INK, "-"), (.2, RED, "--"), (.5, BLUE, "-."), (.848, OCHRE, ":")):
    ax.plot(ds * u(Z, T), 2 * Z, color=c, ls=ls)
    ax.text(ds * u(1, T) - .8, 2, f"{T:.2g}" if T != .848 else "0.85", ha="right", va="center", fontsize=9)
ax.plot([ds, ds], [0, 4], color=INK, lw=.8)
ax.text(ds + 1, 3.0, "$t = 0$", rotation=90, va="center", fontsize=9)
ax.set(xlim=(0, 56), ylim=(4, 0), xlabel="excess pore pressure (kPa)", ylabel="depth in the clay (m)")
ax.set_xticks([0, 25, 50]); ax.set_yticks([0, 1, 2, 3, 4])
ax.set_title("numbers: $T_v$", fontsize=10)
t = np.linspace(0, 2.45, 36)**2
bx.plot(t, 1e3 * s * U(cv * yr * t / 4), color=BLUE)
bx.plot(t, 1e3 * s * U(cv * yr * t / 16), color=RED, ls="--")
bx.axhline(1e3 * s, color=INK, lw=.8, ls=":")
bx.text(1.05, 111, "drained at\nboth faces", ha="left", va="top", fontsize=8.5)
bx.text(2.6, 84, "drained at\none face", ha="left", va="top", fontsize=10)
bx.text(6, 1e3 * s + 3, "final settlement", ha="right", va="top", fontsize=10)
bx.set(xlim=(0, 6), ylim=(175, 0), xlabel="time (years)", ylabel="settlement (mm)")
bx.set_xticks([0, 3, 6]); bx.set_yticks([0, 50, 100, 150])
fig.tight_layout()
save(fig)
