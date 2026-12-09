---
id: mechanics/nonlinear-dynamics-and-chaos/standard-map
title: Standard map
summary: The area-preserving map of the periodically kicked rotor, a model for the breakup of KAM curves and the transition to global Hamiltonian chaos as the kick strength grows.
prerequisites: [mechanics/nonlinear-dynamics-and-chaos/poincare-sections]
tags: [hamiltonian-chaos, iterated-maps, kam-theory]
aliases: [mappa standard, mappa di Chirikov]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The standard map, also called the Chirikov–Taylor map, is the simplest model in which one can watch the invariant curves of an integrable system break up under a growing perturbation. Unlike the [logistic map](logistic-map.md) it preserves area, so it describes conservative (Hamiltonian) rather than dissipative dynamics.

## The kicked rotor

A rotor with moment of inertia $I$ receives short kicks of period $T$ whose torque depends on its angle $\theta$:

$$
H(\theta, L, t) = \frac{L^2}{2I} + k\cos\theta\sum_{n=-\infty}^{\infty}\delta(t - nT),
$$

where $L$ is the angular momentum and $k$ the kick strength, with dimensions of energy times time. Between kicks the rotor turns freely; across a kick the angle is unchanged and $L$ jumps by $-\partial/\partial\theta$ of the kick term, that is by $k\sin\theta$. Sampling just after each kick and using the dimensionless momentum $p = LT/I$, the motion becomes

$$
p_{n+1} = p_n + K\sin\theta_n, \qquad \theta_{n+1} = \theta_n + p_{n+1}\pmod{2\pi},
$$

with the single dimensionless parameter $K = kT/I$. Since $\theta$ is periodic and the map is unchanged by $p\to p + 2\pi$, the phase space can be taken to be a torus. The same map describes, approximately, a charged particle crossing a wave packet, the motion of field lines in tokamaks and the dynamics near a separatrix of many other systems.

## Area preservation and fixed points

The Jacobian matrix of $(\theta_n, p_n)\mapsto(\theta_{n+1}, p_{n+1})$ is

$$
M = \begin{pmatrix} 1 + K\cos\theta & 1\\ K\cos\theta & 1\end{pmatrix}, \qquad \det M = (1 + K\cos\theta) - K\cos\theta = 1,
$$

so the map preserves area, as the time-$T$ map of any Hamiltonian flow must ([Liouville's theorem](../hamiltonian-mechanics/liouvilles-theorem.md)). The fixed points have $\sin\theta = 0$ and $p = 0\pmod{2\pi}$. For an area-preserving map the eigenvalues of $M$ are $\lambda$ and $1/\lambda$, so a fixed point is elliptic (stable) when $|\operatorname{tr}M| < 2$ and hyperbolic when $|\operatorname{tr}M| > 2$. Here $\operatorname{tr}M = 2 + K\cos\theta$: the point $\theta = 0$ is hyperbolic for every $K > 0$, while $\theta = \pi$ is elliptic for $0 < K < 4$ and becomes unstable, through a period-doubling, at $K = 4$.

## From KAM curves to global chaos

For $K = 0$ the momentum is constant and each line $p = \text{const}$ is an invariant circle on which $\theta$ advances by $p$ per step: an integrable twist map. Circles with $p/2\pi$ rational consist of periodic orbits; the others are covered densely. For small $K$:

- by Moser's twist theorem, the area-preserving-map version of the [KAM theorem](../integrable-systems-and-perturbations/kam-theorem.md), the circles whose rotation number is sufficiently irrational survive as deformed invariant curves;
- rational circles break into chains of elliptic islands and hyperbolic points (the Poincaré–Birkhoff theorem), surrounded by thin chaotic layers along the separatrices.

Each surviving rotational invariant curve spans the whole $\theta$ circle and, in two dimensions, is a barrier: orbits below it can never cross it. As $K$ grows the curves are destroyed one after another. Greene's residue criterion, supported by extensive numerics and renormalisation theory but not a complete proof, places the destruction of the last one, with golden-mean rotation number, at $K_c\approx 0.9716$. Rigorous computer-assisted bounds bracket this value. For $K > K_c$ no rotational curve remains and $p$ can wander without bound through a connected chaotic sea, though islands of regular motion persist. A crude estimate comes from resonance overlap: near $p = 0$ the map is approximated by the pendulum $H = \tfrac12 p^2 + K\cos\theta$, whose separatrix has half-width $2\sqrt K$; the primary resonances at $p = 0$ and $p = 2\pi$ touch when $4\sqrt K = 2\pi$, that is $K = \pi^2/4\approx 2.47$, an overestimate by a factor of about $2.5$, as is typical of Chirikov's [criterion](../integrable-systems-and-perturbations/resonances-in-hamiltonian-systems.md).

## Worked example and diffusion

With $K = 0.5$, start at $(\theta_0, p_0) = (1, 0.5)$ with $\theta$ in radians. Then $p_1 = 0.5 + 0.5\sin 1 = 0.5 + 0.4207 = 0.9207$ and $\theta_1 = 1 + 0.9207 = 1.9207$. One can check area preservation directly: the image of a small square of side $10^{-3}$ is a parallelogram whose area, $\det M$ times $10^{-6}$, is again $10^{-6}$. For large $K$, successive values of $\sin\theta_n$ are nearly uncorrelated, and $p$ performs a random walk with steps of root-mean-square size $K/\sqrt2$; the mean square spread after $n$ kicks is then approximately $\langle(p_n - p_0)^2\rangle\approx\tfrac12 K^2 n$. Correlations correct this estimate by oscillating factors of order one. The standard map is the main laboratory for [Hamiltonian chaos](hamiltonian-chaos.md).
