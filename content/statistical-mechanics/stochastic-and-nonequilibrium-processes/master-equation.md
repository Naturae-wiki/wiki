---
id: statistical-mechanics/stochastic-and-nonequilibrium-processes/master-equation
title: Master equation
summary: The equation governing probabilities of a system jumping between discrete states.
prerequisites: [statistical-mechanics/stochastic-and-nonequilibrium-processes/brownian-motion]
tags: [statistical-mechanics, master-equation, detailed-balance, markov-process, stochastic-processes]
aliases: [equazione maestra, master equation]
references:
  - title: Master equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Master_equation
    license: CC-BY-SA-4.0
    note: Checked the definition, the destination-source index order, the zero eigenvalue, detailed balance, the 1940 origin of the name and the link to the Fokker-Planck equation.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An atom changes energy level, a molecule switches between two shapes, a vacancy hops from site to site in a crystal. In each case the system sits in one of a list of states and, at unpredictable moments, jumps to another. The master equation is the bookkeeping of such jumps. It says how the probability of each state changes in time, given the rates of the jumps.

## The idea in words

Picture a large number of identical systems, each in one of several rooms. In every short interval a few systems leave each room and a few arrive from the others. The population of a room grows by the arrivals and shrinks by the departures. The master equation is this balance of **gain and loss**, written for probabilities instead of head counts.

One assumption makes it simple: the chance of a jump depends only on the present state, not on how or when the system got there. This is the **Markov property**. It is reasonable when the surroundings forget quickly compared with the time between jumps. A molecule that has waited a long time in one shape is then no more "due" for a change than one that has just arrived.

The name goes back to a paper of 1940 by Nordsieck, Lamb and Uhlenbeck.

## Precise statement

Label the states by $n = 1,2,\dots$ and let $P_n(t)$ be the probability that the system is in state $n$ at time $t$. Let $W_{nm}$, for $n\ne m$, be the **transition rate** from state $m$ to state $n$: if the system is in $m$, the probability that it jumps to $n$ in a short time $\dd t$ is $W_{nm}\,\dd t$. A rate is non-negative and is measured in $\mathrm{s^{-1}}$. The master equation is

$$
\frac{\dd P_n}{\dd t} = \sum_{m\ne n}\left(W_{nm}P_m - W_{mn}P_n\right)
$$

The first term is the gain of state $n$ from all others, and the second is its loss. Beware of the order of the indices: here the destination comes first, while other texts write the source first.

**Matrix form.** Define the diagonal elements $W_{nn} = -\sum_{m\ne n}W_{mn}$, minus the total rate of leaving $n$. The equation becomes $\dot P_n = \sum_mW_{nm}P_m$, a [linear system of differential equations](../../differential-equations/ordinary-differential-equations/linear-systems-of-odes.md) with constant coefficients if the rates do not depend on time. Every column of $W$ sums to zero.

## Derivation

Consider the probability $P_n(t+\dd t)$. The system can be in $n$ at time $t+\dd t$ in two ways, up to terms of order $\dd t^2$ in which two jumps occur:

- it was in another state $m$ and jumped to $n$, with probability $P_m\,W_{nm}\,\dd t$;
- it was already in $n$ and did not leave, with probability $P_n\left(1-\sum_{m\ne n}W_{mn}\,\dd t\right)$.

The Markov property was used to multiply $P_m$ by a rate that does not depend on the past. Adding the contributions gives

$$
P_n(t+\dd t) = P_n(t) + \sum_{m\ne n}W_{nm}P_m\,\dd t - \sum_{m\ne n}W_{mn}P_n\,\dd t
$$

Subtracting $P_n(t)$ and dividing by $\dd t$ yields the master equation.

**Conservation.** Summing over $n$, each product $W_{nm}P_m$ appears once as a gain of $n$ and once as a loss of $m$. The terms cancel, so $\sum_nP_n$ stays equal to one.

**Waiting times.** Let $r = \sum_{m\ne n}W_{mn}$ be the total rate of leaving state $n$, and $S(t)$ the probability that a system which entered it at time $0$ is still there. Then $\dot S = -rS$, so $S = e^{-rt}$, and the mean waiting time is $1/r$. Exponential waiting times are the signature of a Markov jump process.

## Stationary states and detailed balance

A **stationary** distribution has $\dot P_n = 0$ for every $n$: the total gain equals the total loss. For constant rates and finitely many states, each reachable from every other through a chain of jumps, it exists, is unique, and is approached from any starting distribution.

Thermal equilibrium satisfies a stronger condition, **detailed balance**. For ordinary systems without magnetic fields or rotation, it follows from the reversibility of the microscopic motion. The exchange is balanced separately for each pair of states:

$$
W_{nm}\,P_m^\text{eq} = W_{mn}\,P_n^\text{eq}
$$

For a system in contact with a heat bath at temperature $T$, the equilibrium probabilities are $P_n^\text{eq} = e^{-E_n/k_\text{B}T}/Z$, where $E_n$ is the energy of state $n$, $k_\text{B}$ the Boltzmann constant and $Z$ the [partition function](../canonical-and-grand-canonical-ensembles/partition-function.md). Hence

$$
\frac{W_{nm}}{W_{mn}} = e^{-(E_n-E_m)/k_\text{B}T}
$$

Thermodynamics fixes the *ratio* of the two rates, not their size.

