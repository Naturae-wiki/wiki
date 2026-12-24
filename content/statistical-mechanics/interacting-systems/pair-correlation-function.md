---
id: statistical-mechanics/interacting-systems/pair-correlation-function
title: Liquids and the pair correlation function
summary: The probability of finding two particles at a given separation, characterising structure in liquids.
prerequisites:
- statistical-mechanics/interacting-systems/cluster-expansion
tags: [statistical-mechanics, liquids, pair-correlation, structure-factor, molecular-dynamics]
aliases: [funzione di correlazione di coppia, funzione di distribuzione radiale]
references:
  - title: Radial distribution function
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Radial_distribution_function
    license: CC-BY-SA-4.0
    note: Checked the meaning of g(r) as local over mean density, its links to energy, virial pressure, compressibility and structure factor, and the dilute limit.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A crystal can be described by listing the positions of its atoms, and a dilute gas by saying that the atoms are almost independent. A liquid allows neither. Its atoms are packed almost as closely as in a solid, yet no lattice exists and every atom wanders. What remains well defined is statistical: given one atom, how likely is it to find another at a given distance? The pair correlation function answers that question. It can be measured by scattering, and for pairwise forces it determines the energy, the pressure and the compressibility.

## The idea in words

Sit on one atom of a liquid and look around. Very close to you there is nobody, because atoms repel strongly at short distance. At about one atomic diameter there is a crowded shell of nearest neighbours. Those neighbours leave little room just behind them, so there follows a depleted zone, then a second, more blurred shell. A few diameters away your presence no longer matters, and you see only the average density.

The pair correlation function $g(r)$ is the ratio between the density you see at distance $r$ and the average density. It is $0$ where atoms cannot be, above $1$ in the shells, below $1$ between them, and it tends to $1$ far away. This decay is what distinguishes a liquid from a crystal, where the pattern of shells continues without end.

## Precise statement

Consider $N$ identical classical particles with positions $\vec r_i$ in a volume $V$, in equilibrium at temperature $T$. The fluid is homogeneous and isotropic, with number density $n=N/V$. The **pair correlation function**, or radial distribution function, is defined by

$$
\Big\langle\sum_{i\ne j}\delta(\vec r_i-\vec r)\,\delta(\vec r_j-\vec r\,')\Big\rangle=n^2\,g(|\vec r-\vec r\,'|)
$$

where $\delta$ is the Dirac delta and the average is over the ensemble. The left side is the density of ordered pairs with one particle at $\vec r$ and another at $\vec r\,'$. For independent particles in a large system it is $n^2$. So $g$ is a pure number that measures the departure from independence. Equivalently, the mean number of particles between $r$ and $r+\dd r$ from a given one is

$$
\dd N=n\,g(r)\,4\pi r^2\,\dd r
$$

Integrating this up to the first minimum of $g$ gives the **coordination number**, the usual measure of the number of nearest neighbours.

If the potential energy is a sum over pairs, $\sum_{i<j}u(r_{ij})$, three thermodynamic quantities follow. With $\beta=1/k_\text{B}T$, $u'=\dd u/\dd r$, $\langle E_\text{pot}\rangle$ the mean potential energy, $p$ the pressure and $\kappa_T=-\frac1V(\partial V/\partial p)_{T,N}$ the isothermal compressibility:

$$
\frac{\langle E_\text{pot}\rangle}{N}=2\pi n\int_0^\infty u(r)\,g(r)\,r^2\,\dd r
$$

$$
\frac{\beta p}{n}=1-\frac{2\pi\beta n}{3}\int_0^\infty r^3u'(r)\,g(r)\,\dd r
$$

$$
n k_\text{B}T\,\kappa_T=1+4\pi n\int_0^\infty\left[g(r)-1\right]r^2\,\dd r
$$

## Derivation

**Energy.** Each particle sees $n\,g(r)\,4\pi r^2\,\dd r$ others at distance $r$, each contributing $u(r)$. Summing over all particles counts every pair twice, hence a factor $\tfrac12$: $\tfrac12\times4\pi=2\pi$.

