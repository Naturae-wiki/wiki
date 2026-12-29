"""Base of the convection zone and surface helium: helioseismic values and solar models, page
solar-physics/solar-atmosphere/solar-chemical-abundances.

Models: Table of global parameters in Buldgen et al. (2026), arXiv 2605.20366 (CC BY 4.0), standard
models (SSM) and models with extra mixing (NSSM) for the low (Asplund et al. 2021) and high
(Magg et al. 2022) abundances. Helioseismic values 0.713 +- 0.001 and 0.2485 +- 0.0035 as quoted
in Buldgen et al. (2025), arXiv 2504.06891 (CC BY 4.0).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, INK, RED, BLUE, OCHRE, save

fig, ax = plt.subplots(figsize=(6.4, 4.4))
ax.fill([.712, .714, .714, .712], [.245, .245, .252, .252], color=OCHRE, alpha=.45, lw=0)
ax.plot(.713, .2485, "+", color=INK, ms=11, mew=1.8)
ax.annotate("helioseismology", (.713, .252), (0, 7), textcoords="offset points", ha="center", fontsize=11)
for (r0, y0), (r1, y1), col, mk, name in [((.7219, .2379), (.7252, .2456), RED, "o", "low abundances"),
                                         ((.7163, .2466), (.7191, .2534), BLUE, "s", "high abundances")]:
    ax.annotate("", (r1, y1), (r0, y0), arrowprops=dict(arrowstyle="-|>", color=col, lw=1.3, shrinkA=6, shrinkB=6))
    ax.plot(r0, y0, mk, color=col, ms=9)
    ax.plot(r1, y1, mk, color=col, ms=9, mfc="white", mew=1.8)
    ax.annotate(name, (r0, y0), (10, -5), textcoords="offset points", color=col, fontsize=11)
ax.annotate("with extra mixing", (.7191, .2534), (10, -4), textcoords="offset points", fontsize=11)
ax.annotate("with extra mixing", (.7252, .2456), (0, 10), textcoords="offset points", ha="center", fontsize=11)
ax.set(xlim=(.710, .728), ylim=(.235, .256), xlabel="radius of the base of the convection zone / solar radius",
       ylabel="helium mass fraction at the surface", xticks=[.710, .715, .720, .725], yticks=[.235, .240, .245, .250, .255])
save(fig)