**Approach to equilibrium.** Let $q_n = P_n/P_n^\text{eq}$ and define $K = \sum_nP_n\ln q_n$, which is zero in equilibrium and positive otherwise. Since $\sum_n\dot P_n = 0$, its derivative is $\dot K = \sum_n\dot P_n\ln q_n$. By detailed balance the numbers $S_{nm} = W_{nm}P_m^\text{eq}$ are symmetric, and the master equation reads $\dot P_n = \sum_mS_{nm}(q_m-q_n)$. Exchanging the names $n$ and $m$ and taking half the sum of the two forms,

$$
\frac{\dd K}{\dd t} = -\frac12\sum_{n,m}S_{nm}\,(q_m-q_n)(\ln q_m-\ln q_n)\le0
$$

because $\ln$ is an increasing function and the two brackets have the same sign. The distribution moves towards equilibrium and never away from it.

## Worked example: a two-level system

Level 2 lies $0.050\unit{eV}$ above level 1, and the bath is at $300\unit K$. Suppose the downward rate is $W_{12} = 1.0\times10^6\unit{s^{-1}}$. Here $\Delta E/k_\text{B}T = 1.93$, so detailed balance fixes the upward rate:

$$
W_{21} = W_{12}\,e^{-1.93} = 1.45\times10^5\unit{s^{-1}}
$$

Since $P_1 = 1-P_2$, one equation is enough:

$$
\frac{\dd P_2}{\dd t} = W_{21}(1-P_2) - W_{12}P_2 = W_{21} - (W_{12}+W_{21})\,P_2
$$

Its solution relaxes exponentially,

$$
P_2(t) = P_2^\text{eq} + \left[P_2(0)-P_2^\text{eq}\right]e^{-t/\tau},\qquad \tau = \frac{1}{W_{12}+W_{21}},\qquad P_2^\text{eq} = \frac{W_{21}}{W_{12}+W_{21}}
$$

The numbers are $\tau = 0.87\unit{\mu s}$ and $P_2^\text{eq} = 0.126$. A system that starts in level 1 has $P_2 = 0.086$ after $1.0\unit{\mu s}$. The relaxation rate is the *sum* of the two rates, so the system relaxes faster than either jump taken alone.

![Left: probability of the upper level of the two-level system against time, starting from the upper and from the lower level; both curves reach the same equilibrium value, and the thin lines are the fractions found among 200 simulated systems. Right: probabilities of the sites reached by hopping on a line at wt = 2.5 (bars), compared with the Gaussian solution of the diffusion equation (dashed)](../../../figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/master-equation-relaxation.svg)

## From hopping to diffusion

Let a particle hop on a line of sites with spacing $b$, at rate $w$ to each neighbour. The master equation is

$$
\frac{\dd P_n}{\dd t} = w\left(P_{n+1}+P_{n-1}-2P_n\right)
$$

Multiply by $n^2$ and sum. Relabelling the sites gives $\frac{\dd}{\dd t}\langle n^2\rangle = w\sum_nP_n\left[(n-1)^2+(n+1)^2-2n^2\right] = 2w$. A particle starting at $n = 0$ therefore has $\langle x^2\rangle = b^2\langle n^2\rangle = 2wb^2t$ at all times. Comparison with $\langle x^2\rangle = 2Dt$ from [Brownian motion](brownian-motion.md) identifies the diffusion coefficient $D = wb^2$.

When $P_n$ varies slowly from site to site, the bracket is approximately $b^2\,\partial^2P/\partial x^2$ and the master equation turns into the [diffusion equation](../../differential-equations/partial-differential-equations/heat-equation.md). The right side of the figure shows that the agreement is already good at $wt = 2.5$, after five hops on average. The central probability is $0.184$, against $0.178$ for the Gaussian.

## Checks

**Dimensions.** Both sides of the master equation are in $\mathrm{s^{-1}}$, because probabilities are pure numbers. The product $wb^2$ is in $\mathrm{m^2/s}$.

**Temperature limits.** In the two-level system, $T\to0$ gives $W_{21}\to0$ and $P_2^\text{eq}\to0$: everything ends in the lower level. As $T\to\infty$ the two rates become equal and $P_2^\text{eq}\to\tfrac12$.

**One-way decay.** With $W_{21} = 0$ and $P_2(0) = 1$ the solution is $P_2 = e^{-W_{12}t}$, the law of radioactive decay.

## Common mistakes

- **Reading a rate as a probability.** $W_{nm}$ has units and can exceed one. Only $W_{nm}\,\dd t$, for small $\dd t$, is a probability.
- **Assuming that every stationary state is an equilibrium.** Take three states on a ring with clockwise rate $3\unit{s^{-1}}$ and anticlockwise rate $1\unit{s^{-1}}$. By symmetry the stationary probabilities are all $\tfrac13$, but a net current of $(3-1)/3 = 0.67$ jumps per second crosses each link of the ring for ever. Detailed balance fails, and something outside must supply energy.
- **Confusing constant probabilities with frozen systems.** In equilibrium the jumps continue. Only their averages balance.
- **Using it when memory matters.** If the waiting times are not exponential, the listed states are not a complete description and further states or a memory term are needed.
- **Forgetting quantum coherence.** The equation contains probabilities and no phases. When superpositions of the levels matter, one needs an equation for the density matrix.

## Connections

The master equation is the continuous-time version of a [Markov chain](../../probability-and-statistics/stochastic-processes/markov-chains.md). For small and frequent jumps it becomes the *Fokker-Planck equation*, of which the hopping example is the simplest case. The decrease of $K$ is the analogue of the *H-theorem* for gases. Rates that obey detailed balance are also the basis of Monte Carlo simulations of models such as the *Ising model*.
