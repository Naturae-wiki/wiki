---
id: condensed-matter-physics/soft-matter/colloids
title: "Colloids"
summary: "Suspensions of micrometer-scale particles undergoing Brownian motion, with stability set by interparticle forces."
prerequisites: []
tags: [condensed-matter-physics, soft-matter, colloids, brownian-motion, stokes-einstein, dlvo-theory]
aliases: [colloidi, sistemi colloidali, moto browniano]
references:
  - title: "Colloid"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Colloid"
    license: "CC-BY-SA-4.0"
    note: "IUPAC size range of about 1 nm to 1 micrometre, Graham 1861, examples, electrostatic and steric stabilisation, salt reducing the Debye length, sedimentation."
  - title: "Brownian motion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Brownian_motion"
    license: "CC-BY-SA-4.0"
    note: "Einstein 1905, displacement growing as the square root of time, barometric sedimentation profile and flux balance, Perrin's confirmation and 1926 Nobel Prize."
  - title: "DLVO theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/DLVO_theory"
    license: "CC-BY-SA-4.0"
    note: "Derjaguin and Landau 1941, Verwey and Overbeek 1948, van der Waals plus screened double-layer repulsion, energy barrier, primary and secondary minima."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Milk, ink, paint and fog all contain particles far larger than molecules but far too small to see, scattered through another substance. Such a mixture is a **colloid**. The particles are big enough to be treated as small solid objects, with a size, a surface and a mass, yet small enough that the molecules around them knock them about visibly. Under a microscope a micrometre bead in water never sits still: it jitters along a random path, the **Brownian motion** whose explanation by Einstein in 1905 helped convince physicists that molecules are real. Two questions organise the physics of colloids. How fast do the particles wander and settle, which is a matter of thermal motion against friction and gravity? And why do they not simply stick together and sink, which is a matter of the forces between their surfaces? The answers make colloids a laboratory in which statistical mechanics can be watched particle by particle.

## What counts as a colloid

The term was coined by Thomas Graham in 1861. Today a colloidal particle is one with at least one dimension roughly between $1\unit{nm}$ and $1\unit{\mu m}$, the range adopted by IUPAC; the limits are not sharp, and suspensions of particles a few micrometres across behave in much the same way. Below the range a particle is just a large molecule in solution; well above it gravity wins and the particles settle in minutes. The dispersed phase and the medium can each be solid, liquid or gas: a **sol** is solid particles in a liquid (pigmented ink), an **emulsion** is droplets in another liquid (milk), an **aerosol** is particles or droplets in a gas (fog). Colloids scatter light, which is why milk is white and a laser beam is visible through fog; this is the Tyndall effect.

## Brownian motion and the Stokes-Einstein relation

A particle of radius $a$ moving at speed $v$ through a liquid of viscosity $\eta$ feels the Stokes [drag force](../../mechanics/newtonian-dynamics/drag-forces.md) $\zeta v$, with friction coefficient $\zeta=6\pi\eta a$. At the same time it receives random kicks from the molecules. The kicks drive it around and the drag slows it down; the balance is a random walk, and its spreading is measured by a diffusion coefficient $D$, through the mean square displacement in three dimensions

$$
\langle r^2(t)\rangle=6Dt
$$

(or $2Dt$ along one axis), as for any solution of the diffusion equation, which has the same form as the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md). The **Stokes-Einstein relation** links $D$ to the friction:

$$
D=\frac{k_BT}{\zeta}=\frac{k_BT}{6\pi\eta a},
$$

where $k_B$ is Boltzmann's constant and $T$ the absolute temperature. $D$ is in $\mathrm{m^2/s}$.

**Derivation from sedimentation equilibrium.** Put the suspension in a gravitational field $g$. A particle of volume $V_p$ and density $\rho_p$ in a liquid of density $\rho_l$ has buoyant weight $m_bg$, with $m_b=V_p(\rho_p-\rho_l)$.

