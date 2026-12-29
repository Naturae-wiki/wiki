---
id: planetary-science/planetary-atmospheres/atmospheric-escape
title: Atmospheric escape
summary: How gas leaks from the top of a planetary atmosphere, through Jeans escape of the fastest molecules, hydrodynamic outflow when the upper atmosphere is strongly heated, and non-thermal losses driven by ions and the stellar wind, and why small or hot bodies lose their air.
prerequisites: [mechanics/gravitation-and-central-forces/escape-velocity, planetary-science/planetary-atmospheres/vertical-structure-of-planetary-atmospheres]
tags: [planetary-science, atmospheres, kinetic-theory, exoplanets]
aliases: [fuga atmosferica, fuga di Jeans, perdita atmosferica]
references:
  - title: "Atmospheric escape from exoplanets: recent observations and theoretical models"
    author: Hazra
    url: https://arxiv.org/abs/2502.18124
    license: CC-BY-4.0
    note: Checked the exobase definition, the Jeans parameter as gravitational over thermal energy, the transition to hydrodynamic escape near 2 to 3.6, and the non-thermal processes listed.
  - title: "General Properties of the Moon (Astronomy 2e, section 9.1)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59831/index.cnxml
    license: CC-BY-4.0
    note: Checked the Moon's mass of 0.0123 Earth masses, diameter 3476 km and escape velocity 2.4 km/s, and that its gravity is too weak to retain an atmosphere.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

An atmosphere is a gas held down by gravity, and a gas is a crowd of molecules with a spread of speeds. Near the ground a fast molecule cannot get far before it collides with another and shares its energy. High enough up, collisions become so rare that a molecule moving upwards faster than the [escape velocity](../../mechanics/gravitation-and-central-forces/escape-velocity.md) simply leaves. Every atmosphere therefore leaks from the top. Whether the leak matters over the age of a planet depends on a single ratio: the gravitational binding energy of a molecule compared with its thermal energy. Light molecules, hot upper atmospheres and small planets make that ratio small and the leak fast. When the upper atmosphere is heated hard enough, the leak turns into a wind; and ions, the stellar wind and photochemistry provide further routes that do not need a hot exosphere.

## The exobase and the Jeans parameter

The density of an atmosphere falls roughly exponentially with height, with the scale height $H = kT/(mg)$ described on the page on [vertical structure](vertical-structure-of-planetary-atmospheres.md). The mean free path of a molecule is $\ell = 1/(n\sigma)$, with $n$ the number density and $\sigma$ the collision cross-section, so it grows as the density drops. The **exobase** is the height at which the mean free path equals the local scale height. Below it, a molecule heading upwards will almost certainly collide before it has risen one scale height; above it, in the *exosphere*, it will almost certainly not. Molecules at the exobase move on ballistic trajectories, and those moving outwards faster than the local escape speed are lost.

At the exobase radius $r_\text{exo}$, compare the gravitational energy of a molecule of mass $m$ with its thermal energy. Their ratio is the **Jeans parameter**

$$
\lambda = \frac{GMm}{kT\,r_\text{exo}} = \left(\frac{v_\text{esc}}{v_0}\right)^2,
\qquad v_\text{esc} = \sqrt{\frac{2GM}{r_\text{exo}}},\quad v_0 = \sqrt{\frac{2kT}{m}},
$$

where $M$ is the planet's mass, $T$ the exobase temperature and $v_0$ the most probable speed of the Maxwell distribution. A large $\lambda$ means that only molecules far out in the tail of the distribution can escape.

## Jeans escape

Assume the gas at the exobase has a Maxwell distribution, $f(\vec v) = n\,(\pi v_0^2)^{-3/2} e^{-v^2/v_0^2}$. The outward flux of molecules faster than $v_\text{esc}$ is the integral of $v\cos\theta\,f$ over the outward hemisphere and over speeds above $v_\text{esc}$:

$$
\Phi = \int_{v_\text{esc}}^\infty\!\int_0^{\pi/2}\!\int_0^{2\pi}
v\cos\theta\, f(v)\,v^2\sin\theta\,\dd\phi\,\dd\theta\,\dd v .
$$

The angular integrals give $\pi$. Substituting $x = v^2/v_0^2$, so that $v^3\,\dd v = \tfrac12 v_0^4 x\,\dd x$, the speed integral becomes $\tfrac12 v_0^4\int_\lambda^\infty x e^{-x}\,\dd x = \tfrac12 v_0^4(1+\lambda)e^{-\lambda}$. Collecting the factors,

$$
\Phi_\text{J} = \frac{n\,v_0}{2\sqrt\pi}\,(1+\lambda)\,e^{-\lambda}.
$$

This is the **Jeans escape** flux, in molecules per square metre per second. The exponential dominates: increasing $\lambda$ by 10 reduces the flux by a factor of about $e^{10}\approx2\times10^4$. Since $\lambda\propto m/T$, Jeans escape sorts gases by mass. Hydrogen escapes, deuterium much less so, and heavier gases essentially not at all, which is why an enhanced ratio of deuterium to hydrogen is read as a sign that a planet has lost much of its hydrogen.

![Escape flux divided by density times most probable speed, on a logarithmic scale, against exobase temperature from 500 to 2000 K for hydrogen, deuterium and helium at an exobase 500 km above Earth; the efficiency rises steeply with temperature and falls by many orders of magnitude from hydrogen to helium.](../../../figures/planetary-science/planetary-atmospheres/jeans-escape-efficiency.svg)

## A worked example: Earth's exosphere

