---
id: astrophysics/stars/stellar-structure
title: Stellar structure
summary: The overall picture of a star as a self-gravitating gaseous sphere in which gravity is balanced by pressure.
prerequisites: []
tags: [stars, hydrostatic-equilibrium, virial-theorem, sun]
aliases: [struttura stellare]
references:
  - title: Stellar structure
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Stellar_structure
    license: CC-BY-SA-4.0
    note: The four structure equations, their assumptions and boundary conditions; radiative and convective zones by stellar mass.
  - title: Sun
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Sun
    license: CC-BY-SA-4.0
    note: Solar mass, radius, luminosity, mean density, central temperature and density, extent of core and zones.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A star is a ball of hot gas held together by its own gravity. Every layer is pulled towards the centre by the mass beneath it, and every layer is held up by the pressure of the gas below, which is higher than the pressure above. Because the weight of all the overlying layers adds up, the pressure, and with it the density and temperature, must rise steeply towards the centre. In the core the temperature is high enough for nuclear fusion, and the energy released leaks slowly outwards and is radiated from the surface. The picture to keep in mind is a balance on two levels: a mechanical balance between gravity and pressure, kept up on a timescale of hours, and an energy balance between what the core produces and what the surface loses, kept up over billions of years. Almost everything about a star's size, temperature and lifetime follows from these two balances.

## The structure equations

For a star that is spherical, not rotating fast and changing slowly, every quantity depends only on the distance $r$ from the centre. Let $\rho(r)$ be the density (in $\mathrm{kg/m^3}$), $P(r)$ the pressure (in $\mathrm{Pa}$), $m(r)$ the mass inside radius $r$ and $G=6.674\times10^{-11}\unit{N\,m^2/kg^2}$ the gravitational constant. Then

$$
\frac{\dd m}{\dd r}=4\pi r^2\rho,\qquad
\frac{\dd P}{\dd r}=-\frac{G\,m(r)\,\rho}{r^2}.
$$

The first is mass continuity: a shell of thickness $\dd r$ has volume $4\pi r^2\dd r$. The second is **hydrostatic equilibrium**. To close them one needs an equation of state; for most stars an [ideal gas](../../thermodynamics/temperature-and-heat/ideal-gas-law.md) is good, $P=\rho k_\text{B}T/(\mu m_\text{u})$, with $k_\text{B}$ the Boltzmann constant, $m_\text{u}$ the atomic mass unit and $\mu$ the mean mass per particle in units of $m_\text{u}$ (about $0.6$ for ionised gas of solar composition). Two more equations describe the energy: the luminosity $L(r)$ crossing radius $r$ grows with the energy released per unit mass and time, $\dd L/\dd r=4\pi r^2\rho\,\varepsilon$, and the temperature gradient is set by how the energy is carried, by radiation or by convection. The boundary conditions are $m=0$ and $L=0$ at the centre and $P\approx0$ at the surface, where $m=M$. Together these are the *stellar equilibrium equations*, treated in detail on their own page.

## Deriving hydrostatic equilibrium

Take a small slab of a shell at radius $r$, with area $A$ and thickness $\dd r$, so its mass is $\rho A\,\dd r$. By the [shell theorem](../../mechanics/gravitation-and-central-forces/shell-theorem.md), the matter outside $r$ exerts no net pull, and the matter inside acts as a point mass $m(r)$ at the centre, so the slab's weight is $G\,m(r)\,\rho A\,\dd r/r^2$, directed inwards. The gas below pushes outwards with force $P(r)A$; the gas above pushes inwards with $P(r+\dd r)A$. If the slab is not accelerating,

$$
P(r)A-P(r+\dd r)A-\frac{G\,m\,\rho A\,\dd r}{r^2}=0 ,
$$

and dividing by $A\,\dd r$ gives $\dd P/\dd r=-Gm\rho/r^2$. Dimensional check: $Gm\rho/r^2$ has units $\mathrm{(m/s^2)(kg/m^3)}=\mathrm{Pa/m}$, the same as a pressure gradient.

A useful consequence follows without knowing $\rho(r)$. Differentiating $Gm^2/(8\pi r^4)$ and using both equations,

$$
\frac{\dd}{\dd r}\left(P+\frac{Gm^2}{8\pi r^4}\right)=-\frac{Gm\rho}{r^2}+\frac{Gm\rho}{r^2}-\frac{Gm^2}{2\pi r^5}=-\frac{Gm^2}{2\pi r^5}<0 .
$$

The bracket therefore decreases outwards. Near the centre $m\propto r^3$, so the second term vanishes at $r=0$; at the surface $P=0$. Hence the central pressure obeys $P_\text{c}>GM^2/(8\pi R^4)$ for any star in hydrostatic equilibrium.

## The virial theorem and the temperature of a star

Multiplying hydrostatic equilibrium by $4\pi r^3$ and integrating from centre to surface, the left side becomes, after integrating by parts, $-3\int P\,\dd V$, and the right side is the gravitational potential energy $\Omega=-\int Gm\,\dd m/r$. For an ideal monatomic gas $\int P\,\dd V=\tfrac23U$, where $U$ is the total thermal energy, so

