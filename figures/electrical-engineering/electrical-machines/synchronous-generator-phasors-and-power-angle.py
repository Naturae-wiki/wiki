"""Phasor diagrams at constant active power, and the power-angle curves, of a 100 MVA generator."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save

V, X, P = 15 / 3**0.5, 2.7, 80        # kV per phase, ohm, MW
fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.2), layout="constrained")
arrow(a, (0, 0), (V, 0))
a.text(4.6, -1.0, "V", ha="center")
a.axhline(X * P / (3 * V), color=INK, ls=":", lw=1)
a.text(0.1, X * P / (3 * V) + 0.35, "80 MW", fontsize=9)
d = np.linspace(0, 180, 37)
for Q, c, ls, lab in ((60, RED, "-", "over-excited"), (-40, BLUE, "--", "under-excited")):
    I = np.conj((P + 1j * Q) / (3 * V))
    E = V + 1j * X * I
    arrow(a, (0, 0), (E.real, E.imag), color=c, linestyle=ls)
    arrow(a, (0, 0), (I.real, I.imag), color=c, lw=1.3, linestyle=ls)
    a.plot([V, E.real], [0, E.imag], color=c, ls=ls, lw=1)
    a.text(E.real, E.imag + 0.35, "E " + lab, color=c, ha="center" if Q > 0 else "left", fontsize=9)
    a.text(I.real + 0.2, I.imag + -0.75, "I", color=c)
    pm = 3 * V * abs(E) / X
    b.plot(d, pm * np.sin(np.radians(d)), color=c, ls=ls, label=f"E = {abs(E):.1f} kV")
    b.plot(np.degrees(np.angle(E)), P, "o", color=c)
a.text(12.4, 3.5, "jXI", color=RED, ha="left")
a.set(xlim=(-0.5, 17.5), ylim=(-3.6, 10), aspect="equal", xticks=range(0, 16, 5), yticks=(0, 5, 10), xlabel="real part (kV, kA)", ylabel="imaginary part")
b.axhline(P, color=INK, ls=":", lw=1)

b.set(xlabel="power angle (degrees)", ylabel="power (MW)", xlim=(0, 180), ylim=(0, 215), xticks=range(0, 181, 45), yticks=range(0, 201, 50))
b.legend(loc="upper right", frameon=False, fontsize=9)
save(fig)