Take Earth's mass $5.974\times10^{24}\,\mathrm{kg}$ and an exobase $500\,\mathrm{km}$ above the equatorial radius of $6378\,\mathrm{km}$, so $r_\text{exo} = 6.878\times10^6\,\mathrm{m}$, and an exobase temperature of $1000\,\mathrm{K}$. The height and temperature are representative values chosen for illustration; both vary with solar activity.

```python
import numpy as np
G, k, u = 6.674e-11, 1.381e-23, 1.661e-27
M, r = 5.974e24, (6378 + 500) * 1e3     # Earth; exobase 500 km up
T = 1000.0                                # illustrative exobase temperature, K
print(f"escape speed at exobase: {np.sqrt(2*G*M/r)/1e3:.1f} km/s")
for name, A in (("H", 1), ("D", 2), ("He", 4), ("O", 16)):
    lam = G * M * A * u / (k * T * r)
    v0 = np.sqrt(2 * k * T / (A * u))
    f = (1 + lam) * np.exp(-lam) / (2 * np.sqrt(np.pi))  # flux / (n v0)
    print(f"{name:2s} lambda={lam:5.1f}  v0={v0/1e3:4.2f} km/s  flux/(n v0)={f:.1e}")
```

```output
escape speed at exobase: 10.8 km/s
H  lambda=  7.0  v0=4.08 km/s  flux/(n v0)=2.1e-03
D  lambda= 13.9  v0=2.88 km/s  flux/(n v0)=3.7e-06
He lambda= 27.9  v0=2.04 km/s  flux/(n v0)=6.3e-12
O  lambda=111.6  v0=1.02 km/s  flux/(n v0)=1.1e-47
```

For atomic hydrogen, $\lambda = 7.0$: escape speed is $10.8\,\mathrm{km/s}$ against a most probable speed of $4.1\,\mathrm{km/s}$. If the hydrogen density at the exobase were $10^{11}\,\mathrm{m^{-3}}$ (an illustrative value), the flux would be $10^{11}\times4.08\times10^3\times2.1\times10^{-3}\approx8.6\times10^{11}\,\mathrm{m^{-2}\,s^{-1}}$. Over a sphere of radius $r_\text{exo}$ that is $5\times10^{26}$ atoms per second, under a kilogram of hydrogen per second. Atomic oxygen, sixteen times heavier, has $\lambda = 112$ and a flux smaller by more than forty orders of magnitude: Earth does not lose oxygen this way.

The same formula explains the Moon. With $0.0123$ Earth masses and a radius of $1738\,\mathrm{km}$, its surface escape speed is $2.4\,\mathrm{km/s}$, and for hydrogen at $400\,\mathrm{K}$ the Jeans parameter is about $0.85$, so hydrogen is not bound at all.

## When escape becomes a wind

The Jeans formula assumes that the exobase gas stays close to a Maxwell distribution, which requires the escaping flux to be small compared with what collisions can resupply. When $\lambda$ falls to a few, the upper atmosphere no longer sits in hydrostatic equilibrium; it expands and flows outwards as a continuous, collisional wind, much like the solar wind. This is **hydrodynamic escape**, and the transition from the Jeans regime is placed at a Jeans parameter of roughly 2 to 3.6. Such winds are expected for young planets bathed in strong extreme-ultraviolet and X-ray light, and for gas giants on close orbits. Their rate can be estimated by energy: if a fraction $\varepsilon$ of the absorbed high-energy flux $F$ lifts gas out of the potential well, the power absorbed over a cross-section $\pi R^2$ removes mass at a rate

$$
\dot M \approx \frac{\varepsilon\,\pi R^2 F}{GM/R} = \frac{\varepsilon\,\pi R^3 F}{GM},
$$

since each kilogram needs energy $GM/R$ to escape. A fast hydrogen wind can drag heavier atoms along with it, which Jeans escape cannot do.

## Non-thermal escape

Many losses do not need a hot exosphere. In *photochemical escape*, a molecular ion recombines with an electron and the energy released throws the fragments out faster than escape speed. In *charge exchange*, a fast ion captures an electron from a slow neutral and continues as a fast neutral that the magnetic field no longer holds. Atoms ionised above the exobase can be *picked up* by the electric field of the passing stellar wind and swept away, and pick-up ions crashing back into the atmosphere knock out further atoms by *sputtering*. For heavy species on small planets these processes can exceed Jeans escape by many orders of magnitude.

## Checks and misconceptions

In the limit $\lambda\to0$ the formula gives $\Phi_\text{J}\to n v_0/(2\sqrt\pi)$, the one-way thermal flux through a surface: with no gravity, every upward molecule leaves. Dimensionally, $n v_0$ is in $\mathrm{m^{-3}\,m\,s^{-1}} = \mathrm{m^{-2}\,s^{-1}}$, a flux, and $\lambda$ is a ratio of energies.

A common rule of thumb says a gas is retained if its mean speed is below a sixth of the escape speed. That is a summary of the exponential, not a law, and it uses the exobase temperature, which can be several times the surface temperature. Another error is to read a large Jeans parameter as proof that a gas is safe: for nitrogen on the Moon at $400\,\mathrm{K}$ the Jeans parameter is about 24, so Jeans escape of nitrogen is slow, and the Moon's lack of air depends on non-thermal losses, on freezing onto cold surfaces and on having little gas to start with. Finally, a magnetic field does not simply shield an atmosphere; it blocks some ion losses and opens others at the poles.

Escape links upward to the history of atmospheres: later pages on the *origin and evolution of planetary atmospheres* and the *runaway greenhouse* use it to explain why Mars lost much of its air and why Venus is dry.
