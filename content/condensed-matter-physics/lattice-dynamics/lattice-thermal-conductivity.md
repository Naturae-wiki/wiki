---
id: condensed-matter-physics/lattice-dynamics/lattice-thermal-conductivity
title: Lattice thermal conductivity
summary: Heat transport by phonons, limited by umklapp and defect scattering, and its temperature dependence.
prerequisites:
  - condensed-matter-physics/lattice-dynamics/anharmonicity
  - condensed-matter-physics/lattice-dynamics/lattice-heat-capacity
tags: [condensed-matter, thermal-conductivity, phonons, umklapp, transport]
aliases: [conducibilità termica reticolare, conducibilità termica dei fononi]
references:
  - title: Thermal conductivity and resistivity
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Thermal_conductivity_and_resistivity
    license: CC-BY-SA-4.0
    note: Checked the T-cubed law and the role of the surface in the cold, the 1/T law when warm, the need for umklapp, the fourth-power law for defects, and the values for copper and diamond.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Heat one end of a rod of silicon and the other end warms up too. Silicon has very few free electrons, so the heat must be carried by the vibrations of the lattice. A sound pulse would cross a rod of ten centimetres in some twenty microseconds, yet the far end takes about a minute to warm up. The phonons that carry the heat move at the speed of sound, but not in straight lines: something keeps changing their direction. How well a crystal conducts heat depends on how far a phonon travels before this happens. In a pure crystal the distance runs from below a micrometre at room temperature to the full width of the sample near absolute zero.

## The idea in words

Think of the [phonons](phonons.md) as a gas in a box, the crystal. Where the crystal is hot, there are more phonons. They wander, and more of them cross from the hot side to the cold side than the other way. The flow of heat is large if each region stores much thermal energy, if the phonons are fast, and if they go far between collisions.

Three things stop them. In a warm crystal they collide with *one another*, because of [anharmonicity](anharmonicity.md). In a cooler one there are few phonons, and they are deflected mainly by *defects*, which include atoms of a different isotope. In a very cold and pure crystal they meet nothing until they reach the *surface*. This gives the conductivity a characteristic shape: it rises from zero with temperature, passes a maximum, and falls.

There is one surprise. Not every collision between phonons obstructs the heat. A normal collision passes the flow on; only an umklapp collision can destroy it.

## Precise statement

