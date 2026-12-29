import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (l, r) = plt.subplots(1, 2, figsize=(9, 4.4))
t = np.linspace(0, 2 * np.pi, 100)

# axial section of the cone z = |x| (k = 1) and the plane z = x/2 + 3
V, A, B = np.zeros(2), np.array([-2., 2.]), np.array([6., 6.])
VA, VB, AB = np.linalg.norm(A), np.linalg.norm(B), np.linalg.norm(A - B)
s = (VA + VB + AB) / 2
area = 0.5 * abs(A[0] * B[1] - A[1] * B[0])
l.plot([-8.6, 0, 8.6], [8.6, 0, 8.6], color=INK, lw=1.8)
l.plot([0, 0], [0, 12.4], color=INK, lw=0.8, ls="-.")
d = (B - A) / AB
l.plot(*np.array([A - 1.2 * d, B + 1.2 * d]).T, color=RED)
for R, name, col in ((area / s, "$F_1$", BLUE), (area / (s - AB), "$F_2$", BLUE)):
    z = R * np.sqrt(2)                       # centre on the axis, distance R from both edges
    l.plot(R * np.cos(t), z + R * np.sin(t), color=col, lw=1.6)
    F = A + np.dot(np.array([0, z]) - A, d) * d   # foot of the centre on the plane
    assert abs(np.linalg.norm(F - [0, z]) - R) < 1e-9
    l.plot([-z / 2, z / 2], [z / 2, z / 2], color=col, lw=1, ls=":")
    l.plot(*F, "o", color=RED, ms=5)
    up = name == "$F_1$"
    l.text(F[0] + (-0.35 if up else 0.25), F[1] + (0.3 if up else -0.35), name, color=RED,
           ha="right" if up else "left", va="bottom" if up else "top")
l.text(7.3, 6.2, "plane", color=RED, va="top")
l.text(-7.9, 7.3, "cone", ha="right", va="center")
bare(l)

for e, col, lim, pos in ((0.5, GREEN, np.pi, (-2.15, 0.35)), (1, BLUE, np.radians(141), (-1.9, 2.75)),
                         (2, OCHRE, np.radians(105.5), (0.0, 2.2))):
    w = np.linspace(-lim, lim, 120)
    rho = 1 / (1 + e * np.cos(w))
    r.plot(rho * np.cos(w), rho * np.sin(w), color=col)
    r.text(*pos, f"$e={e}$", color=col, ha="right")
r.plot(0, 0, "o", color=INK, ms=5)
r.plot([0, 0], [0, 1], color=INK, lw=1, ls="--")
r.text(-0.1, 0.45, r"$\ell$", ha="right")
bare(r)
save(fig)