$$
2U+\Omega=0 .
$$

This is the virial theorem for a star. For a sphere of uniform density $\Omega=-\tfrac35GM^2/R$. Writing $U=\tfrac32(M/\mu m_\text{u})k_\text{B}\bar T$ for a mean temperature $\bar T$ gives

$$
k_\text{B}\bar T\approx\frac{G M\mu m_\text{u}}{5R}.
$$

The theorem also explains a striking property: a star that loses energy contracts and heats up, since the total energy $U+\Omega=-U$ falls when $U$ rises. Stars have, in effect, a negative heat capacity, which is what stabilises nuclear burning in their cores.

## Worked example: the Sun

Take $M=1.989\times10^{30}\unit{kg}$, $R=6.96\times10^{8}\unit{m}$ and $L=3.83\times10^{26}\unit{W}$.

- **Mean density:** $\bar\rho=M/(\tfrac43\pi R^3)=1.41\times10^{3}\unit{kg/m^3}$, about 1.4 times the density of water.
- **Central pressure:** $GM^2/R^4=1.13\times10^{15}\unit{Pa}$, so $P_\text{c}>1.13\times10^{15}/8\pi\approx4.5\times10^{13}\unit{Pa}$, over four hundred million atmospheres as a strict minimum.
- **Mean temperature:** with $\mu=0.6$, $k_\text{B}\bar T\approx6.674\times10^{-11}\times1.989\times10^{30}\times0.6\times1.66\times10^{-27}/(5\times6.96\times10^8)$, so $\bar T\approx2.8\times10^{6}\unit{K}$. A star must be millions of kelvins inside simply to hold itself up; the measured surface temperature, about $5\,800\unit{K}$, says nothing about this.

A better model treats the Sun as a polytrope of index 3, a gas sphere with $P\propto\rho^{4/3}$, which Eddington used as a standard model. Solving its structure numerically (the figure) gives $\rho_\text{c}=54.2\,\bar\rho=7.6\times10^4\unit{kg/m^3}$, $P_\text{c}=11.05\,GM^2/R^4=1.2\times10^{16}\unit{Pa}$ and, from the ideal gas law, $T_\text{c}\approx1.2\times10^7\unit{K}$. Detailed solar models give about $1.5\times10^5\unit{kg/m^3}$ and $1.57\times10^7\unit{K}$: the simple model is within a factor of two.

![Density, pressure and temperature as fractions of their central values, and the fraction of the mass inside radius $r$, for an $n=3$ polytrope. Half the mass lies within about 0.3 of the radius, and 90 percent within half the radius](../../../figures/astrophysics/stars/polytrope-n3-profiles.svg)

## Three timescales

How fast a star can respond depends on which balance is disturbed.

- **Dynamical**, $t_\text{dyn}\sim(G\bar\rho)^{-1/2}$: the free-fall time if pressure vanished. For the Sun, $(6.674\times10^{-11}\times1.41\times10^3)^{-1/2}\approx3.3\times10^3\unit{s}$, about an hour. Since the Sun has stayed nearly steady over geological time, it is in hydrostatic equilibrium to extraordinary accuracy.
- **Thermal (Kelvin-Helmholtz)**, $t_\text{KH}\sim GM^2/(RL)\approx3\times10^7$ years: how long the Sun could shine on gravitational contraction alone.
- **Nuclear**, $t_\text{nuc}\sim0.007\times0.1\,Mc^2/L\approx10^{10}$ years: fusing hydrogen to helium releases 0.7 percent of the rest energy, and about a tenth of the Sun's hydrogen burns before the core runs out.

The ordering $t_\text{dyn}\ll t_\text{KH}\ll t_\text{nuc}$ is why a star can be modelled as a sequence of equilibrium states.

## Common mistakes and limits

- **Assuming uniform density.** It sets the scale but not the profile: in the Sun the centre is about a hundred times denser than average, and most of the mass sits in the inner half of the radius.
- **Confusing surface and interior temperature.** The photosphere is at a few thousand kelvins; the virial theorem forces millions inside.
- **Thinking fusion holds the star up.** Pressure does; fusion only replaces the energy lost at the surface. A star without fusion still stands, and slowly contracts.
- **Mixing up polytropes.** The stellar polytrope relates $P$ and $\rho$ through the star; it is not a [polytropic process](../../thermodynamics/first-law/polytropic-process.md) of a fixed parcel of gas, although the mathematics is similar.
- **Forgetting the assumptions.** Fast rotation, strong magnetic fields, rapid evolution (pulsations, collapse) and degenerate matter, as in white dwarfs, all need more than the ideal gas in static balance.

## Connections

The page uses [universal gravitation](../../mechanics/gravitation-and-central-forces/universal-gravitation.md), the [shell theorem](../../mechanics/gravitation-and-central-forces/shell-theorem.md) and the [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md). The full set of four equations, with radiative and convective transport, is on the *stellar equilibrium equations* page, and the thin outer layer from which light escapes is the subject of *stellar atmospheres*. Later pages on *nuclear fusion in stars*, the *main sequence* and *stellar evolution* follow what happens when the energy balance shifts.