1. *Drift.* The particle sinks at the terminal speed at which drag balances weight, $v_s=m_bg/\zeta$. A number density $n(z)$ at height $z$ therefore carries a downward flux $n\,v_s$.
2. *Diffusion.* By Fick's law, a density gradient carries a flux $-D\,\dd n/\dd z$ upward when $n$ falls with height.
3. *Equilibrium.* At equilibrium the net flux is zero, so $D\,\dd n/\dd z=-n\,m_bg/\zeta$, which gives $n(z)=n(0)\,e^{-m_bgz\,/(\zeta D)}$.
4. *Boltzmann.* The particles are in thermal equilibrium, so their density must also follow the Boltzmann factor for potential energy $m_bgz$: $n(z)=n(0)\,e^{-m_bgz/(k_BT)}$.

Comparing the two exponents gives $\zeta D=k_BT$. The relation is a special case of a general rule: the same molecular collisions cause both the random kicks and the friction, so the size of fluctuations and the size of dissipation are tied together. The decay length of the profile, $\ell_g=k_BT/(m_bg)$, is the **gravitational length**: particles stay suspended over heights of order $\ell_g$. Experiments on such profiles and on Brownian displacements, by Jean Perrin and others from 1908 onward, confirmed Einstein's predictions; Perrin received the 1926 Nobel Prize in Physics for this work on the discontinuous structure of matter.

## Forces between particles: DLVO theory

Any two particles of the same material in a liquid attract through the **van der Waals** force, which comes from correlated fluctuations of their electrons. For two spheres of radius $a$ at a surface-to-surface gap $h\ll a$, the interaction energy is

$$
V_\text{vdW}(h)=-\frac{Aa}{12h},
$$

where the **Hamaker constant** $A$, an energy, depends on the materials of the particles and of the liquid. Left alone, this attraction makes particles that touch stick irreversibly. A suspension of bare particles therefore **aggregates** and settles.

Particles in water usually carry a surface charge. Ions of opposite charge in the water gather near each surface and form a diffuse cloud, the electric double layer, whose thickness is the [Debye length](../../plasma-physics/basic-concepts/debye-length.md). For a salt of singly charged ions at number density $n$ each,

$$
\lambda_D=\sqrt{\frac{\varepsilon_0\varepsilon_rk_BT}{2ne^2}},
$$

with $\varepsilon_r$ the relative permittivity of water and $e$ the elementary charge; the factor 2 counts both ion species. When two double layers overlap, the extra ions between the surfaces push them apart. For weak overlap and a low surface potential $\psi_0$, the repulsion between two spheres is

$$
V_\text{el}(h)\approx2\pi\varepsilon_0\varepsilon_ra\psi_0^2\,e^{-h/\lambda_D}.
$$

The theory of Derjaguin and Landau (1941) and of Verwey and Overbeek (1948), known as **DLVO theory**, simply adds the two: $V=V_\text{vdW}+V_\text{el}$. The power law always wins at very short range, giving a deep **primary minimum** at contact. At gaps of a few Debye lengths the exponential can dominate, producing an **energy barrier**. Further out the slower power law takes over again and may leave a shallow **secondary minimum**.

![DLVO interaction energy, in units of kBT, between two spheres of radius 100 nm in water against the gap between their surfaces, for a 1:1 salt at 1, 10 and 100 mM. Adding salt shortens the Debye length and lowers the barrier from about 44 kBT to about 4 kBT; at 100 mM a shallow secondary minimum appears.](../../../figures/condensed-matter-physics/soft-matter/dlvo-interaction.svg)

Whether a suspension is stable depends on the height of the barrier compared with $k_BT$, because two particles colliding by Brownian motion must climb it to reach contact. The chance of crossing goes roughly as $e^{-V_\text{max}/k_BT}$. Adding salt shortens $\lambda_D$, lowers the barrier, and makes the colloid coagulate. A second way to stabilise particles is **steric**: a layer of adsorbed or grafted polymer keeps the surfaces apart.

## Worked examples

**Diffusion.** A bead of radius $a=0.50\unit{\mu m}$ in water at $25\unit{^\circ C}$, where $\eta=0.89\times10^{-3}\unit{Pa\,s}$:

- $D=\dfrac{1.381\times10^{-23}\times298}{6\pi\times0.89\times10^{-3}\times0.50\times10^{-6}}=4.9\times10^{-13}\unit{m^2/s}$.
- In one second its root mean square displacement along one axis is $\sqrt{2D\times1\unit{s}}=0.99\unit{\mu m}$, about its own diameter: clearly visible under a microscope.
- To wander $10\unit{\mu m}$ in three dimensions takes about $(10^{-5})^2/(6D)=34\unit{s}$. Diffusion is fast over a particle size, slow over larger distances.

**Settling.** For the same size, compare polystyrene ($\rho_p=1050\unit{kg/m^3}$) and a denser particle with $\rho_p=2000\unit{kg/m^3}$, in water of density $997\unit{kg/m^3}$. The buoyant masses are $V_p\Delta\rho$ with $V_p=\frac{4}{3}\pi a^3=5.2\times10^{-19}\unit{m^3}$. The gravitational lengths come out as $\ell_g=15\unit{\mu m}$ and $0.80\unit{\mu m}$, and the settling speeds $v_s=m_bg/\zeta$ as $0.032\unit{\mu m/s}$ and $0.61\unit{\mu m/s}$. The nearly density-matched polystyrene stays spread over a visible height; the denser particles form a layer only a few diameters thick at the bottom.

**Stability.** For spheres of radius $100\unit{nm}$ with $\psi_0=25\unit{mV}$, an assumed Hamaker constant $A=1.0\times10^{-20}\unit{J}$ and $\varepsilon_r=78.5$, the Debye length is $9.6\unit{nm}$ at $1\unit{mM}$ salt, $3.0\unit{nm}$ at $10\unit{mM}$ and $0.96\unit{nm}$ at $100\unit{mM}$. The barrier heights in the figure are about $44$, $28$ and $4\,k_BT$. The Boltzmann factors $e^{-28}\approx7\times10^{-13}$ and $e^{-4}\approx0.02$ show the change: at $10\unit{mM}$ almost no collision leads to sticking, at $100\unit{mM}$ a few in a hundred do, and the suspension aggregates within a short time.

## Checks

- **Dimensions.** $k_BT$ is in $\mathrm{J}=\mathrm{N\,m}$ and $\eta a$ in $\mathrm{Pa\,s\,m}=\mathrm{N\,s/m}$, so $k_BT/(6\pi\eta a)$ is in $\mathrm{m^2/s}$. $Aa/h$ and $\varepsilon_0\varepsilon_ra\psi_0^2$ are both energies ($\mathrm{F\,V^2}=\mathrm{J}$).
- **Limits.** Large particles or very viscous liquids have $D\to0$ and stop wandering. As $T\to0$ the gravitational length vanishes and everything settles. With no salt $\lambda_D\to\infty$ and the repulsion becomes long-ranged.
- **Validity.** The formulas for $V$ assume $h\ll a$ and continuum surfaces, so the barrier values at gaps of about $1\unit{nm}$ are only estimates. Stokes drag assumes slow flow, which holds easily: the Reynolds number of the settling particles is below $10^{-6}$.

## Common mistakes

- **"Brownian motion is caused by convection or by the particles swimming."** It is the thermal agitation of the liquid's molecules, and it never stops in equilibrium.
- **Using the root mean square velocity.** The displacement grows as $\sqrt t$, so an average "speed" computed from it depends on the time interval chosen and has no fixed meaning.
- **"Charged particles repel, so they are always stable."** The repulsion is screened; with enough salt the van der Waals attraction wins.
- **Ignoring the barrier height scale.** Stability depends on $V_\text{max}/k_BT$, not on whether a barrier exists at all.

## Connections

The Debye length here is the same as in a *plasma*, with the permittivity of water in place of $\varepsilon_0$. The diffusion of colloids is the physical example behind [stochastic processes](../../probability-and-statistics/stochastic-processes/stochastic-processes.md) and the diffusion equation, and the sedimentation profile is a direct application of the Boltzmann distribution. The page on *Polymers* describes the chains used for steric stabilisation, and the pages on *Gels* and *Liquid crystals* treat other soft materials whose behaviour is set by $k_BT$.