In a temperature gradient along $z$ the heat current density $j$, in $\mathrm{W/m^2}$, is given by [Fourier's law](../../thermodynamics/temperature-and-heat/thermal-conduction.md):

$$
j = -\kappa\,\frac{\dd T}{\dd z} ,
$$

where $\kappa$ is the **thermal conductivity**, in $\mathrm{W/(m\,K)}$. If the mode $i$ of the crystal has group velocity $\vec v_i$, contributes $c_i$ to the heat capacity, and returns to equilibrium in a **relaxation time** $\tau_i$, the lattice part in a cubic crystal of volume $V$ is

$$
\kappa = \frac1{3V}\sum_ic_i\,v_i^2\,\tau_i .
$$

When a single speed $v$ and a single **mean free path** $\ell = v\tau$ are enough, this is the kinetic formula

$$
\kappa = \tfrac13\,C\,v\,\ell ,
$$

with $C$ the heat capacity per unit volume of the phonons that move. If several independent mechanisms act on the same mode, their rates add: $1/\tau = 1/\tau_\text{surface}+1/\tau_\text{defects}+1/\tau_\text{umklapp}$.

## Derivation

Let $n_i$ be the mean number of phonons in mode $i$, and $n_i^0(T) = 1/(e^{\hbar\omega_i/k_\text{B}T}-1)$ its equilibrium value at temperature $T$, with $\omega_i$ the angular frequency and $k_\text{B}$ the Boltzmann constant. In a steady state two effects balance. Phonons arriving from places with another temperature change $n_i$ at the rate $-v_{iz}\,\partial n_i/\partial z$. Collisions bring it back at the rate $-(n_i-n_i^0)/\tau_i$, which defines $\tau_i$. For a small gradient we may use $n_i^0$ in the first term:

$$
n_i-n_i^0 = -\tau_iv_{iz}\,\frac{\partial n_i^0}{\partial T}\,\frac{\dd T}{\dd z} .
$$

Each phonon carries energy $\hbar\omega_i$ at velocity $v_{iz}$. The equilibrium part gives no current, because the modes $\vec k$ and $-\vec k$ cancel. The rest is

$$
j = \frac1V\sum_i\hbar\omega_iv_{iz}(n_i-n_i^0) = -\left[\frac1V\sum_i\hbar\omega_i\frac{\partial n_i^0}{\partial T}\,v_{iz}^2\,\tau_i\right]\frac{\dd T}{\dd z} .
$$

The factor $\hbar\omega_i\,\partial n_i^0/\partial T$ is the heat capacity $c_i$ of the mode, and in a cubic crystal $v_{iz}^2$ averages to $v_i^2/3$. The bracket is $\kappa$.

**Why normal processes are not enough.** Consider the distribution

$$
n_{\vec ks} = \frac1{e^{(\hbar\omega_s-\hbar\vec k\cdot\vec u)/k_\text{B}T}-1} ,
$$

where $s$ is the branch and $\vec u$ a constant velocity. It describes phonons drifting together, and it carries heat along $\vec u$. For the merger of phonons 1 and 2 into 3, the forward and reverse rates are in the ratio

$$
\frac{n_1n_2(n_3+1)}{(n_1+1)(n_2+1)n_3} .
$$

For our distribution $n/(n+1) = e^{-(\hbar\omega-\hbar\vec k\cdot\vec u)/k_\text{B}T}$. Energy conservation cancels the frequencies, and the ratio is $e^{\hbar(\vec k_1+\vec k_2-\vec k_3)\cdot\vec u/k_\text{B}T} = e^{\hbar\vec G\cdot\vec u/k_\text{B}T}$. For normal processes $\vec G = 0$, the two rates are equal, and the drift goes on for ever *without* a temperature gradient. An infinite perfect crystal with only normal processes would have infinite conductivity. Umklapp processes, with $\vec G\ne0$, bring the drift to rest.

## Temperature dependence

**High temperature.** Every mode is active and $C$ is nearly constant. The collision rate of a phonon is proportional to $T$, as shown on the page on [anharmonicity](anharmonicity.md). So $\ell\propto1/T$ and

$$
\kappa\propto\frac1T .
$$

Measured conductivities often fall somewhat faster.

**Intermediate temperature.** For an umklapp merger, $\vec k_1+\vec k_2$ must leave the first Brillouin zone, so at least one of the two vectors must reach half-way to its boundary. Such a phonon has an energy of the order of half the maximum, $\tfrac12k_\text{B}\theta_\text{D}$, where $\theta_\text{D}$ is the Debye temperature of the [heat capacity](lattice-heat-capacity.md). Their number falls as $e^{-\theta_\text{D}/bT}$, with $b$ about $2$ to $3$. On cooling, the umklapp rate collapses and $\kappa$ rises steeply. The rise ends when defects or the surface take over. A defect much smaller than the wavelength scatters lattice waves at a rate proportional to $\omega^4$, as small particles scatter light, so it stops phonons of high frequency and lets those of low frequency pass.

**Low temperature.** Only long waves remain. Defects and umklapp hardly affect them, and $\ell$ is limited by the width $D$ of the sample if its surface scatters phonons in all directions. Then

$$
\kappa\approx\tfrac13\,C\,v\,D\propto T^3 .
$$

The conductivity of the *material* now depends on the size of the *sample*.

## Worked example: silicon

Silicon has $4.99\times10^{28}$ atoms per cubic metre, two per primitive cell, and $\theta_\text{D}\approx645\unit K$. This corresponds to an average speed of sound $v = 5.88\times10^3\unit{m/s}$. Optical phonons move slowly, so we count only the acoustic modes, with a Debye spectrum cut at $645/2^{1/3} = 512\unit K$.

**At $300\unit K$.** The acoustic modes have $C = 8.98\times10^5\unit{J/(m^3\,K)}$. The conductivity is about $148\unit{W/(m\,K)}$. Hence

$$
\ell = \frac{3\kappa}{Cv} = \frac{3\times148}{8.98\times10^5\times5883} = 8.4\times10^{-8}\unit m ,
$$

or $84\unit{nm}$, some $360$ interatomic distances. This is an average. Phonons of low frequency go much farther than those of high frequency, so a film of silicon conducts less well than a block even when it is thicker than $84\unit{nm}$.

**At $2\unit K$.** In a rod of width $D = 5\unit{mm}$, $C = 4.81\unit{J/(m^3\,K)}$ and $\kappa\approx\tfrac13\times4.81\times5883\times0.005 = 47\unit{W/(m\,K)}$. The heat capacity is $190{,}000$ times smaller than at room temperature, yet the conductivity is only $3$ times smaller, because the free path is $60{,}000$ times longer.

**In between.** The figure shows the sum over modes with three rates: $v/D$ for the surface, $A\omega^4$ for isotopes, and $B\omega^2Te^{-512\unit K/3T}$ for umklapp. Natural silicon is $92\%$ $^{28}\mathrm{Si}$ with some $^{29}\mathrm{Si}$ and $^{30}\mathrm{Si}$. The random masses give $A = 1.57\times10^{-45}\unit{s^3}$ by calculation. The constant $B = 2.8\times10^{-19}\unit{s/K}$ is adjusted to give $148\unit{W/(m\,K)}$ at $300\unit K$.

![Left: calculated conductivity of silicon rods. All curves rise as the cube of the temperature, pass a maximum near 20 to 35 K and merge when warm. A thinner rod, dashed, conducts less in the cold; a crystal of one isotope, dotted, has a much higher maximum. Right: rates of the three mechanisms in the 5 mm rod for phonons of energy three times the thermal energy, drawn up to the highest acoustic frequency](../../../figures/condensed-matter-physics/lattice-dynamics/silicon-thermal-conductivity-model.svg)

In the model the maximum for the $5\unit{mm}$ rod is about $7\times10^3\unit{W/(m\,K)}$ at $27\unit K$, many times the room-temperature conductivity of copper, $400\unit{W/(m\,K)}$. Removing the isotopes raises the maximum to about $4\times10^4\unit{W/(m\,K)}$, but the value at $300\unit K$ only by $4\%$. Such a model is good for trends. Its maximum should be trusted only as an order of magnitude, because one speed and one fitted constant stand for all branches.

## Checks

**Dimensions.** $Cv\ell$ has units $\mathrm{J\,m^{-3}\,K^{-1}\cdot m\,s^{-1}\cdot m} = \mathrm{W/(m\,K)}$. In the rates, $A\omega^4$ is $\mathrm{s^3\,s^{-4}}$ and $B\omega^2T$ is $\mathrm{s\,K^{-1}\,s^{-2}\,K}$, both $\mathrm{s^{-1}}$.

**Harmonic limit.** With no anharmonicity, no defects and no surface, every $\tau_i$ is infinite and so is $\kappa$. A finite conductivity is a sign that the crystal is not harmonic, not perfect or not infinite.

**High-temperature slope.** Between $300$ and $600\unit K$ the model gives $\kappa\propto T^{-1.3}$. It is steeper than $1/T$ because the factor $e^{-512\unit K/3T}$ still grows in this range; it tends to $1$ only for $T\gg170\unit K$.

## Common mistakes and limits

- **Saying that heat travels at the speed of sound.** Each phonon does, but the energy diffuses. The time to cross a length $L$ grows as $L^2$ once $L\gg\ell$.
- **Counting all phonon collisions as resistance.** Normal processes have no direct effect. They matter indirectly, by moving energy from phonons of low frequency to those of high frequency, which are more easily stopped. Adding their rate to $1/\tau$ as if they were umklapp gives too low a conductivity.
- **Assuming that good heat conductors are metals.** In metals electrons carry most of the heat. Yet diamond, an insulator, conducts heat better than copper at room temperature: its light atoms and stiff bonds give a high speed of sound and a high $\theta_\text{D}$, so umklapp processes are rare.
- **Using a mean free path shorter than the distance between atoms.** The picture of a gas of phonons then fails. This happens in glasses, whose conductivity is low and *increases* with temperature.
- **Taking $\tau$ as exact.** The relaxation time replaces a system of coupled equations, one for each mode. Precise work solves these with computed interatomic forces.

## Connections

The page joins the storage of heat, from [lattice heat capacity](lattice-heat-capacity.md), with the collisions of [anharmonicity](anharmonicity.md). The formula $\tfrac13Cv\ell$ is that of a gas, whose [mean free path](../../thermodynamics/kinetic-theory-of-gases/mean-free-path-of-gas-molecules.md) is set by collisions between molecules. There is one difference. Collisions in a gas conserve momentum and still limit the conduction of heat, because a gas drifting as a whole is a flow of matter, which is not counted as conduction. A drift of phonons moves no matter, and all its energy counts. The balance between drift and collisions used here is a case of the *Boltzmann equation*. A low lattice conductivity is what one wants in [thermoelectric](../../thermodynamics/irreversible-thermodynamics/thermoelectric-effects.md) materials.
