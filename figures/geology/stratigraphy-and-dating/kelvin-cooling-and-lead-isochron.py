"""Left: surface gradient of a solid Earth cooling by conduction. Right: Patterson's lead isochron."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.3))
YEAR, DT, KAPPA = 3.156e7, 3900.0, 1.2e-6
grad = lambda t: DT / np.sqrt(np.pi * KAPPA * t * 1e6 * YEAR) * 1e3  # t in Myr, K/km
t = np.logspace(1, 3.8, 12)
a.loglog(t, grad(t), color=BLUE)
for x, txt, xy in [(98.6, "Kelvin: 36", (160, 42)), (4540, "true age: 5", (900, 3.6))]:
    a.plot(x, grad(x), "o", color=RED)
    a.text(*xy, txt, color=RED)
a.axhspan(20, 40, color=INK, alpha=0.1, lw=0)
a.text(850, 27, "observed", va="center")
a.set(xlim=(10, 7000), ylim=(2, 150), xlabel="cooling time (million years)", ylabel="surface gradient (°C/km)")
a.set_xticks([10, 100, 1000], ["10", "100", "1000"]); a.set_yticks([3, 10, 30, 100], ["3", "10", "30", "100"])
a.minorticks_off(); a.set_title("Conduction only", fontsize=10)

pts = [("Canyon Diablo, Henbury (iron)", 9.46, 10.34, 12.5, 10.0), ("", 9.55, 10.38, 0, 0),
       ("Forest City, Modoc", 19.27, 15.95, 21.5, 14.6), ("", 19.48, 15.76, 0, 0), ("Nuevo Laredo", 50.28, 34.86, 32, 34.8)]
P = np.array([[p[1], p[2]] for p in pts])
s, q = np.polyfit(P[:, 0], P[:, 1], 1)
x = np.array([9.46, 53])
b.plot(x, q + s * x, color=INK, lw=1.2)
b.plot(P[:, 0], P[:, 1], "o", color=RED)
for n, _, _, tx, ty in pts:
    b.text(tx, ty, n, fontsize=9)
b.text(37, 24, f"slope {s:.2f}")
b.set(xlim=(0, 55), ylim=(0, 40), xlabel="²⁰⁶Pb/²⁰⁴Pb", ylabel="²⁰⁷Pb/²⁰⁴Pb")
b.set_xticks([0, 20, 40]); b.set_yticks([0, 10, 20, 30, 40]); b.set_title("Lead in five meteorites", fontsize=10)
fig.tight_layout()
save(fig)
svg = Path(__file__).with_suffix(".svg")  # drop indentation to keep the file small
svg.write_text("\n".join(l.strip() for l in svg.read_text().splitlines()) + "\n")
