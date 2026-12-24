---
id: statistical-mechanics/canonical-and-grand-canonical-ensembles/equipartition-theorem
title: Equipartition theorem
summary: Each quadratic degree of freedom contributes half the Boltzmann constant times temperature to the mean energy.
prerequisites: [statistical-mechanics/canonical-and-grand-canonical-ensembles/partition-function]
tags: [statistical-mechanics, equipartition, heat-capacity, classical-limit]
aliases: [teorema di equipartizione dell'energia, equipartizione dell'energia]
references:
  - title: Equipartition theorem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Equipartition_theorem
    license: CC-BY-SA-4.0
    note: Checked the quadratic and power-law statements, the relativistic gas, the 1859 and 1876 dates, the quantum failures and the need for energy exchange between modes.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

At a given temperature, how much energy does a molecule carry in its motion along $x$, in its rotation, or in the stretching of a bond? Classical statistical mechanics gives a strikingly uniform answer: every term of the energy that is quadratic in a coordinate or a momentum holds $\tfrac12k_\text{B}T$ on average, whatever its mass, moment of inertia or stiffness. This page proves the theorem, generalizes it to other forms of energy, and shows where quantum mechanics limits it.

## The idea in words

Consider two springs in contact with the same heat bath, one stiff and one soft. For a given displacement the stiff spring stores more energy, so one might expect it to hold more thermal energy. However, large displacements of the stiff spring are also less probable, because the Boltzmann factor penalizes them. The two effects cancel exactly. The stiff spring makes small excursions, the soft one large excursions, and the mean energies agree.

The figure shows this on the left. The two distributions have different widths, but if positions were measured in units of each spring's own thermal width the curves would coincide. The mean energy depends only on the *shape* of the energy function, here a parabola, and not on its scale.

The result grew out of the kinetic theory of gases. Maxwell argued in 1859 that energy is shared equally between translation and rotation, and Boltzmann extended the principle in 1876.

![Left: position distributions of a stiff spring (dashed) and a soft spring (solid) at the same temperature; the widths differ but the mean potential energies are equal. Right: for a quantum oscillator the thermal energy above the ground state (solid) and the heat capacity (dashed), relative to the classical values, drop to zero when kT is small compared with the level spacing ħω. In the labels k is the Boltzmann constant](../../../figures/statistical-mechanics/canonical-and-grand-canonical-ensembles/equipartition-and-freezing.svg)

## Precise statement

Consider a classical system with Hamiltonian $H$, in equilibrium in the [canonical ensemble](partition-function.md) at absolute temperature $T$. Let $x_1,x_2,\dots$ denote all its coordinates and momenta. The general theorem states

$$
\left\langle x_m\frac{\partial H}{\partial x_n}\right\rangle = \delta_{mn}\,k_\text{B}T
$$

where $k_\text{B}$ is the Boltzmann constant, angle brackets denote the ensemble average, and $\delta_{mn}$ is $1$ if $m = n$ and $0$ otherwise. It holds when each variable runs over a range at whose ends the Boltzmann factor vanishes, as explained below.

The familiar form is a special case. If the energy contains a term $a x_n^2$, with $a>0$ independent of $x_n$, and $x_n$ appears nowhere else, then

$$
\langle a x_n^2\rangle = \tfrac12k_\text{B}T
$$

Each such term is called a **quadratic degree of freedom**. A system whose energy is a sum of $f$ of them has mean energy $U = \tfrac f2k_\text{B}T$ and constant heat capacity $C = \tfrac f2k_\text{B}$.

## Derivation

Write the average as a ratio of phase-space integrals. The factors $h$ and $N!$ of the partition function cancel between numerator and denominator:

$$
\left\langle x_m\frac{\partial H}{\partial x_n}\right\rangle = \frac{\int x_m\,\frac{\partial H}{\partial x_n}\,e^{-\beta H}\,\dd\Gamma}{\int e^{-\beta H}\,\dd\Gamma},\qquad \beta = \frac{1}{k_\text{B}T}
$$

