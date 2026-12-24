---
id: condensed-matter-physics/soft-matter/granular-matter
title: "Granular matter"
summary: "Collections of macroscopic particles whose dissipative interactions give jamming, avalanches and non-thermal behaviour."
prerequisites: []
tags: [condensed-matter-physics, soft-matter, granular-matter, jamming, janssen-effect, angle-of-repose]
aliases: [materia granulare, mezzi granulari, materiali granulari]
references:
  - title: "Granular material"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Granular_material"
    license: "CC-BY-SA-4.0"
    note: "Definition and 1 µm lower size limit, dissipation, gas/liquid/solid regimes, force chains, Coulomb's two angles, Janssen 1895, Brazil nut effect, clustering, Bagnold."
  - title: "Angle of repose"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Angle_of_repose"
    license: "CC-BY-SA-4.0"
    note: "Relation between the angle of repose and the friction coefficient; 34° for dry sand, 45° for wet sand."
  - title: "Random close pack"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Random_close_pack"
    license: "CC-BY-SA-4.0"
    note: "Random close packing of equal spheres near 64 %, compared with 74.05 % for the face-centred cubic lattice."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Sand, rice, coffee beans, snow, coal and the pills in a bottle are all **granular matter**: collections of solid grains big enough that thermal agitation does not move them, which interact only when they touch, through contact forces and friction that dissipate energy. The same heap of sand behaves like a solid when it stands as a pile, like a liquid when it pours out of an hourglass, and like a gas when it is shaken violently in a box. None of these states is an equilibrium phase in the thermodynamic sense, because the grains have no temperature to share. Granular physics is the study of what replaces thermodynamics when energy can only be injected from outside and is always lost in collisions.

## Why grains are not molecules

A grain is "macroscopic" when its thermal energy is negligible against any mechanical energy that matters. The usual lower limit is a size of about $1\unit{\mu m}$; below it, particles in a fluid undergo visible Brownian motion and belong to the page *Colloids*.

For a quartz sand grain of diameter $d=1\unit{mm}$ and density $2650\unit{kg/m^3}$, the mass is $m=\rho\,\tfrac{\pi}{6}d^3=1.39\times10^{-6}\unit{kg}$. Lifting it by its own diameter costs $mgd=1.36\times10^{-8}\unit{J}$, while the thermal energy at room temperature is $k_BT=4.0\times10^{-21}\unit{J}$, about $3\times10^{12}$ times smaller. A grain left on a slope therefore never hops over the next grain by thermal kicks: whatever arrangement the pile was left in stays put. This is the root of the three properties in the page's summary:

- **Non-thermal behaviour.** The grains do not explore their configurations, so Boltzmann statistics does not apply and the system keeps a memory of how it was prepared.
- **Dissipation.** In every collision part of the kinetic energy of the grains turns into heat inside them (see [inelastic collisions](../../mechanics/newtonian-dynamics/inelastic-collisions.md)). Without a supply of energy all motion stops.
- **Friction.** Grains in contact resist sliding with forces given by the laws of [static friction](../../mechanics/newtonian-dynamics/static-friction.md), so a packing can stand at many different densities and slopes.

## Granular solids: piles, force chains and silos

**Angle of repose.** A dry heap stands with a slope up to a critical angle. A grain on the surface stays put while the component of its weight down the slope is no larger than the maximum static friction, $mg\sin\theta\le\mu\,mg\cos\theta$, so the steepest stable slope satisfies

$$
\tan\theta_r = \mu ,
$$

where $\mu$ is an effective friction coefficient of the grain layer. Dry sand has $\theta_r\approx34^\circ$, which corresponds to $\mu=\tan34^\circ=0.67$. Coulomb noticed that a pile has two critical angles: the largest angle at which it stays still, and the lower angle at which it comes to rest after an avalanche. Between them the surface can be either static or flowing depending on its history.

**Force chains.** Inside a granular solid the weight is not shared evenly. It travels along chains of grains pressing on one another, while neighbouring grains carry almost nothing; photoelastic grains make these chains visible as bright lines. When the load changes, chains break and new ones form, and the material responds in sudden steps.

**The Janssen effect.** Part of the weight of grain in a tall container is carried by friction against the walls, so the pressure at the bottom stops growing with the height of the fill. H. A. Janssen described this in 1895. Consider a vertical cylinder of diameter $D$, cross-section $A=\pi D^2/4$ and perimeter $\pi D$, filled with grain of bulk density $\rho$. Let $p(z)$ be the vertical pressure at depth $z$, and make three assumptions: the horizontal pressure on the wall is a fixed fraction $Kp$ of the vertical one; wall friction is fully mobilised, so its stress is $\mu Kp$ with $\mu$ the wall friction coefficient; and $p$ is uniform across each horizontal slice.

![Left: a silo of diameter D with a thin horizontal slice of grain, acted on by its weight, the pressure from above and below, and wall friction pointing upwards. Right: vertical pressure against depth for the worked example; the Janssen curve bends over and saturates at 39 kPa, while a liquid of the same density follows a straight line.](../../../figures/condensed-matter-physics/soft-matter/janssen-silo-pressure.svg)

The figure shows the slice used in the derivation and, on the right, the result for the example below. A slice of thickness $\dd z$ is pushed down by $pA$ and by its weight $\rho gA\,\dd z$, and pushed up by $(p+\dd p)A$ from below and by the wall friction $\mu Kp\,\pi D\,\dd z$. Balancing these forces and dividing by $A\,\dd z$:

$$
\frac{\dd p}{\dd z} = \rho g - \frac{4\mu K}{D}\,p .
$$

With $p(0)=0$ at the free surface the solution is

$$
p(z) = \rho g\lambda\left(1-e^{-z/\lambda}\right), \qquad \lambda=\frac{D}{4\mu K}.
$$

Close to the surface, where $z\ll\lambda$, the exponential expands to $1-z/\lambda$ and $p\approx\rho gz$, the hydrostatic result. Deep down, $p$ saturates at $\rho g\lambda$: every additional metre of grain is carried entirely by the walls.

## Worked example: a grain silo

A silo $4\unit{m}$ in diameter is filled with grain of bulk density $800\unit{kg/m^3}$, with assumed values $\mu=0.4$ and $K=0.5$.

- **Decay length.** $\lambda=4/(4\times0.4\times0.5)=5.0\unit{m}$.
- **Saturation pressure.** $\rho g\lambda=800\times9.81\times5.0=3.92\times10^4\unit{Pa}=39\unit{kPa}$.
- **At $5\unit{m}$ depth.** $p=39.2\times(1-e^{-1})=24.8\unit{kPa}$, against $39.2\unit{kPa}$ for a liquid of the same density.
- **At $20\unit{m}$ depth.** $p=39.2\times(1-e^{-4})=38.5\unit{kPa}$, while a liquid would give $\rho gz=157\unit{kPa}$, four times more. The other three quarters of the weight press on the walls through friction, which is why silo walls, and not only their floors, must be designed for the load.

## Jamming

A loose collection of grains flows; compress it and at some density it suddenly resists shear like a solid. This is **jamming**. Equal spheres shaken or tapped until they compact no further reach a volume fraction of about $0.64$, called random close packing, well below the $0.7405$ of the best crystalline packing.

A counting argument predicts how many contacts a jammed packing needs. Take $N$ frictionless spheres in $d$ dimensions with on average $z$ contacts each. Every sphere must satisfy $d$ equations of force balance, giving $Nd$ equations. Each contact carries one unknown normal force and is shared by two spheres, giving $zN/2$ unknowns. A packing that is just rigid has as many unknowns as equations, so

$$
z = 2d ,
$$

six contacts per sphere in three dimensions. With friction each contact carries $d$ force components and each sphere must also balance $d(d-1)/2$ torque components; the same count gives $z=d+1$, four in three dimensions. Such marginally rigid packings are called isostatic.

## Granular gases

Shaken hard, grains fly about and collide like gas molecules, and one can define a **granular temperature** $T_g$ as the mean kinetic energy of the random motion per grain. It has nothing to do with the thermodynamic temperature. In each collision a fraction of order $1-e^2$ of the relative kinetic energy is lost, where $e$ is the [coefficient of restitution](../../mechanics/newtonian-dynamics/coefficient-of-restitution.md). The collision rate grows like the typical speed, $\propto T_g^{1/2}$, and the energy lost per collision like $T_g$, so a freely cooling gas obeys

$$
\frac{\dd T_g}{\dd t} = -C\,T_g^{3/2}
\quad\Rightarrow\quad
T_g(t) = \frac{T_g(0)}{\left(1+t/\tau\right)^2},
$$

with $C$ a constant proportional to $1-e^2$ and $\tau=2/(C\,T_g(0)^{1/2})$. This is Haff's law. Because dense regions collide more often and so cool faster, they become denser still: granular gases spontaneously form clusters, unlike molecular gases.

## Checks

- **Dimensions of $\lambda$.** $\mu$ and $K$ are pure numbers, so $\lambda=D/(4\mu K)$ is a length, and $\rho g\lambda$ is in $\mathrm{kg\,m^{-3}\,m\,s^{-2}\,m}=\mathrm{Pa}$.
- **Frictionless walls.** As $\mu\to0$, $\lambda\to\infty$ and $p=\rho gz$ at every depth: the liquid result returns.
- **Elastic grains.** For $e\to1$, $C\to0$ and $T_g$ stays constant, as in a molecular gas.

## Common mistakes

- **Using hydrostatics for grain in bins.** The bottom pressure in a tall silo depends on the diameter, not on the fill height.
- **Thinking shaking is heating.** Vibration gives grains kinetic energy, but they do not reach a Boltzmann distribution, and segregation such as the **Brazil nut effect**, where large pieces rise to the top of a shaken mixture, comes from the pattern of grain motion set up by the shaking, not from minimising a free energy.
- **Assuming a unique density.** The same sand can be packed at many volume fractions; its state depends on its history.
- **Taking Janssen's assumptions as exact.** The constant ratio $K$ and fully mobilised wall friction are idealisations; real silos show strong fluctuations, and the internal stresses Janssen assumed have not been measured directly.

## Connections

Granular matter draws on [static friction](../../mechanics/newtonian-dynamics/static-friction.md), [inelastic collisions](../../mechanics/newtonian-dynamics/inelastic-collisions.md) and the [coefficient of restitution](../../mechanics/newtonian-dynamics/coefficient-of-restitution.md). Its granular temperature borrows the language of the [kinetic theory of gases](../../thermodynamics/kinetic-theory-of-gases/temperature-and-molecular-kinetic-energy.md) while lacking its equilibrium. Within soft matter it is the large-particle end of a sequence that runs from *Colloids*, small enough to feel thermal motion, to *Polymers* and *Liquid crystals*, where entropy plays the leading role; jamming links all of them, since dense colloids and foams jam in much the same way as sand.
