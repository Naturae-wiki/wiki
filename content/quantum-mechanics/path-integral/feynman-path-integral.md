---
id: quantum-mechanics/path-integral/feynman-path-integral
title: Feynman path integral
summary: Formulation of quantum mechanics as a sum over all paths weighted by the exponential of the classical action.
prerequisites:
  - quantum-mechanics/path-integral/propagator
tags: [quantum-mechanics, path-integral, action, propagator]
aliases: [integrale sui cammini di Feynman, somma sulle storie]
references:
  - title: Path integral formulation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Path_integral_formulation
    license: CC-BY-SA-4.0
    note: Checked the history (Wiener, Dirac 1933, Feynman 1942 and 1948), the time slicing, the non-differentiable paths and the remarks on the measure.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In classical mechanics a particle that goes from one point to another in a given time follows a definite path, one that makes the action stationary. In quantum mechanics the amplitude for the same journey, the [propagator](propagator.md), receives a contribution from every path that joins the two points. The path integral makes this statement precise. It contains the same physics as the Schrödinger equation, but it uses the classical action in place of operators, and it shows directly how the classical path emerges.

## The idea in words

Send a particle from a source to a screen through a plate with two holes. The amplitude at the screen is the sum of the amplitudes for the two holes. Drill more holes and add more terms. Add more plates, and the sum runs over every choice of one hole in each plate. In the end the plates are so many and so full of holes that nothing is left of them. The particle moves in empty space, and the sum runs over all paths.

Each path contributes a complex number of modulus one, an arrow in the complex plane. Its angle is the action of the path divided by $\hbar$. Neighbouring paths with very different actions have arrows in all directions and cancel. Near the classical path the action hardly changes, the arrows line up, and their sum is large.

Norbert Wiener had already used integrals over paths for Brownian motion. Paul Dirac pointed out the role of the classical Lagrangian in quantum amplitudes in 1933. Richard Feynman turned the remark into a complete formulation in his thesis of 1942 and his article of 1948.

## Precise statement

A particle of mass $m$ moves on a line in a potential energy $V(x)$. For a path $x(t)$ with $x(0) = x'$ and $x(T) = x$, the [action](../../mechanics/lagrangian-mechanics/principle-of-least-action.md) is

$$
S[x(t)] = \int_0^T\Big[\frac m2\,\dot x^2-V(x)\Big]\dd t
$$

in joule seconds. The square brackets in $S[x(t)]$ indicate that $S$ depends on the whole path. The path integral is written

