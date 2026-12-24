---
id: statistical-mechanics/disordered-and-complex-systems/spin-glasses
title: Spin glasses
summary: Magnets with frozen random competing interactions, showing a glassy phase with many metastable states.
prerequisites: [statistical-mechanics/critical-phenomena/ising-model]
tags: [statistical-mechanics, spin-glasses, disorder, frustration, magnetism]
aliases: [vetri di spin, vetro di spin]
references:
  - title: Spin glass
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Spin_glass
    license: CC-BY-SA-4.0
    note: Checked the CuMn and AuFe alloys, the 1972 susceptibility cusp, field-cooled and zero-field-cooled behaviour, ageing, the 1975 solvable model and the applications.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Dissolve a few per cent of manganese in copper. The manganese atoms carry magnetic moments, sit at random places and act on each other through the electrons of the metal. When the alloy is cooled its moments stop fluctuating, each pointing in some direction, but no pattern can be seen: neither all parallel, as in a ferromagnet, nor alternating. The moments are frozen and disordered, like the atoms of window glass, and the material is called a spin glass. Its theory became the model for many problems in which a large number of conflicting demands must be met at once.

## The idea in words

Two ingredients are needed.

The first is **quenched disorder**. The interaction between two moments depends on their distance and changes sign as the distance grows, so some pairs prefer to be parallel and others opposite. The positions, and hence the interactions, were fixed at random when the alloy was made and do not change while the spins move.

The second is **frustration**: it is impossible to satisfy all interactions together. Consider four spins on a square, where three bonds ask for parallel spins and one for opposite spins. Going round the square, the spin must be reversed once, and yet return to its starting value. At least one bond must be violated, and there are several equally good ways to choose which.

In a large sample these choices multiply. The energy, seen as a landscape over all configurations, has a huge number of valleys of nearly equal depth, separated by barriers. On cooling, the system settles in one of them and takes very long to find another.

![Left: four spins with two negative bonds satisfy them all, while with one negative bond one bond is violated. Right: mean number of configurations of the Sherrington-Kirkpatrick model stable against any single spin flip, on a logarithmic scale; enumeration of random samples (squares) follows the exact mean (line), which grows exponentially with the number of spins, while a ferromagnet has two (dotted)](../../../figures/statistical-mechanics/disordered-and-complex-systems/frustration-and-metastable-states.svg)

## Precise statement

Take $N$ spins $s_i=\pm1$ as in the [Ising model](../critical-phenomena/ising-model.md), with energy

$$
E=-\sum_{(ij)}J_{ij}\,s_is_j-h\sum_is_i
$$

where the sum runs over interacting pairs, each counted once, and the field $h$ and the couplings $J_{ij}$ are energies in joules. The $J_{ij}$ are independent random numbers, drawn once and then held fixed. There are two standard choices.

- **Edwards–Anderson model** (1975): spins on a lattice, only nearest neighbours interact, and $J_{ij}$ has mean zero and standard deviation $J$.
- **Sherrington–Kirkpatrick model** (1975): every pair interacts, and $J_{ij}$ is Gaussian with mean zero and variance $J^2/N$. This scaling keeps the energy proportional to $N$. It is the mean-field version.

Two different averages appear. The **thermal average** $\langle\cdot\rangle$ is taken over the spins with the couplings fixed. The **disorder average**, written with a bar, is taken over the couplings afterwards.

The magnetization $m=\frac1N\sum_i\langle s_i\rangle$ vanishes at $h=0$ even when the spins are frozen, because as many point up as down. The quantity that detects freezing is the **Edwards–Anderson order parameter**

$$
q_\text{EA}=\frac1N\sum_i\langle s_i\rangle^2
$$

where the thermal average is restricted to one valley. It is $0$ if every spin fluctuates freely and $1$ if every spin is stuck. A spin glass has $m=0$ and $q_\text{EA}>0$.

## Frustration of a closed loop

A bond is satisfied when $J_{ij}s_is_j>0$. Multiply this quantity over the bonds of a closed loop. Each spin belongs to two bonds and appears squared, so the spins cancel:

