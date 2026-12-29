import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

# Carbon-epoxy ply, MPa and mm; plies 0.25 mm thick
E1, E2, nu, G, t = 139e3, 7.4e3, 0.30, 4.5e3, 0.25
k = 1 - nu * nu * E2 / E1
Q11, Q22, Q12 = E1 / k, E2 / k, nu * E2 / k
# (0/90)s under 200 N/mm along x
A11, A12 = 2 * t * (Q11 + Q22), 4 * t * Q12
ex = 200 * A11 / (A11**2 - A12**2)
ey = -A12 / A11 * ex
s0, s90 = Q11 * ex + Q12 * ey, Q22 * ex + Q12 * ey
fig, (p, q) = plt.subplots(1, 2, figsize=(9, 4.2))
p.plot([0, s0, s0, s90, s90, s0, s0, 0], [-.5, -.5, -.25, -.25, .25, .25, .5, .5], color=BLUE)
p.axvline(200, color=RED, ls="--", lw=1.3)
for z, name in ((-.375, "0°"), (0, "90°"), (.375, "0°")):
    p.text(290 if z else 90, z, name, va="center", ha="center")
p.text(210, 0, "mean", color=RED, va="center")
p.set(xlabel=r"stress $\sigma_x$ (MPa)", ylabel="$z$ (mm)", xlim=(0, 420), ylim=(.55, -.55), xticks=[0, 100, 200, 300, 400], yticks=[-.5, -.25, 0, .25, .5])
# (0/90) cooled by 150 K, expansion 0 and 30e-6 per K
b1, b2, dT = Q12 * 30e-6, Q22 * 30e-6, -150
M = [[(Q11 + Q22 + 2 * Q12) * t, -(Q11 - Q22) * t**2 / 2], [-(Q11 - Q22) * t**2 / 2, (Q11 + Q22 - 2 * Q12) * t**3 / 3]]
e0, kap = np.linalg.solve(M, [(b1 + b2) * t * dT, (b2 - b1) * t**2 / 2 * dT])
x = np.linspace(-10, 10, 31)
q.plot(x, kap * x**2 / 2, color=BLUE)
q.plot(x, -kap * x**2 / 2, color=RED, ls="--")
q.text(-6.5, -.29, "along $x$", color=BLUE)
q.text(-6.5, .27, "along $y$", color=RED)
q.set(xlabel="distance from centre (mm)", ylabel="height (mm)", xlim=(-10, 10), ylim=(-.4, .4), xticks=[-10, -5, 0, 5, 10], yticks=[-.4, -.2, 0, .2, .4])
fig.tight_layout()
save(fig)
