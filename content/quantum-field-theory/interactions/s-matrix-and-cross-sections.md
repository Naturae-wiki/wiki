---
id: quantum-field-theory/interactions/s-matrix-and-cross-sections
title: S-matrix and cross sections
summary: Computing decay rates and scattering cross sections from the S-matrix elements of a field theory.
prerequisites: [quantum-field-theory/interactions/lsz-reduction-formula]
tags: [quantum-field-theory, interactions, s-matrix, cross-section, decay-rate, phase-space]
aliases: [matrice S, matrice di scattering, sezioni d'urto in teoria dei campi]
references:
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Section 9: invariant flux factor, n-body phase space and the 1/2m factor of the decay rate."
  - title: S-matrix
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/S-matrix
    license: CC-BY-SA-4.0
    note: "Introduced by Wheeler in 1937 and developed independently by Heisenberg in the 1940s; unitarity as conservation of probability; optical theorem."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A scattering experiment prepares particles far apart, lets them meet and looks at what leaves. The **S-matrix** is the table of quantum amplitudes for all such processes: one row for each possible final state, one column for each initial state. John Wheeler introduced it in 1937, and Werner Heisenberg developed the idea independently in the 1940s. The [LSZ formula](lsz-reduction-formula.md) computes its elements from Feynman diagrams. One step is still missing, because detectors count events per second and not amplitudes. This page makes that step. The result has a simple structure to keep in mind: **rate = (squared amplitude) × (room available to the final state) ÷ (flux of the incoming particles)**. The first factor contains the interaction, and the other two are kinematics.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used. States have the normalization of the previous page, $\langle\vec p|\vec q\rangle = 2E\,(2\pi)^3\delta^3(\vec p - \vec q)$, with $E = \sqrt{|\vec p|^2 + m^2}$ and $m$ the physical mass.

## Definitions

The operator $S$ has the elements $\langle f|S|i\rangle = \langle f\ \text{out}|i\ \text{in}\rangle$. Every initial state must end up somewhere, so probabilities add to one and $S$ is **unitary**, $S^\dagger S = 1$. If nothing happens, $S = 1$. Separate this part and extract the conservation of total four-momentum:

$$
\langle f|S - 1|i\rangle = i\mathcal M\,(2\pi)^4\delta^4(P_f - P_i) .
$$

$\mathcal M$ is the invariant amplitude, the sum of connected amputated diagrams, with a factor $\sqrt Z$ for each external particle, divided by $i$. For $n$ external particles in total its mass dimension is $4 - n$.

The room available to $n$ final particles is the **Lorentz-invariant phase space**

$$
\dd\Pi_n = \left(\prod_{j=1}^n\frac{\dd^3p_j}{(2\pi)^3\,2E_j}\right)(2\pi)^4\delta^4\Big(P_i - \sum_jp_j\Big) .
$$

**Decay rate.** For a particle of mass $M$ at rest, the probability per unit time of decaying into the states in $\dd\Pi_n$ is

$$
\dd\Gamma = \frac{1}{2M}\,|\mathcal M|^2\,\dd\Pi_n .
$$

Summed over all channels it gives the total width $\Gamma$, and the mean lifetime is $\tau = 1/\Gamma$ (in SI units $\hbar/\Gamma$).

**Cross section.** For particles $1$ and $2$ colliding along a line with velocities $\vec v_1$ and $\vec v_2$,

$$
\dd\sigma = \frac{1}{4E_1E_2\,|\vec v_1 - \vec v_2|}\,|\mathcal M|^2\,\dd\Pi_n .
$$

The [cross section](../../particle-physics/overview/cross-sections.md) $\sigma$ is an area: the event rate per target particle divided by the incoming flux. In both formulas, integrate over all momenta and multiply by $1/n!$ for each set of $n$ identical final particles, since exchanging them gives the same state.

## Derivation

Squaring $\langle f|S|i\rangle$ gives the square of a delta function, which has no meaning. The trouble comes from plane waves, which fill all space for all time. Put the system in a box of volume $V$ and let the interaction last a time $\mathcal T$, and take the limits at the end.

**Normalization.** In the box, $(2\pi)^3\delta^3(0)$ is $\int\dd^3x = V$, so $\langle\vec p|\vec p\rangle = 2EV$. A state normalized to one particle is $|\vec p\rangle/\sqrt{2EV}$.

**The squared delta function.** One of the two factors sets $P_f = P_i$, and the other becomes $(2\pi)^4\delta^4(0) = \int\dd^4x = V\mathcal T$. Hence

$$
\big[(2\pi)^4\delta^4(P_f - P_i)\big]^2 = (2\pi)^4\delta^4(P_f - P_i)\,V\mathcal T .
$$

**Sum over final states.** The number of box states in $\dd^3p$ is $V\,\dd^3p/(2\pi)^3$ for each particle. Multiply it by the normalization $1/(2E_jV)$: the volume cancels, and each final particle contributes $\dd^3p_j/[(2\pi)^3\,2E_j]$. Together with the delta function this is $\dd\Pi_n$. The probability of the transition is

$$
\dd P = \Big(\prod_\text{initial}\frac{1}{2E_iV}\Big)\,V\mathcal T\,|\mathcal M|^2\,\dd\Pi_n .
$$

**One initial particle.** Dividing by $\mathcal T$, the volume cancels and the rate is $|\mathcal M|^2\,\dd\Pi_n/2E$. At rest $E = M$. A moving particle decays more slowly by $M/E$, which is the time dilation of special relativity.

**Two initial particles.** The rate is $\dd P/\mathcal T = |\mathcal M|^2\,\dd\Pi_n/(4E_1E_2V)$. One particle in the volume $V$, approaching the other with relative velocity $|\vec v_1 - \vec v_2|$, represents a flux $|\vec v_1 - \vec v_2|/V$. The ratio is $\dd\sigma$, and $V$ has cancelled again.

**Two-body final states.** In the centre-of-mass frame the total momentum is zero and the total energy is $\sqrt s$, where $s = (k_1 + k_2)^2$. The delta function of momentum fixes $\vec p_2 = -\vec p_1$. With $p = |\vec p_1|$ and $\dd\Omega$ the element of solid angle,

$$
\int\dd\Pi_2 = \int\frac{p^2\,\dd p\,\dd\Omega}{16\pi^2E_1E_2}\,\delta(\sqrt s - E_1 - E_2) = \int\frac{|\vec p_f|}{16\pi^2\sqrt s}\,\dd\Omega .
$$

The last step uses $\dd(E_1 + E_2)/\dd p = p/E_1 + p/E_2 = p\sqrt s/(E_1E_2)$, and $|\vec p_f|$ is the momentum allowed by energy conservation. The flux factor simplifies too: the velocities are opposite, so $E_1E_2|\vec v_1 - \vec v_2| = |\vec p_i|(E_1 + E_2) = |\vec p_i|\sqrt s$. Therefore

$$
\left(\frac{\dd\sigma}{\dd\Omega}\right)_\text{CM} = \frac{|\mathcal M|^2}{64\pi^2s}\,\frac{|\vec p_f|}{|\vec p_i|}, \qquad
\Gamma_{1\to2} = \frac{|\vec p_f|}{8\pi M^2}\,|\mathcal M|^2 .
$$

The second formula holds for distinct products and an amplitude that does not depend on direction. For identical products it is halved.

![Left: a two-body collision in the centre-of-mass frame, with incoming momenta solid and outgoing momenta dashed. Right: cross sections for a constant amplitude of modulus 1 and incoming particles of mass 135 MeV; solid, elastic scattering; dashed, production of two identical particles of mass 200 MeV, which starts from zero at 400 MeV](../../../figures/quantum-field-theory/interactions/two-body-cross-section.svg)

## Worked examples

**Scattering in $\phi^4$ theory.** At lowest order $\mathcal M = -\lambda$. The scattering is elastic, so $|\vec p_f| = |\vec p_i|$. The differential cross section is the same in every direction, and the two final particles are identical:

$$
\frac{\dd\sigma}{\dd\Omega} = \frac{\lambda^2}{64\pi^2s}, \qquad \sigma = \frac12\cdot4\pi\cdot\frac{\lambda^2}{64\pi^2s} = \frac{\lambda^2}{32\pi s} .
$$

Take $m = 135.0\unit{MeV}$, $\lambda = 1$ and momenta of $100.0\unit{MeV}$ in the centre-of-mass frame. Each energy is $168.0\unit{MeV}$, so $\sqrt s = 336.0\unit{MeV}$ and $s = 1.129\times10^5\unit{MeV^2}$. Then $\sigma = 8.81\times10^{-8}\unit{MeV^{-2}}$. To convert, multiply by $(\hbar c)^2 = (197.3\unit{MeV\,fm})^2$:

$$
\sigma = 3.43\times10^{-3}\unit{fm^2} = 34.3\unit{\mu b} ,
$$

with $1\unit{fm^2} = 10\unit{mb}$. The number illustrates the method. Real pions interact strongly and are not described by this model.

**An amplitude from a lifetime.** The formulas also work backwards. The short-lived neutral kaon, of mass $497.6\unit{MeV}$, lives on average $8.954\times10^{-11}\unit{s}$ and decays to $\pi^0\pi^0$ in $30.7\%$ of cases. Its total width is $\hbar/\tau = 6.582\times10^{-22}\unit{MeV\,s}/8.954\times10^{-11}\unit{s} = 7.35\times10^{-12}\unit{MeV}$, and the partial width is $\Gamma = 2.26\times10^{-12}\unit{MeV}$. Each pion of mass $134.98\unit{MeV}$ has $|\vec p_f| = \sqrt{M^2/4 - m_\pi^2} = 209.0\unit{MeV}$. The pions are identical, so $\Gamma = |\vec p_f||\mathcal M|^2/(16\pi M^2)$ and

$$
|\mathcal M| = \sqrt{\frac{16\pi M^2\,\Gamma}{|\vec p_f|}} = 3.67\times10^{-4}\unit{MeV} .
$$

It has the dimension of mass, as $4 - 3 = 1$ requires. Compared with $M$ the ratio is $7.4\times10^{-7}$: this is a weak-interaction decay.

## Checks

- **Dimensions.** $\dd\Pi_2$ and the $2\to2$ amplitude are dimensionless, so $\sigma$ has the dimension of $1/s$, a mass to the power $-2$, which is an area. $\Gamma$ is a mass, which is an inverse time.
- **Threshold.** If the products are heavier than the initial particles, $|\vec p_f| \to 0$ at the minimum energy, and the cross section starts from zero as in the figure. In the opposite case, an exothermic reaction, $\sigma$ grows as $1/|\vec p_i|$ for slow particles, as long as $\mathcal M$ tends to a constant.
- **Unitarity.** Write $S = 1 + i\mathsf T$. Then $S^\dagger S = 1$ becomes $-i(\mathsf T - \mathsf T^\dagger) = \mathsf T^\dagger\mathsf T$. Between equal initial and final states this gives the **optical theorem**, $\operatorname{Im}\mathcal M(\text{forward}) = 2|\vec p_i|\sqrt s\,\sigma_\text{tot}$ in the centre-of-mass frame. In $\phi^4$ theory the right side is $\lambda^2|\vec p_i|/(16\pi\sqrt s)$ at lowest order, or $0.00592$ in the example. The left side comes from the one-loop diagram, whose imaginary part, computed separately, has the same value.

## Common mistakes and limits

- **Forgetting the factor for identical particles,** or applying it twice. Integrate over the full sphere and divide by $n!$, or integrate over distinct configurations only.
- **Using angular formulas in the wrong frame.** $\dd\sigma/\dd\Omega$ above is for the centre-of-mass frame. The total $\sigma$ has the same value in every frame moving along the beam, but angles change.
- **Adding probabilities of diagrams.** Sum all diagrams for one final state first, then square. Probabilities add only for different final states.
- **Ignoring spin.** For particles with spin, sum $|\mathcal M|^2$ over final spins and average over initial ones if the beams are unpolarized.
- **Treating an unstable particle as an asymptotic state.** The decay formula relies on $\Gamma \ll M$, so that the particle lives long enough to be defined.
- **Long-range forces.** With massless exchanged particles, as in the Coulomb force, the total cross section diverges in the forward direction.

## Connections

The amplitudes come from [Feynman diagrams](feynman-diagrams.md) through the [LSZ formula](lsz-reduction-formula.md). The experimental side, with luminosity and event counts, is on the page on [cross sections](../../particle-physics/overview/cross-sections.md). The rate formula is the relativistic form of *Fermi's golden rule*, with the density of states contained in $\dd\Pi_n$. The first realistic application is on the page on *tree-level QED processes*, where spin sums enter as well.
