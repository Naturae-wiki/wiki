---
id: statistical-mechanics/canonical-and-grand-canonical-ensembles/partition-function
title: Canonical ensemble and partition function
summary: The ensemble of a system at fixed temperature, with all thermodynamics obtained from the partition function.
prerequisites: [statistical-mechanics/foundations/boltzmann-entropy]
tags: [statistical-mechanics, canonical-ensemble, partition-function, free-energy]
aliases: [insieme canonico, funzione di partizione]
references:
  - title: Partition function (statistical mechanics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Partition_function_(statistical_mechanics)
    license: CC-BY-SA-4.0
    note: Checked the definition as a sum over states, the h and N! factors, degeneracy weights, the product rule and the name Zustandssumme.
  - title: Canonical ensemble
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Canonical_ensemble
    license: CC-BY-SA-4.0
    note: Checked the history (Boltzmann 1884, Gibbs 1902), the weak-coupling condition and the equivalence of ensembles for large systems.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A glass of water on a table, a crystal in a cryostat and a protein in a cell have something in common: none of them is isolated. Each exchanges energy with surroundings that hold its temperature steady, so its energy is not fixed but fluctuates. The canonical ensemble gives the probability of each microstate in this situation. The sum that normalizes those probabilities, the partition function, turns out to contain all the equilibrium thermodynamics of the system.

## The idea in words

For an isolated system every accessible microstate is equally likely. This is the rule of the [microcanonical ensemble](../foundations/microcanonical-ensemble.md), and it still holds if we take the system *together with* its surroundings, called the **reservoir** or heat bath. The question is what this rule implies for the small system alone.

If the system takes energy $E$, the reservoir is left with that much less, and a reservoir with less energy has fewer microstates. A high-energy state of the system is therefore compatible with fewer arrangements of the whole, so it is less likely. Because the number of reservoir states depends exponentially on entropy, the penalty is exponential in $E$, and the only property of the reservoir that enters it is its temperature.

The picture to keep in mind is a competition. The exponential factor favours low energy, while the number of system states usually grows quickly with energy and favours high energy. Temperature sets the balance between them.

Boltzmann described this ensemble in 1884, and Gibbs developed it in his 1902 book.

## Precise statement

Consider a system with fixed volume $V$ and particle number $N$, in weak thermal contact with a reservoir at absolute temperature $T$. Let its microstates be labelled by $i$, with energies $E_i$ in joules. In equilibrium the probability of microstate $i$ is

$$
P_i = \frac{e^{-\beta E_i}}{Z},\qquad Z = \sum_i e^{-\beta E_i},\qquad \beta = \frac{1}{k_\text{B}T}
$$

where $k_\text{B} = 1.380649\times10^{-23}\unit{J/K}$ is the Boltzmann constant. The exponential is the **Boltzmann factor**, and $Z(T,V,N)$ is the **partition function**, a pure number. The letter comes from the German *Zustandssumme*, "sum over states". If $g_j$ microstates share the energy $E_j$, the sum over distinct levels is $Z = \sum_j g_j e^{-\beta E_j}$.

For $N$ identical classical particles with Hamiltonian $H(q,p)$ the sum becomes an integral over [phase space](../foundations/phase-space-statistics.md),

$$
Z = \frac{1}{N!\,h^{3N}}\int e^{-\beta H(q,p)}\,\dd^{3N}q\,\dd^{3N}p
$$

with $h$ the Planck constant, which makes $Z$ dimensionless. The factor $N!$ avoids counting permutations of identical particles as different states.

The link to thermodynamics is the [Helmholtz free energy](../../thermodynamics/thermodynamic-potentials/helmholtz-free-energy.md) $F = U - TS$:

$$
F(T,V,N) = -k_\text{B}T\ln Z
$$

Here $U = \langle E\rangle$ is the mean energy and $S$ the entropy.

## Derivation of the Boltzmann factor

Let the system and reservoir together be isolated, with total energy $E_\text{tot}$. Weak contact means that the interaction energy is negligible, so when the system is in the single microstate $i$ the reservoir has energy $E_\text{tot} - E_i$. If $\Omega_\text{R}(E)$ is the number of reservoir microstates at energy $E$, equal probability for all joint microstates gives $P_i \propto 1\times \Omega_\text{R}(E_\text{tot}-E_i)$.

The [Boltzmann entropy](../foundations/boltzmann-entropy.md) of the reservoir is $S_\text{R} = k_\text{B}\ln \Omega_\text{R}$. Expand it for $E_i \ll E_\text{tot}$:

$$
S_\text{R}(E_\text{tot}-E_i) = S_\text{R}(E_\text{tot}) - E_i\frac{\partial S_\text{R}}{\partial E} + \frac{E_i^2}{2}\frac{\partial^2 S_\text{R}}{\partial E^2} - \dots
$$

The first derivative is $1/T$, by the definition of temperature. The second is $\partial(1/T)/\partial E = -1/(T^2C_\text{R})$, where $C_\text{R}$ is the heat capacity of the reservoir. The quadratic term is thus $E_i^2/(2T^2C_\text{R})$ in size and vanishes as the reservoir becomes infinitely large. Dividing by $k_\text{B}$ and exponentiating, $P_i \propto e^{-E_i/k_\text{B}T}$. Requiring $\sum_i P_i = 1$ fixes the constant as $1/Z$.

## Derivation of the thermodynamics

**Mean energy.** Differentiate $\ln Z$ with respect to $\beta$ at fixed energy levels, that is at fixed $V$ and $N$:

$$
-\frac{\partial \ln Z}{\partial\beta} = \frac{1}{Z}\sum_i E_i e^{-\beta E_i} = \sum_i E_iP_i = U
$$

**Free energy.** Thermodynamics gives $S = -(\partial F/\partial T)_{V,N}$, so $\partial(\beta F)/\partial\beta = F - T\,\partial F/\partial T = F + TS = U$. Comparing with the previous line, $\beta F$ and $-\ln Z$ have the same derivative and can differ only by a quantity $c$ independent of $T$. To find it, let $T\to0$. If the lowest energy is $E_0$ with degeneracy $g_0$, then $\ln Z \to -\beta E_0 + \ln g_0$, while $\beta F = \beta U - S/k_\text{B} \to \beta E_0 - S(0)/k_\text{B}$. Boltzmann's entropy for $g_0$ equally likely states is $S(0) = k_\text{B}\ln g_0$, so $c = 0$ and $F = -k_\text{B}T\ln Z$.

**Entropy and pressure.** From $\dd F = -S\,\dd T - p\,\dd V + \mu\,\dd N$, with $p$ the pressure and $\mu$ the chemical potential,

$$
S = -\left(\frac{\partial F}{\partial T}\right)_{V,N},\qquad p = -\left(\frac{\partial F}{\partial V}\right)_{T,N},\qquad \mu = \left(\frac{\partial F}{\partial N}\right)_{T,V}
$$

Since $\ln P_i = -\beta E_i - \ln Z$, the entropy $S = (U-F)/T$ can also be written $S = -k_\text{B}\sum_iP_i\ln P_i$, the **Gibbs entropy**. For $\Omega$ equally likely states it reduces to $k_\text{B}\ln\Omega$.

**Independent parts.** If the energy is a sum $E = E_a + E_b$ of independent parts, the exponential factorizes and $Z = Z_aZ_b$. Free energies then add. For $N$ identical but distinguishable units, such as atoms fixed at lattice sites, $Z = Z_1^N$.

## Worked example: a two-level system

Take a system with two states of energy $0$ and $\varepsilon = 0.010\unit{eV}$, so that $\varepsilon/k_\text{B} = 116\unit K$. Its partition function is $Z = 1 + e^{-\beta\varepsilon}$, and

$$
U = \frac{\varepsilon}{e^{\beta\varepsilon}+1},\qquad C = \frac{\dd U}{\dd T} = k_\text{B}(\beta\varepsilon)^2\frac{e^{\beta\varepsilon}}{(e^{\beta\varepsilon}+1)^2}
$$

At $T = 100\unit K$, $\beta\varepsilon = 1.160$ and the Boltzmann factor is $e^{-1.160} = 0.3133$. Then:

- $Z = 1.3133$, and the upper state has probability $0.3133/1.3133 = 0.2386$.
- $U = 0.2386\times10\unit{meV} = 2.386\unit{meV}$.
- $F = -k_\text{B}T\ln Z = -8.617\unit{meV}\times0.2726 = -2.349\unit{meV}$.
- $S = (U-F)/T = 4.735\unit{meV}/100\unit K = 0.549\,k_\text{B}$, below the maximum $\ln2\;k_\text{B} = 0.693\,k_\text{B}$.

The heat capacity is $0.245\,k_\text{B}$. The figure shows that it has a peak, the **Schottky anomaly**, of height $0.44\,k_\text{B}$ at $k_\text{B}T = 0.42\,\varepsilon$, here $48\unit K$. Well below the peak the upper state is out of reach; well above it the two states are already almost equally filled, and heating changes little.

![Two-level system with energies 0 and ε, with k the Boltzmann constant. Left: the probability of the lower level (solid) falls from 1 and that of the upper level (dashed) rises from 0; both tend to 1/2. Right: the heat capacity has a maximum of 0.44 k at kT = 0.42 ε](../../../figures/statistical-mechanics/canonical-and-grand-canonical-ensembles/two-level-system.svg)

## Checks

**Dimensions.** $\beta E_i$ is a ratio of energies, so $Z$ is a pure number and $k_\text{B}T\ln Z$ is an energy.

**Low temperature.** Only the lowest level survives: $Z \to g_0e^{-\beta E_0}$, $U\to E_0$ and $S\to k_\text{B}\ln g_0$.

**High temperature.** For a finite number $M$ of states, $Z\to M$: all states become equally likely and $S\to k_\text{B}\ln M$.

**Classical limit.** A quantum [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md) of angular frequency $\omega$ has energies $\hbar\omega(n+\tfrac12)$, with $\hbar = h/2\pi$ and $n = 0,1,2,\dots$ The geometric series gives $Z = 1/[2\sinh(\beta\hbar\omega/2)]$, which tends to $k_\text{B}T/\hbar\omega$ when $k_\text{B}T\gg\hbar\omega$. The classical integral $\frac1h\int e^{-\beta(p^2/2m + m\omega^2x^2/2)}\,\dd x\,\dd p = \frac1h\sqrt{2\pi mk_\text{B}T}\sqrt{2\pi k_\text{B}T/m\omega^2}$ gives exactly the same, which supports the choice of $h$ as the unit cell.

## Common mistakes

- **Reading $P_i$ as the probability of an energy.** It is the probability of one microstate. The probability of the energy $E_j$ is $g_je^{-\beta E_j}/Z$. In a large system $g_j$ grows so fast that the most probable energy lies far above the ground state.
- **Treating $Z$ as a mere normalization constant.** It depends on $T$, $V$ and $N$, and that dependence carries the physics. Shifting all energies by a constant $E_*$ multiplies $Z$ by $e^{-\beta E_*}$, which shifts $U$ and $F$ but leaves every $P_i$ and $S$ unchanged.
- **Writing $Z = Z_1^N$ for a gas.** Particles of a gas are not labelled by a site. In the classical, dilute regime $Z = Z_1^N/N!$; when quantum states are often multiply occupied even this fails.
- **Forgetting the assumptions.** The result needs equilibrium and weak coupling. If the interaction with the bath is comparable with the energy of the system, as it can be for a very small system, the plain Boltzmann factor with the isolated-system energies is not accurate. With long-range forces such as gravity the ensembles may also disagree.

## Connections

The page builds on the [microcanonical ensemble](../foundations/microcanonical-ensemble.md) and [Boltzmann entropy](../foundations/boltzmann-entropy.md). Allowing particles to be exchanged as well leads to the *grand canonical ensemble*. The spread of the energy about $U$ is the subject of the page on *fluctuations*, and the classical integral for quadratic energies gives the *equipartition theorem*. Applications include the *classical ideal gas*, the *ideal paramagnet*, which is a two-level system in its simplest form, the *Einstein and Debye models of solids* and the *Ising model*. [Response functions](../../thermodynamics/thermodynamic-potentials/response-functions.md) such as the heat capacity are second derivatives of $\ln Z$.
