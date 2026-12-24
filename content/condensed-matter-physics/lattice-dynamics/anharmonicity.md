---
id: condensed-matter-physics/lattice-dynamics/anharmonicity
title: Anharmonicity
summary: Effects of non-quadratic terms in the interatomic potential, such as thermal expansion and phonon-phonon interactions.
prerequisites:
  - condensed-matter-physics/lattice-dynamics/phonons
tags: [condensed-matter, lattice-vibrations, thermal-expansion, gruneisen-parameter, umklapp]
aliases: [anarmonicità, effetti anarmonici]
references:
  - title: Grüneisen parameter
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Gr%C3%BCneisen_parameter
    license: CC-BY-SA-4.0
    note: Checked the mode definition, its vanishing for linear forces, the average weighted by heat capacity, and the value 10.5 for a Lennard-Jones chain.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The page on [phonons](phonons.md) rests on an approximation: the forces between atoms are proportional to their displacements. A crystal of this kind would be a strange object. It would not expand when heated. Its vibrations would never disturb one another, and a pulse of heat would cross it without resistance. Real crystals expand, and real phonons collide. Both facts have the same origin, the terms of the interatomic potential beyond the quadratic one. They are collectively called **anharmonicity**.

## The idea in words

Two atoms resist being pushed together much more strongly than they resist being pulled apart. The energy of the bond is therefore a lopsided well, steep on the inside and gentle on the outside. An atom vibrating with some energy swings farther out than in, and spends more time on the outer side. Its average position moves outwards as the energy grows. This is thermal expansion.

The same asymmetry makes a bond softer when stretched and stiffer when compressed. A sound wave compresses some regions of the crystal and stretches others, so a second wave crossing them meets a medium whose stiffness varies from place to place, and is partly deflected. In quantum language, phonons scatter from phonons.

## Precise statement

Let $x$ be the change in length of a bond from its value $a$ at the minimum of the energy. Expand the energy as