$$
\prod_\text{loop}J_{ij}s_is_j=\prod_\text{loop}J_{ij}
$$

If the product of the couplings is negative, the number of violated bonds is odd in every configuration, hence at least one. The loop is **frustrated**, whatever the spins do.

For the square with bonds of strength $J$ this can be counted. Without frustration the $16$ configurations have energies $-4J$ (2 of them), $0$ (12) and $+4J$ (2). With frustration, one violated bond gives $-2J$ (8 configurations) and three give $+2J$ (8). The lowest energy is higher, and the entropy at zero temperature rises from $k_\text{B}\ln2$ to $k_\text{B}\ln8$.

## Two susceptibilities

**The ordinary one.** The response $\chi=\partial m/\partial h$, in $\mathrm{J^{-1}}$, is related to correlations by $\chi=\frac{\beta}{N}\sum_{ij}\left(\langle s_is_j\rangle-\langle s_i\rangle\langle s_j\rangle\right)$, with $\beta=1/k_\text{B}T$. Let the couplings be equally likely to be positive or negative, and take $h=0$. Reversing one spin $s_k$ together with all its couplings leaves the energy unchanged and gives an equally likely sample. Both $\langle s_is_k\rangle$ and $\langle s_i\rangle\langle s_k\rangle$ change sign for $i\ne k$, so their disorder averages vanish. Only the terms $i=j$ survive, where $\langle s_i^2\rangle=1$:

$$
\overline\chi=\frac{1-\overline{q_\text{EA}}}{k_\text{B}T}
$$

Above the transition this is the Curie law $1/k_\text{B}T$ of independent spins. Below it $q_\text{EA}$ grows from zero and $\chi$ bends away. The result is a **cusp**, not a divergence, as Vincent Cannella and John Mydosh reported for iron in gold in 1972.

**The one that diverges.** Neighbouring spins do become correlated, but with random signs that cancel in $\chi$. Squaring removes the signs, which defines the **spin-glass susceptibility**

$$
\chi_\text{SG}=\frac1N\sum_{ij}\overline{\langle s_is_j\rangle^2}
$$

For the Sherrington–Kirkpatrick model above its transition it can be summed. Write each Boltzmann factor as $\cosh\beta J_{ij}\,(1+s_is_j\tanh\beta J_{ij})$. For large $N$, $\langle s_is_j\rangle$ is then a sum over the paths that join $i$ to $j$, each contributing the product of the factors $\tanh\beta J_{kl}\simeq\beta J_{kl}$ along it. In the averaged square, products of two different paths contain some coupling an odd number of times and vanish. A path of $l$ bonds contributes $(\beta^2J^2/N)^l$, and there are about $N^{l-1}$ of them, since $l-1$ intermediate sites are free. Summing over the $N$ possible end points gives $(\beta J)^{2l}$, so

$$
\chi_\text{SG}=\sum_{l=0}^\infty(\beta J)^{2l}=\frac{1}{1-(J/k_\text{B}T)^2}
$$

It diverges at $T_\text{c}=J/k_\text{B}$: a true phase transition, of which the ordinary susceptibility shows only the cusp.

## Worked example: counting metastable states

Call a configuration **metastable** if no single flip lowers its energy, that is if $s_i\sum_jJ_{ij}s_j>0$ for every $i$ (with $h=0$). How many exist in the Sherrington–Kirkpatrick model?

By the symmetry used above, each of the $2^N$ configurations is metastable with the same probability as the one with all spins up. For it, the quantities $\lambda_i=\sum_jJ_{ij}$ are Gaussian, with variance $(N-1)J^2/N$. Two of them share one coupling, so their covariance is $J^2/N$. Such variables can be written as

$$
\lambda_i=J\left(\sqrt{\tfrac{N-2}{N}}\,x_i+\frac{y}{\sqrt N}\right)
$$