Here $\dd\Gamma$ is the product of all the differentials $\dd x_1\,\dd x_2\cdots$. The key observation is that the derivative of the energy times the Boltzmann factor is itself a derivative, $\frac{\partial H}{\partial x_n}e^{-\beta H} = -\frac1\beta\frac{\partial}{\partial x_n}e^{-\beta H}$. Integrate by parts over $x_n$ in the numerator:

$$
-\frac1\beta\int x_m\frac{\partial e^{-\beta H}}{\partial x_n}\,\dd\Gamma = -\frac1\beta\int\Big[x_me^{-\beta H}\Big]_{x_n^\text{min}}^{x_n^\text{max}}\,\dd\Gamma' + \frac1\beta\int\frac{\partial x_m}{\partial x_n}\,e^{-\beta H}\,\dd\Gamma
$$

where $\dd\Gamma'$ omits $\dd x_n$. The boundary term vanishes if $H\to\infty$ at the ends of the range. This is true for a momentum, because the kinetic energy grows without limit, and for a coordinate confined by a spring or by the potential of a wall. In the last term $\partial x_m/\partial x_n = \delta_{mn}$, because the variables are independent. Dividing by $\int e^{-\beta H}\,\dd\Gamma$ leaves $\delta_{mn}/\beta = \delta_{mn}k_\text{B}T$, which proves the theorem.

**Quadratic terms.** For $H = ax_n^2 + H'$, with $H'$ and $a$ independent of $x_n$, we have $x_n\,\partial H/\partial x_n = 2ax_n^2$. The theorem gives $2\langle ax_n^2\rangle = k_\text{B}T$. The coefficient $a$ may depend on *other* variables. This matters for a rotating molecule, whose kinetic energy contains $p_\varphi^2/(2I\sin^2\theta)$, with $I$ the moment of inertia and $\theta$ a polar angle: it still contributes $\tfrac12k_\text{B}T$.

**Other powers.** For a term $a|x_n|^s$ with $s>0$, $x_n\,\partial H/\partial x_n = s\,a|x_n|^s$, so its mean is $k_\text{B}T/s$. The factor $\tfrac12$ is therefore a property of quadratic terms and not a universal constant.

## Worked examples

**Speed of nitrogen molecules.** The kinetic energy of the centre of mass is $(p_x^2+p_y^2+p_z^2)/2m$, three quadratic terms, so $\tfrac12m\langle v^2\rangle = \tfrac32k_\text{B}T$. For $\mathrm{N_2}$, with $m = 28.01\unit u = 4.65\times10^{-26}\unit{kg}$, at $T = 300\unit K$,

$$
\sqrt{\langle v^2\rangle} = \sqrt{\frac{3k_\text{B}T}{m}} = 517\unit{m/s}
$$

Each quadratic term holds $\tfrac12k_\text{B}T = 2.07\times10^{-21}\unit J = 12.9\unit{meV}$.

**A bead held by a spring.** A micrometre-sized bead in water is held by a restoring force of stiffness $\kappa = 1.0\times10^{-5}\unit{N/m}$, a value reached with focused laser beams. Its potential energy along $x$ is $\tfrac12\kappa x^2$, so $\langle x^2\rangle = k_\text{B}T/\kappa$ and

$$
\sqrt{\langle x^2\rangle} = \sqrt{\frac{4.14\times10^{-21}\unit J}{1.0\times10^{-5}\unit{N/m}}} = 2.0\times10^{-8}\unit m = 20\unit{nm}
$$

Neither the size of the bead nor the viscosity of the water enters. Read backwards, a measurement of $\langle x^2\rangle$ at known temperature gives the stiffness of the trap.

**Heat capacities.** Let $R = 8.314\unit{J/(mol\,K)}$ be the gas constant. A monatomic gas has $f = 3$ and molar heat capacity $\tfrac32R = 12.5\unit{J/(mol\,K)}$. A rigid diatomic molecule adds two rotational terms, giving $\tfrac52R = 20.8\unit{J/(mol\,K)}$. An atom in a crystal has three kinetic and three potential terms, giving $3R = 24.9\unit{J/(mol\,K)}$, the Dulong-Petit value. These cases are compared with experiment on the page on [equipartition of energy](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md).