**Pressure.** Put the particles in a cube of side $V^{1/3}$ and write $\vec r_i=V^{1/3}\vec s_i$, so the $\vec s_i$ range over a fixed unit cube. The configuration integral becomes

$$
Q_N=V^N\int e^{-\beta\sum_{i<j}u(V^{1/3}s_{ij})}\,\dd^3s_1\dots\dd^3s_N
$$

The volume now appears explicitly. From $p=k_\text{B}T\,\partial\ln Q_N/\partial V$ and $\partial r_{ij}/\partial V=r_{ij}/3V$,

$$
\beta p=\frac NV-\frac{\beta}{3V}\Big\langle\sum_{i<j}r_{ij}\,u'(r_{ij})\Big\rangle
$$

The average is again a sum over pairs, equal to $\tfrac N2\int r\,u'\,n\,g\,4\pi r^2\,\dd r$, and the stated formula follows.

**Compressibility.** Consider an open region of volume $V$ with a fluctuating particle number $N$. Integrating the definition of $g$ over both positions gives $\langle N(N-1)\rangle=n^2V^2+n^2V\int(g-1)\,\dd^3r$, with $nV=\langle N\rangle$. Then

$$
\frac{\langle N^2\rangle-\langle N\rangle^2}{\langle N\rangle}=1+n\int\left[g(r)-1\right]\dd^3r
$$

The left side equals $nk_\text{B}T\kappa_T$, a result of the theory of *fluctuations* in the grand canonical ensemble. This third formula does not need pairwise forces.

## Low density

Two molecules alone at distance $r$ have the Boltzmann weight $e^{-\beta u(r)}$, so $g\to e^{-\beta u(r)}$ as $n\to0$. The [cluster expansion](cluster-expansion.md) supplies the next term. Add a third molecule at $\vec r_3$: it multiplies the weight by $(1+f_{13})(1+f_{23})$, with $f=e^{-\beta u}-1$ the Mayer function. The terms $1$, $f_{13}$ and $f_{23}$ are the same however far apart molecules 1 and 2 are, and they cancel in the normalization. Only the term that links both remains:

$$
g(r)=e^{-\beta u(r)}\left[1+n\int f_{13}f_{23}\,\dd^3r_3+\dots\right]
$$

For hard spheres of diameter $\sigma$ the integral is the volume of the lens common to two spheres of radius $\sigma$. At contact it is $5\pi\sigma^3/12$, so $g(\sigma^+)=1+\tfrac58bn+\dots$, where $b=\tfrac{2\pi}3\sigma^3$. Hard spheres accumulate at contact although nothing attracts them. When two spheres touch, no third one fits between them, and collisions from outside push them together.

## Worked example: liquid argon

The figure script contains a small molecular dynamics simulation: 500 particles that follow Newton's laws, with a thermostat, under the Lennard-Jones potential $u=4\varepsilon[(\sigma/r)^{12}-(\sigma/r)^6]$. The parameters for argon are $\varepsilon/k_\text{B}=119.8\unit K$ and $\sigma=0.3405\unit{nm}$. The state is $T=90\unit K$ and $n=2.14\times10^{28}\unit{m^{-3}}$, a mass density of $1.42\times10^3\unit{kg/m^3}$.

![Left: pair correlation function against distance for the simulated liquid (solid), with peaks near 0.37, 0.70 and 1.0 nm that fade towards 1, and for a dilute gas at the same temperature (dashed), with a single peak. Right: structure factor of the liquid, very small at small wavevector, with a main peak of 2.7 near 20 per nm; an ideal gas would give 1 everywhere](../../../figures/statistical-mechanics/interacting-systems/liquid-structure.svg)