$$
K(x,T;x') = \int\mathcal D[x(t)]\;e^{\mathrm iS[x(t)]/\hbar}
$$

This formula is shorthand for a limit. Divide $T$ into $N$ steps of length $\varepsilon = T/N$, call $x_k$ the position at time $k\varepsilon$, and fix $x_0 = x'$, $x_N = x$. Then

$$
K(x,T;x') = \lim_{N\to\infty}\Big(\frac{m}{2\pi\mathrm i\hbar\varepsilon}\Big)^{N/2}\int\dd x_1\cdots\dd x_{N-1}\;e^{\mathrm iS_N/\hbar}
$$

$$
S_N = \sum_{k=0}^{N-1}\varepsilon\Big[\frac m2\Big(\frac{x_{k+1}-x_k}{\varepsilon}\Big)^2-V(x_k)\Big]
$$

Each integral runs over the whole line. $S_N$ is the action of the broken line through the points $x_k$, with the velocity of each segment and the potential at its start.

## Derivation

**Step 1: cut the time.** With $H = \hat p^2/2m+V(\hat x)$, write $e^{-\mathrm iHT/\hbar} = (e^{-\mathrm iH\varepsilon/\hbar})^N$. Between neighbouring factors insert $\int|x_k\rangle\langle x_k|\,\dd x_k = \mathbb 1$. This is the composition rule of the propagator used $N-1$ times:

$$
K(x,T;x') = \int\dd x_1\cdots\dd x_{N-1}\prod_{k=0}^{N-1}\langle x_{k+1}|e^{-\mathrm iH\varepsilon/\hbar}|x_k\rangle
$$

**Step 2: separate kinetic and potential energy.** The two parts of $H$ do not commute, but the error made by splitting the exponential is of second order in the step:

$$
e^{-\mathrm iH\varepsilon/\hbar} = e^{-\mathrm i\hat p^2\varepsilon/2m\hbar}\,e^{-\mathrm iV(\hat x)\varepsilon/\hbar}+O(\varepsilon^2)
$$

There are $N = T/\varepsilon$ steps, so the total error is of order $N\varepsilon^2 = T\varepsilon$ and vanishes as $N\to\infty$. (For well-behaved potentials this argument is made rigorous by the Trotter product formula.)

**Step 3: evaluate one step.** Acting on $|x_k\rangle$, the potential factor is the number $e^{-\mathrm iV(x_k)\varepsilon/\hbar}$. What remains is the free propagator for the time $\varepsilon$:

$$
\langle x_{k+1}|e^{-\mathrm iH\varepsilon/\hbar}|x_k\rangle\approx\sqrt{\frac{m}{2\pi\mathrm i\hbar\varepsilon}}\,\exp\Big\{\frac{\mathrm i\varepsilon}{\hbar}\Big[\frac m2\Big(\frac{x_{k+1}-x_k}{\varepsilon}\Big)^2-V(x_k)\Big]\Big\}
$$

**Step 4: multiply.** The exponents add up to $\mathrm iS_N/\hbar$ and the prefactors give the power $N/2$. This is the stated formula. The operators have disappeared, and only numbers are left.

## Worked example 1: how far from the classical path?

An electron with kinetic energy $1\unit{eV}$ travels freely for $T = 10\unit{fs}$ and covers $5.93\unit{nm}$. The classical path is straight, and its phase is $S/\hbar = 15.2\unit{rad}$. Now bend the path by adding $A\sin(\pi t/T)$, which leaves the ends fixed. The term of $\dot x^2$ linear in $A$ integrates to zero, and the average of the squared cosine is $\tfrac12$, so the action grows by

$$
\Delta S = \frac m2\cdot\frac{\pi^2A^2}{T^2}\cdot\frac T2 = \frac{\pi^2mA^2}{4T}
$$

The extra phase reaches $1\unit{rad}$ at $A_1 = \tfrac2\pi\sqrt{\hbar T/m} = 0.685\unit{nm}$, more than a tenth of the distance travelled. At $A = 3A_1 = 2.05\unit{nm}$ it is $9\unit{rad}$. The figure adds the arrows of this one-parameter family of paths. The paths with $|A|<A_1$ alone give a sum $1.08$ times as long as the total. The others wind up in the two spirals and largely cancel.

For a dust grain of $10^{-12}\unit{kg}$ observed for $1\unit{ms}$ the same formula gives $A_1 = 2\times10^{-13}\unit{m}$, far less than the size of an atom. Its trajectory looks sharp.

![Left: the straight classical path of the electron and paths bent sideways, with extra phases of 1 and 9 radians. Right: the arrows of all the bent paths added one after another; the nearly straight middle part comes from paths close to the classical one, and distant paths wind up in the spirals. The long arrow is the total](../../../figures/quantum-mechanics/path-integral/paths-and-phasors.svg)

## Worked example 2: the sum over all paths of an oscillator

For $V = \tfrac12m\omega^2x^2$ and $x = x' = 0$, $S_N$ is a quadratic form in $x_1,\dots,x_{N-1}$: it equals $\tfrac{m}{2\varepsilon}\sum_{jk}x_jM_{jk}x_k$, where the matrix $M$ has $2-\omega^2\varepsilon^2$ on the diagonal and $-1$ next to it. The Gaussian integral over $N-1$ variables gives $(2\pi\mathrm i\hbar\varepsilon/m)^{(N-1)/2}/\sqrt{\det M}$, and therefore

$$
K_N = \sqrt{\frac{m}{2\pi\mathrm i\hbar D_N}},\qquad D_N = \varepsilon\det M
$$

Expanding the determinant along its last row gives a recursion with $D_0 = 0$ and $D_1 = \varepsilon$:

$$
D_{k+1} = (2-\omega^2\varepsilon^2)\,D_k-D_{k-1}
$$

Rewritten as $(D_{k+1}-2D_k+D_{k-1})/\varepsilon^2 = -\omega^2D_k$, it becomes $\ddot D = -\omega^2D$ with $D(0) = 0$ and $\dot D(0) = 1$ when $\varepsilon\to0$. Hence $D(T) = \sin(\omega T)/\omega$ and, for $0<\omega T<\pi$,

$$
K(0,T;0) = \sqrt{\frac{m\omega}{2\pi\mathrm i\hbar\sin\omega T}}
$$

The convergence for $\omega T = 1$, where the exact $\omega D$ is $0.84147$, is quick:

| $N$ | $\omega D_N$ | $\lvert K_N\rvert/\lvert K\rvert$ |
|---|---|---|
| 1 | 1.00000 | 0.9173 |
| 2 | 0.87500 | 0.9807 |
| 4 | 0.84955 | 0.9952 |
| 10 | 0.84275 | 0.9992 |
| 100 | 0.84148 | 1.0000 |

## Checks

**Free particle.** For $\omega\to0$ the recursion gives $D_N = N\varepsilon = T$ for every $N$, and $K = \sqrt{m/2\pi\mathrm i\hbar T}$, the free propagator between coinciding points.

**Dimensions.** $m/\hbar\varepsilon$ has units $\mathrm{m^{-2}}$. The prefactor supplies $\mathrm{m^{-N}}$, the integrals $\mathrm{m^{N-1}}$, and the product is $\mathrm{m^{-1}}$, right for a propagator in one dimension.

**Energies.** Expand $K$ for the oscillator in powers of $e^{-\mathrm i\omega T}$. Since $2\mathrm i\sin\omega T = e^{\mathrm i\omega T}(1-e^{-2\mathrm i\omega T})$, the first factor is $e^{-\mathrm i\omega T/2}$ and the following ones differ by $e^{-2\mathrm i\omega T}$. These are the energies $\tfrac12\hbar\omega,\tfrac52\hbar\omega,\dots$ of the states that do not vanish at $x = 0$.

## Common mistakes

- **Thinking that the particle takes only the path of least action.** All paths have the same weight in modulus. The classical one is singled out by its neighbours, which share its phase.
- **Adding probabilities.** The sum is over amplitudes, and the square is taken once, at the end.
- **Imagining smooth paths.** In one step the typical displacement is about $\sqrt{\hbar\varepsilon/m}$, because then the kinetic phase is of order one. The velocity, about $\sqrt{\hbar/m\varepsilon}$, grows without limit as $\varepsilon\to0$. For an electron it is $3.4\times10^6\unit{m/s}$ for steps of $0.01\unit{fs}$, and ten times larger for steps a hundred times shorter. The important paths are continuous but have no velocity.
- **Treating $\mathcal D[x(t)]$ as an ordinary volume.** The prefactor has no limit of its own, and only its product with the integrals does. No true measure on the space of paths has the weight $e^{\mathrm iS/\hbar}$. With imaginary time the weight becomes a decreasing exponential, and Wiener's measure gives a rigorous meaning to the sum.

## Limits and connections

The simple formula holds for $H = \hat p^2/2m+V(\hat x)$. In a magnetic field, or on a curved space, the points at which the action is evaluated within each step matter, because the paths are so rough. Few path integrals can be done exactly; most of those are Gaussian or can be reduced to Gaussians.

The *Semiclassical limit of the path integral* applies the [stationary phase method](../../analysis/complex-analysis/saddle-point-and-stationary-phase-methods.md) to the sum over paths. In imaginary time the path integral gives the *partition function* of statistical mechanics and is the basis of numerical simulations. In quantum field theory the paths are replaced by field configurations, whose action is built from a [Lagrangian density](../../mechanics/classical-field-theory/lagrangian-density.md).
