import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 3.9))
# Left: shedding frequency 0.20 U / 2.44 m against the 0.20 Hz twisting mode
U = np.array([0, 22.0])
D = 8 * 0.3048
a.plot(U, 0.20 * U / D, color=BLUE)
a.axhline(0.20, color=RED, ls="--")
Uc = 0.20 * D / 0.20
Uw = 64 / 3.6
a.plot([Uc], [0.2], "s", color=INK)
a.plot([Uw, Uw], [0.2, 0.2 * Uw / D], "o:", color=INK)
a.text(3.2, 0.06, "match at 2.4 m/s", fontsize=10)
a.text(12.3, 1.2, "vortex shedding", color=BLUE, ha="right")
a.text(17.2, 0.25, "twisting, 0.20 Hz", color=RED, ha="right")
a.text(17.3, 0.6, "collapse wind", ha="right")
a.set(xlim=(0, 22), ylim=(0, 1.8), xlabel="wind speed (m/s)", ylabel="frequency (Hz)", xticks=(0, 5, 10, 15, 20), yticks=(0, 0.5, 1, 1.5))
print("Uc", Uc, "fs", 0.2 * Uw / D, "Uw", Uw, "ratio", 0.2 * Uw / D / 0.2)
# Right: free motion below and above the critical speed, damping ratio zeta = 0.02 (1 - U/Uc)
t = np.linspace(0, 10, 101)
for r, off, c in ((0.5, 3.0, BLUE), (1.5, 0, RED)):
    ze = 0.02 * (1 - r)
    e = np.exp(-ze * 2 * np.pi * t)
    b.plot(t, off + 0.6 * e * np.cos(2 * np.pi * t), color=c, lw=1.4)
    b.plot(t[::10], off + 0.6 * e[::10], "--", color=INK, lw=0.8)
    print("r", r, "zeta", ze, "factor per 10 cycles", e[-1])
b.text(10.2, 3.0, "$U=0.5\\,U_c$", color=BLUE, va="center")
b.text(10.2, 0, "$U=1.5\\,U_c$", color=RED, va="center")
b.set(xlim=(0, 10), ylim=(-1.4, 4), xlabel="time (periods)", ylabel="twist angle (arbitrary scale)", yticks=(), xticks=(0, 5, 10))
fig.tight_layout(w_pad=2)
save(fig)