- **First shell.** The peak is $g=3.0$ at $r=0.370\unit{nm}$. The first minimum lies near $0.53\unit{nm}$.
- **Coordination number.** Integrating to $0.524\unit{nm}$ gives $12.6$ neighbours. The value shifts by a few tenths with the exact position of the minimum. A close-packed crystal has $12$ nearest neighbours.
- **Energy.** The energy integral gives $-6.05\,\varepsilon=-1.00\times10^{-20}\unit J$ per atom, or $-6.0\unit{kJ/mol}$. This is about half of $12.6$ bonds of depth $\varepsilon$ each; distant neighbours partly make up for those that are not at the ideal distance.
- **Pressure.** The simulation gives $p/(nk_\text{B}T)\simeq0.5$. The interaction term is about $-0.5$, itself the difference of large repulsive and attractive parts. Small changes in $g$ near the first peak change the pressure a lot.

## Measuring it: the structure factor

X-rays or neutrons scattered with a change of wavevector $\vec k$ sum the waves from all atoms with phases $e^{-\mathrm i\vec k\cdot\vec r_j}$. Apart from the scattering strength of one atom, the intensity per atom is the **static structure factor**

$$
S(k)=\frac1N\Big\langle\Big|\sum_je^{-\mathrm i\vec k\cdot\vec r_j}\Big|^2\Big\rangle=1+n\int\left[g(r)-1\right]e^{-\mathrm i\vec k\cdot\vec r}\,\dd^3r\qquad(\vec k\ne0)
$$

The $1$ comes from the terms with equal indices. The rest is a [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) of the pair correlation, which can be inverted to obtain $g$ from data. In the simulation $S$ peaks at $k=19.7\unit{nm^{-1}}$, which reflects the spacing of the shells: $2\pi/k=0.32\unit{nm}$.

As $k\to0$ the integral becomes the one in the compressibility formula, so $S(0)=nk_\text{B}T\kappa_T$. The simulated $S$ is about $0.04$ at the smallest wavevectors. Density fluctuations on large scales are $25$ times weaker, in variance, than in an ideal gas of the same density: a liquid is nearly incompressible.

## Checks

**Ideal gas.** If $u=0$ then $g=1$. The formulas give zero potential energy, $\beta p=n$ and $nk_\text{B}T\kappa_T=1$, all correct.

**Virial coefficients.** Insert $g=e^{-\beta u}$ in the pressure formula and use $-\beta u'e^{-\beta u}=f'$. Integrating by parts, $\tfrac{2\pi n}{3}\int r^3f'\,\dd r=-2\pi n\int r^2f\,\dd r=B_2n$, the [second virial coefficient](virial-expansion.md). For hard spheres $f'=\delta(r-\sigma)$, so $\beta p/n=1+bn\,g(\sigma^+)=1+bn+\tfrac58b^2n^2$, in agreement with $B_3=\tfrac58b^2$.

**Compressibility.** At lowest order $1+n\int f\,\dd^3r=1-2B_2n$. From $\beta p=n+B_2n^2$, $nk_\text{B}T\kappa_T=1/(\partial\beta p/\partial n)_T=1/(1+2B_2n)$, the same to first order.

**Dimensions.** $n\,r^2\,\dd r$ is a pure number, so all three right-hand sides have the units of their left-hand sides.

## Common mistakes

- **Treating $g$ as a probability.** It can exceed $1$. The probability density of finding a neighbour also contains the factor $4\pi r^2n$.
- **Taking a peak of $g$ as proof of attraction.** Hard spheres have peaks too. The quantity $w(r)=-k_\text{B}T\ln g(r)$, the *potential of mean force*, equals $u(r)$ only at low density.
- **Using the compressibility integral with fixed $N$.** In a closed box $n\int(g-1)\,\dd^3r=-1$ exactly, which would give $\kappa_T=0$. The correct limit takes an infinite system before integrating to large $r$.
- **Forgetting three-body forces.** The energy and pressure formulas assume pair forces. In real argon three-body forces give a small correction, and the $\varepsilon$ and $\sigma$ used here absorb part of it.

## Connections

The function extends the [cluster expansion](cluster-expansion.md) to densities where its series is useless, but the price is that $g$ must be simulated, measured or found from approximate integral equations. Near the critical point of a fluid $g-1$ acquires a long tail, $S(0)$ diverges, and the fluid scatters visible light strongly; the page on *critical exponents* describes that regime. The same functions describe colloids, glasses and the distribution of galaxies.