with $x_i$ and $y$ independent standard Gaussians. Given $y$, all $\lambda_i$ are positive with probability $\Phi(y/\sqrt{N-2})^N$, where $\Phi$ is the cumulative distribution of the [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md). The mean number is

$$
\overline{\mathcal N}=2^N\int_{-\infty}^\infty\frac{e^{-y^2/2}}{\sqrt{2\pi}}\,\Phi\!\left(\frac{y}{\sqrt{N-2}}\right)^{N}\dd y
$$

For $N=3$ it gives exactly $2$, as it must for a triangle: the ground state and its reversal. For $N=20$ it gives $56.7$, and for $N=100$ it gives $4.7\times10^8$. For large $N$, set $y=u\sqrt N$. The integrand is dominated by the maximum of $\ln\Phi(u)-u^2/2$, at $u=0.506$, and

$$
\overline{\mathcal N}\sim e^{0.199N}
$$

The number is exponential in the size, although it is a vanishing fraction of all $2^N=e^{0.693N}$ configurations.

## Memory of the past

With so many valleys, the state depends on the history. The next figure shows a simulation of the Edwards–Anderson model on a cubic lattice. One sample is cooled in a weak field (**field-cooled**). The other is cooled without field, and the field is applied only at the lowest temperature, before heating (**zero-field-cooled**).

![Magnetization divided by field against temperature in a simulated three-dimensional spin glass; at high temperature the field-cooled (squares) and zero-field-cooled (circles) curves coincide near the Curie law (dashed), and at low temperature the field-cooled curve is flat while the zero-field-cooled one falls](../../../figures/statistical-mechanics/disordered-and-complex-systems/spin-glass-field-cooling.svg)

At high temperature the two procedures agree. At $T=0.6\,J/k_\text{B}$ the values are $0.57/J$ and $0.20/J$, a ratio of almost three. If the formula for $\overline\chi$ is applied to the second value, $q_\text{EA}\simeq1-0.196\times0.6=0.88$: on the time scale of this run the spins are nearly immobile. In equilibrium $q_\text{EA}$ would be smaller.

The curves separate above the critical temperature, about $0.95\,J/k_\text{B}$ according to large simulations, because this run was short and the spins fell out of equilibrium earlier. The same happens in the laboratory. Relaxation also depends on how long the sample has waited below the transition, an effect called **ageing**.

## Checks

**Dimensions.** $J_{ij}$ and $h$ are energies, $q_\text{EA}$, $\chi_\text{SG}$ and $\mathcal N$ are pure numbers, and $\chi$ is an inverse energy.

**No interactions.** For $J=0$ there is no freezing: $q_\text{EA}=0$, $\chi=1/k_\text{B}T$ and $\chi_\text{SG}=1$, since only $i=j$ contributes.

**Ferromagnet for comparison.** There $\langle s_i\rangle=\pm m$ inside a phase, so $q_\text{EA}=m^2$. A nonzero $q_\text{EA}$ signals a spin glass only if $m=0$.

## Common mistakes

- **Thinking that disorder implies frustration.** If $J_{ij}=J\epsilon_i\epsilon_j$ with random signs $\epsilon_i$, every loop has a positive product. Renaming $s_i\to\epsilon_is_i$ gives an ordinary ferromagnet.
- **Averaging over the couplings as if they were thermal variables.** They are frozen. One averages the free energy, not the partition function.
- **Taking the freezing point of one experiment as $T_\text{c}$.** It shifts with the time scale of the measurement.
- **Carrying mean-field results over to real alloys.** Whether the three-dimensional phase has the many equilibrium states of the Sherrington–Kirkpatrick model is still debated. Real moments are also vectors, not Ising spins.

## Connections

The page builds on the [Ising model](../critical-phenomena/ising-model.md), changing only the couplings. Computing the average of $\ln Z$ over disorder requires a new tool, the *replica method*, with which Giorgio Parisi solved the Sherrington–Kirkpatrick model in 1979. He received half of the 2021 Nobel Prize in Physics. The same ideas are used for neural networks that store memories as valleys, for optimization problems with conflicting constraints, and for protein folding.