## Where the theorem fails: quantum freezing

The proof treats the energy as a continuous function on phase space. A quantum [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md) of angular frequency $\omega$ instead has levels spaced by $\hbar\omega$, with $\hbar$ the reduced Planck constant. From its [partition function](partition-function.md) $Z = 1/[2\sinh(\beta\hbar\omega/2)]$, the mean energy is

$$
U = -\frac{\partial\ln Z}{\partial\beta} = \frac{\hbar\omega}{2} + \frac{\hbar\omega}{e^{\hbar\omega/k_\text{B}T}-1}
$$

Classically, one kinetic and one potential term would give $U = k_\text{B}T$. For $k_\text{B}T\gg\hbar\omega$ the expansion $U = k_\text{B}T\,[1 + \tfrac1{12}(\hbar\omega/k_\text{B}T)^2 + \dots]$ recovers this. For $k_\text{B}T\ll\hbar\omega$ the thermal part is exponentially small: the mode is **frozen out**.

The bond vibration of $\mathrm{N_2}$ has $\hbar\omega/k_\text{B}\approx3.4\times10^3\unit K$. At $300\unit K$ its heat capacity is only about $0.0016\,k_\text{B}$ instead of $k_\text{B}$, which is why air behaves as if its molecules were rigid. At $3000\unit K$ it reaches $0.90\,k_\text{B}$.

## Checks

**Dimensions.** $x_m\,\partial H/\partial x_m$ has the dimensions of energy whatever the units of $x_m$, as does $k_\text{B}T$.

**Direct integration.** For one term $ax^2$, the Gaussian integral $z(\beta) = \int_{-\infty}^{\infty}e^{-\beta ax^2}\,\dd x = \sqrt{\pi/(\beta a)}$ gives $-\dd\ln z/\dd\beta = 1/(2\beta) = \tfrac12k_\text{B}T$. The coefficient $a$ affects only an additive constant in $\ln z$, so it drops out.

**Fast particles.** For an ultra-relativistic gas the energy of a particle is $\epsilon = c|\vec p|$, with $c$ the speed of light. Then $\sum_ip_i\,\partial\epsilon/\partial p_i = \epsilon$, and summing the theorem over the three components gives $\langle\epsilon\rangle = 3k_\text{B}T$, twice the non-relativistic value. The general theorem still holds although the energy is not quadratic.

## Common mistakes

- **Assigning $\tfrac12k_\text{B}T$ to every coordinate.** Only quadratic terms in the energy count. A free particle in a box has no potential term, so its three position coordinates contribute nothing. A gravitational energy $mgz$ above a floor, linear in height, has mean $k_\text{B}T$.
- **Counting an oscillator once.** A vibration has a kinetic and a potential term, so it contributes $k_\text{B}T$.
- **Reading an average as a snapshot.** At any instant the energy is not shared equally. Single terms fluctuate by an amount comparable with $k_\text{B}T$ itself.
- **Using it for modes with $k_\text{B}T\lesssim\hbar\omega$.** Applied to the infinitely many modes of electromagnetic radiation, classical equipartition predicts infinite energy.
- **Assuming equilibrium.** The theorem holds in thermal equilibrium. Modes that exchange energy very slowly can stay at different mean energies for a long time, and perfectly uncoupled modes never equalize.

## Connections

The theorem follows directly from the [canonical ensemble](partition-function.md). It supplies the energy of the *classical ideal gas* and enters the *Maxwell-Boltzmann distribution* and the theory of *Brownian motion*. Its failure at low temperature is the subject of the *Einstein and Debye models of solids*, and its failure for radiation is resolved in *Blackbody radiation*. The [specific heats of gases](../../thermodynamics/first-law/specific-heats-of-gases.md) show the thermodynamic consequences.
