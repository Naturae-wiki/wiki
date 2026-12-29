"""Left: orthogonal cutting to scale. Right: cost per part against cutting speed."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

al, phi, t1, t2 = np.radians(10), np.radians(23.862), 0.25, 0.60
fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.8, 4.4), gridspec_kw=dict(width_ratios=[1.1, 1], wspace=0.24))
A = np.array([0, 0.0])
B = np.array([-t1/np.tan(phi), t1])
u = np.array([np.sin(al), np.cos(al)])       # along the rake face, upwards
nrm = np.array([-np.cos(al), np.sin(al)])    # from the rake face into the chip
Lc = 1.05
C = u*Lc
D = C + nrm*t2
ax.fill(*zip((-1.5, t1), B, A, (0.8, 0), (0.8, -0.35), (-1.5, -0.35)), color="0.82", ec=INK, lw=1.2)
ax.fill(*zip(A, C, D, B), color=OCHRE, alpha=0.45, ec=INK, lw=1.2)
cl = np.radians(7)
ax.fill(*zip(A, u*1.25, (0.85, 1.25*u[1]), (0.85, 0.85*np.tan(cl))), color=BLUE, alpha=0.35, ec=INK, lw=1.2)
ax.plot([A[0], B[0]], [A[1], B[1]], color=RED, lw=2.8)
ax.annotate("shear plane", (-0.42, 0.186), (-1.05, 0.62), color=RED, fontsize=11, ha="center",
            arrowprops=dict(arrowstyle="-", color=RED, lw=0.9))
ax.plot([0, 0], [0, 1.4], color=INK, lw=0.8, ls="-.")
q = np.linspace(np.pi/2 - al, np.pi/2, 8)
ax.plot(1.32*np.cos(q), 1.32*np.sin(q), color=INK, lw=1)
ax.text(0.11, 1.36, r"$\alpha$", fontsize=13, ha="center")
ax.plot([-0.62, 0], [0, 0], color=INK, lw=0.8, ls="-.")
q = np.linspace(np.pi - phi, np.pi, 8)
ax.plot(0.36*np.cos(q), 0.36*np.sin(q), color=INK, lw=1)
ax.text(-0.45, 0.075, r"$\phi$", fontsize=13, ha="center", va="center")
ax.annotate("", xy=(-1.3, 0), xytext=(-1.3, t1), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.2, shrinkA=0, shrinkB=0))
ax.plot([-1.36, -0.62], [0, 0], color=INK, lw=0.6, ls=":")
ax.text(-1.27, 0.125, "$t_1$", fontsize=13, va="center")
P = u*0.88
ax.annotate("", xy=tuple(P + nrm*t2), xytext=tuple(P), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.2, shrinkA=0, shrinkB=0))
ax.text(-0.19, 1.02, "$t_2$", fontsize=13, ha="center")
ax.text(0.5, 0.7, "tool", fontsize=12, ha="center")
ax.text(-0.17, 0.55, "chip", fontsize=12, ha="center")
arrow(ax, (-1.45, -0.18), (0.6, 0))
ax.text(-0.8, -0.18, "$v$, work", fontsize=12, va="center")
bare(ax)
v = np.linspace(70, 265, 60)
K, n, C0 = 150.796, 0.25, 300.
tm = K/v
ch = tm*(v/C0)**(1/n)*6
bx.plot(v, tm, color=BLUE, ls="--")
bx.plot(v, ch, color=OCHRE, ls="-.")
bx.plot(v, tm + ch, color=RED)
ve = C0/18**n
bx.plot(ve, 1.3805, "o", color=INK)
bx.plot([ve, ve], [0, 1.38], color=INK, lw=0.8, ls=":")
bx.annotate("146 m/min", (ve, 1.42), (128, 1.95), fontsize=11, arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
bx.text(215, 2.15, "total", color=RED, fontsize=11, ha="right")
bx.text(76, 0.95, "cutting", color=BLUE, fontsize=11)
bx.text(163, 0.22, "tool changes", color=OCHRE, fontsize=11)
bx.set_xlabel("cutting speed (m/min)")
bx.set_ylabel("cost per part (currency units)")
bx.set_ylim(0, 2.7)
bx.set_xlim(70, 265)
save(fig)