$$
U(x) = \tfrac12Kx^2-\tfrac13c\,x^3+\dots,\qquad K = U''(0),\quad c = -\tfrac12U'''(0).
$$

$K$ is the stiffness, in $\mathrm{N/m}$, and $c$ the **cubic coefficient**, in $\mathrm{N/m^2}$. It is positive for ordinary bonds. The harmonic approximation sets $c = 0$. Three consequences follow.

**1. Mean displacement.** If $\bar\varepsilon$ is the mean vibrational energy of one bond, kinetic plus potential, then to first order in $c$

$$
\langle x\rangle = \frac{c\,\bar\varepsilon}{K^2} .
$$

**2. Frequencies depend on volume.** For a mode of angular frequency $\omega$ in a crystal of volume $V$, the dimensionless **Grüneisen parameter** is

$$
\gamma = -\frac{\partial\ln\omega}{\partial\ln V} .
$$

If it is the same for all modes, the coefficient of volume expansion $\alpha_V = \tfrac1V(\partial V/\partial T)_p$ is

$$
\alpha_V = \frac{\gamma\,C_V}{B_TV} ,
$$

where $C_V$ is the heat capacity at constant volume and $B_T = -V(\partial p/\partial V)_T$ the isothermal bulk modulus, in $\mathrm{Pa}$.

**3. Phonons interact.** The cubic term causes processes in which two phonons merge into one, or one splits into two. For a merger

$$
\omega_1+\omega_2 = \omega_3,\qquad \vec k_1+\vec k_2 = \vec k_3+\vec G ,
$$

where $\vec G$ is a reciprocal lattice vector, that is, a wave vector for which $e^{\mathrm i\vec G\cdot\vec R} = 1$ at every lattice point $\vec R$. With all $\vec k$ taken in the first Brillouin zone, a process with $\vec G = 0$ is called **normal** and one with $\vec G\ne0$ **umklapp**.

![Left: the energy of a real bond, here a Lennard-Jones potential of depth ε, with the parabola that touches it at the minimum, dashed. The thick line is the mean length when the thermal energy equals its height above the minimum. Right: two phonons merge into a third. In the normal process the sum stays in the first Brillouin zone; in the umklapp process it leaves the zone, and the equivalent vector inside points the other way](../../../figures/condensed-matter-physics/lattice-dynamics/anharmonic-well-and-three-phonon-processes.svg)

## Derivation

**Mean displacement.** Take a chain of atoms with free ends in equilibrium. No external force pulls it, so the mean tension of each bond is zero. The tension is $U'(x) = Kx-cx^2$, hence

$$
K\langle x\rangle = c\,\langle x^2\rangle .
$$

The right side already contains $c$, so $\langle x^2\rangle$ may be computed for the harmonic chain. There half of the energy is potential, on average: $\tfrac12K\langle x^2\rangle = \tfrac12\bar\varepsilon$. This gives the result. It holds in quantum mechanics too, where $\bar\varepsilon$ includes the zero-point energy. Even at $T = 0$ the bond is slightly longer than $a$.

**Expansion from the frequencies.** Suppose that at each volume the vibrations are harmonic, but with frequencies that depend on the volume. This is the **quasi-harmonic approximation**. The free energy is the static energy $E_0(V)$ plus that of the oscillators, with $k_\text{B}$ the Boltzmann constant:

$$
F(V,T) = E_0(V)+\sum_i\left[\tfrac12\hbar\omega_i+k_\text{B}T\ln\left(1-e^{-\hbar\omega_i/k_\text{B}T}\right)\right].
$$

The derivative of the bracket with respect to $\omega_i$ is $\hbar\left[\tfrac12+1/(e^{\hbar\omega_i/k_\text{B}T}-1)\right] = \bar\varepsilon_i/\omega_i$, where $\bar\varepsilon_i$ is the mean energy of mode $i$. Using $\partial\omega_i/\partial V = -\gamma\omega_i/V$,

$$
p = -\left(\frac{\partial F}{\partial V}\right)_T = -\frac{\dd E_0}{\dd V}+\frac\gamma V\sum_i\bar\varepsilon_i .
$$

The vibrations push outwards with a pressure $\gamma$ times their energy density. Differentiating at fixed volume, $(\partial p/\partial T)_V = \gamma C_V/V$. Finally, the identity $(\partial V/\partial T)_p = -(\partial p/\partial T)_V/(\partial p/\partial V)_T$ gives $\alpha_V = (\partial p/\partial T)_V/B_T$, which is the stated formula.

**Interaction of phonons.** In the chain the cubic energy is $-\tfrac c3\sum_j(\hat u_{j+1}-\hat u_j)^3$, with $\hat u_j$ the displacement of atom $j$. Write $\hat u_j$ as a sum of waves $\hat Q_ke^{\mathrm ikja}$. A product of three waves carries the factor

$$
\sum_je^{\mathrm i(k_1+k_2+k_3)ja} ,
$$

which is $N$ if $k_1+k_2+k_3$ is a multiple of $2\pi/a$ and zero otherwise. This is where the conservation of crystal momentum, up to $\vec G$, comes from. Each $\hat Q_k$ is proportional to $\hat a_k+\hat a^\dagger_{-k}$, so the product contains terms such as $\hat a^\dagger_{k_3}\hat a_{k_1}\hat a_{k_2}$: two phonons disappear and one appears. The energy must balance as well, which gives the condition on the frequencies.

**How the collision rate depends on temperature.** Let $n_i$ be the number of phonons in mode $i$. Mergers $1+2\to3$ occur in proportion to $n_1n_2(n_3+1)$, and the reverse splittings to $(n_1+1)(n_2+1)n_3$. In equilibrium the two balance. If only $n_1$ is changed by $\delta n_1$, the net loss is proportional to

$$
\delta n_1\left[n_2(n_3+1)-(n_2+1)n_3\right] = \delta n_1\,(n_2-n_3) .
$$

At high temperature every $n_i\approx k_\text{B}T/\hbar\omega_i$, so the rate at which the disturbance dies out is proportional to $T$, and to $c^2$.

## Worked example: copper

**From expansion to $\gamma$.** Near room temperature copper has a coefficient of *linear* expansion $16.5\times10^{-6}\unit{K^{-1}}$, so $\alpha_V = 4.95\times10^{-5}\unit{K^{-1}}$. Per mole, $V = 7.11\times10^{-6}\unit{m^3}$ and $C_V\approx23.5\unit{J/K}$. With $B_T\approx1.40\times10^{11}\unit{Pa}$,

$$
\gamma = \frac{\alpha_VB_TV}{C_V} = \frac{4.95\times10^{-5}\times1.40\times10^{11}\times7.11\times10^{-6}}{23.5} = 2.1 .
$$

Compressing copper by $1\%$ in volume raises its vibration frequencies by about $2\%$.

**The two heat capacities.** Thermodynamics gives $C_p-C_V = \alpha_V^2B_TVT$. At $300\unit K$ this is $0.73\unit{J/(mol\,K)}$, or $3\%$ of $C_V$. It would be zero in a harmonic crystal.

**How large is the cubic term?** The phonons page treats waves along a cube edge as a chain with $K = 61\unit{N/m}$ and $a = 0.1808\unit{nm}$. At $300\unit K$ the root mean square stretch of a spring is $\sqrt{k_\text{B}T/K} = 8.2\unit{pm}$, or $4.6\%$ of $a$. To reproduce the measured expansion, $\langle x\rangle/a = ck_\text{B}T/(K^2a) = 16.5\times10^{-6}\,T/\mathrm K$, the chain needs $c = 8.0\times10^{11}\unit{N/m^2}$. The ratio of cubic to quadratic energy at the typical stretch is then $2cx/3K = 0.07$. This is a rough model, but it shows why phonons are a good starting point: the correction is small, though its consequences are not.

**In the cold.** Since $\alpha_V$ is proportional to $C_V$, the expansion freezes out together with the heat capacity. At $20\unit K$ the Debye model with $\theta_\text{D} = 343\unit K$ gives copper a lattice heat capacity of $0.39\unit{J/(mol\,K)}$, sixty times smaller than at $300\unit K$. The predicted linear coefficient is $2.7\times10^{-7}\unit{K^{-1}}$.

## Checks

**Dimensions.** $c\bar\varepsilon/K^2$ has units $\mathrm{(N\,m^{-2})(N\,m)/(N^2\,m^{-2})} = \mathrm m$. In the expansion formula, $C_V/(B_TV)$ is $\mathrm{(J/K)/J} = \mathrm{K^{-1}}$.

**Harmonic limit.** With $c = 0$ the stiffness of a bond does not depend on its length, so $\gamma = 0$. There is no expansion, and there are no collisions.

**The two routes agree.** In the chain the stiffness at length $a+x$ is $U'' = K-2cx$, and $\omega\propto\sqrt{U''}$. So the one-dimensional parameter is $-\partial\ln\omega/\partial\ln a = ca/K$. The first formula, with $\bar\varepsilon = k_\text{B}T$, gives the expansion coefficient $ck_\text{B}/(K^2a) = (ca/K)\,k_\text{B}/(Ka^2)$. This is the second formula in one dimension, with $Ka^2$ in the place of $B_TV$.

**A numerical test.** For a Lennard-Jones bond of depth $\varepsilon$, $Ka^2 = 72\varepsilon$ and $ca^3 = 756\varepsilon$, so the one-dimensional parameter is $ca/K = 10.5$. The first-order formula gives $\langle x\rangle/a = 0.146\,k_\text{B}T/\varepsilon$. At $k_\text{B}T = 0.03\,\varepsilon$ this is $0.00438$, and the full thermal average over the bond gives $0.00464$. At $0.1\,\varepsilon$ the values are $0.0146$ and $0.0191$: higher terms have become important.

## Common mistakes and limits

- **Blaming expansion on larger vibrations alone.** In a symmetric well the amplitude grows but the mean position stays where it is.
- **Thinking that $\gamma$ must be positive.** In some crystals certain transverse modes have negative $\gamma$. If they dominate, the crystal shrinks on heating, as silicon does in a range of low temperatures.
- **Taking $\gamma$ as a universal constant.** It differs from mode to mode; the formula uses an average weighted by the heat capacity of each mode.
- **Regarding umklapp as a separate kind of force.** The same interaction causes both types of collision, and the border between them depends on the choice of zone. What matters physically is that the total of the $\hbar\vec k$ is not conserved when $\vec G\ne0$.
- **Assuming that every merger is possible.** Both conditions must hold. In a chain with springs between nearest neighbours only, $\omega\propto|\sin(ka/2)|$, and $\omega(k_1+k_2)<\omega(k_1)+\omega(k_2)$ always, so no three-phonon process conserves energy. In three dimensions, branches with different speeds make them possible.
- **Stopping at the cubic term.** With it alone the energy has no lower bound. The quartic term is needed for stability, and it shifts the frequencies by an amount of the same order in $T$ as the cubic term does.

## Connections

The page corrects the harmonic picture of [phonons](phonons.md). The classical motion in a lopsided well is described in [anharmonic oscillations](../../mechanics/oscillations/anharmonic-oscillations.md), and the measured effect in [thermal expansion](../../thermodynamics/temperature-and-heat/thermal-expansion.md). The next page, *Lattice thermal conductivity*, shows why umklapp collisions limit the flow of heat. Anharmonicity also gives a finite width to the lines seen in neutron scattering, and in a perfect insulating crystal it is what lets the vibrations exchange energy and reach thermal equilibrium.
