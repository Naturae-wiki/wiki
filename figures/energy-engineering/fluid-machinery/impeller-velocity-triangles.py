"""Backward-curved impeller and its velocity triangles, to scale. Used by content/energy-engineering/fluid-machinery/euler-turbomachine-equation.md."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, arrow, bare, save  # noqa: E402

om, Q = 2900 * 2 * np.pi / 60, 0.012
r1, r2, b1, b2 = 0.030, 0.075, 0.015, 0.008
u1, u2 = om * r1, om * r2
cm1, cm2 = Q / (2 * np.pi * r1 * b1), Q / (2 * np.pi * r2 * b2)
beta = np.radians(25)
cu2 = u2 - cm2 / np.tan(beta)

fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 4.2), width_ratios=[1, 1.15])
t = np.linspace(0, 2 * np.pi, 60)
for r in (r1, r2):
    a.plot(1e3 * r * np.cos(t), 1e3 * r * np.sin(t), color=INK, lw=1)
rr = np.linspace(r1, r2, 14)
for k in range(6):
    th = np.pi / 2 + k * np.pi / 3 - np.log(rr / r2) / np.tan(beta)
    a.plot(1e3 * rr * np.cos(th), 1e3 * rr * np.sin(th), color=INK, lw=2.6)
s = 2.4  # mm per m/s
P = np.array([0, 75.0])
arrow(a, P, (-s * u2, 0), RED)
arrow(a, P, (s * (u2 - cu2), s * cm2), BLUE)
arrow(a, P, (-s * cu2, s * cm2), GREEN)
a.text(-s * u2 - 2, 75, "$u_2$", color=RED, ha="right", va="center")
a.text(s * (u2 - cu2) + 2, 84, "$w_2$", color=BLUE, va="center")
a.text(-s * cu2 - 1, 75 + s * cm2 + 1, "$c_2$", color=GREEN, ha="right", va="bottom")
ta = np.radians(np.linspace(-60, 20, 14))
a.plot(16 * np.cos(ta), 16 * np.sin(ta), color=INK, lw=1.4)
arrow(a, 16 * np.array([np.cos(ta[-1]), np.sin(ta[-1])]), (-1.6, 4), lw=1.4)
a.text(0, 0, r"$\omega$", ha="center", va="center")
bare(a)


def triangle(x, y, u, cu, cm, i, dw, dc):
    arrow(b, (x, y), (u, 0), RED)
    arrow(b, (x, y), (cu, cm), GREEN)
    arrow(b, (x + u, y), (cu - u, cm), BLUE)
    b.plot([x + cu, x + cu], [y, y + cm], color=INK, lw=0.9, ls=":")
    b.text(x + u / 2, y - 0.4, f"$u_{i}$ = {u:.1f}", color=RED, ha="center", va="top")
    b.text(x + (cu + u) / 2 + dw, y + cm / 2 + 0.5, f"$w_{i}$ = {np.hypot(cu - u, cm):.1f}", color=BLUE, va="bottom")
    b.text(x + cu / 2 + dc, y + cm / 2 + 0.4, f"$c_{i}$ = {np.hypot(cu, cm):.1f}", color=GREEN, ha="right", va="bottom")


b.text(0, 14.6, "inlet (m/s)", va="center")
triangle(5, 8, u1, 0, cm1, 1, 0.2, -0.7)
b.text(0, 4.8, "outlet (m/s)", va="center")
triangle(0, 0, u2, cu2, cm2, 2, 0.3, 0)
b.annotate("", (0, -2.9), (cu2, -2.9), arrowprops=dict(arrowstyle="<->", color=INK, lw=1))
b.text(cu2 / 2, -3.2, f"$c_{{u2}}$ = {cu2:.1f}", ha="center", va="top")
b.text(cu2 + 0.2, 0.7, f"{cm2:.1f}", fontsize=8.5)
b.set(xlim=(-0.5, 26), ylim=(-5, 15.5))
bare(b)
save(fig)
