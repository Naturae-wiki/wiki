"""Central temperature against central density of a contracting ball of gas, for several masses.

The central pressure needed by hydrostatic equilibrium is C1 * G * M^(2/3) * rho^(4/3), with C1 = 0.478
for a polytrope of index 1.5. It is supplied by an ideal gas plus a cold degenerate electron gas (with
the relativistic pressure formula), which gives T(rho). Left: hydrogen-rich gas; right: pure helium.
Used by content/astrophysics/stars/stellar-evolution.md.

Writes a small hand-built SVG next to this script.
Run: python figures/astrophysics/stars/contraction-and-ignition.py
"""
from math import asinh, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
G, KB, MU, MSUN = 6.674e-11, 1.381e-23, 1.6605e-27, 1.989e30
HBAR, ME, C = 1.0546e-34, 9.109e-31, 2.998e8
C1 = 0.478
W, H, TOP, BOT = 660, 350, 40, 290


def power(n):
    return '10' + str(n).translate(str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹'))


def p_deg(rho, mue):
    """Pressure of a cold electron gas."""
    x = HBAR * (3 * pi**2 * rho / (mue * MU)) ** (1 / 3) / (ME * C)
    a = ME**4 * C**5 / (24 * pi**2 * HBAR**3)
    return a * (8 * x**5 / 5 if x < 0.02 else x * (2 * x * x - 3) * sqrt(1 + x * x) + 3 * asinh(x))


def temp(rho, m, mu, mue):
    """Central temperature of mass m (solar masses) contracted to central density rho."""
    need = C1 * G * (m * MSUN) ** (2 / 3) * rho ** (4 / 3)
    return mu * MU / (KB * rho) * (need - p_deg(rho, mue))


# x0, width, log rho range, log T range, composition, ignition T, curves (mass, colour, dash)
PANELS = [
    (62, 250, (2, 8), (5.4, 7.6), (0.61, 1.17), 3e6, "hydrogen-rich gas", "H ignites",
     [(0.05, RED, "2 4"), (0.105, BLUE, "8 4"), (0.4, GREEN, "")]),
    (392, 250, (4, 10), (6.6, 8.8), (4 / 3, 2), 1e8, "helium core", "He ignites",
     [(0.2, RED, "2 4"), (0.4, BLUE, "8 4"), (0.8, GREEN, "")]),
]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


for x0, w, (r0, r1), (t0, t1), comp, t_ign, title, ign, curves in PANELS:
    def px(lr):
        return x0 + (lr - r0) / (r1 - r0) * w

    def py(lt):
        return BOT - (lt - t0) / (t1 - t0) * (BOT - TOP)

    out.append(f'<path d="M{x0} {TOP}V{BOT}H{x0 + w}" fill="none" stroke="{INK}"/>')
    text(x0 + w / 2, 22, title, extra=' font-weight="bold"')
    for r in range(r0, r1 + 1):
        out.append(f'<path d="M{px(r):.1f} {BOT}v5" stroke="{INK}"/>')
        if (r - r0) % 2 == 0:
            text(px(r), BOT + 20, power(r))
    for t in range(6, 9):
        if t0 < t < t1:
            out.append(f'<path d="M{x0} {py(t):.1f}h-5" stroke="{INK}"/>')
            text(x0 - 8, py(t) + 5, power(t), "end")
    yi = py(log10(t_ign))
    out.append(f'<path d="M{x0} {yi:.1f}h{w}" stroke="{INK}" stroke-width="1.2" stroke-dasharray="12 3 2 3"/>')
    text(x0 + 6, yi - 7, ign, "start")
    for m, color, dash in curves:
        pts, best = [], (0, 0)
        for i in range(241):
            lr = r0 + (r1 - r0) * i / 240
            t = temp(10**lr, m, *comp)
            if t <= 10**t0:
                if pts:
                    break
                continue
            pts.append(f"{px(lr):.1f},{py(log10(t)):.1f}")
            best = max(best, (t, lr))
        d = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<polyline points="{" ".join(pts[::3] + pts[-1:])}" fill="none" stroke="{color}" stroke-width="2.2"{d}/>')
        text(px(best[1]), py(log10(best[0])) - 8, f"{m:g}", color=color)
        print(title, m, f"T max {best[0]:.3g} K at {10**best[1]:.3g} kg/m3")
    text(x0 + w / 2, BOT + 42, "central density (kg/m³)")
text(0, 0, "central temperature (K)", extra=f' transform="translate(16 {(TOP + BOT) / 2:.0f}) rotate(-90)"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
