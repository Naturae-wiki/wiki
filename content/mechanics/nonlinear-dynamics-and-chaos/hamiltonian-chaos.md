---
id: mechanics/nonlinear-dynamics-and-chaos/hamiltonian-chaos
title: Hamiltonian chaos
summary: Irregular motion in conservative systems, born at homoclinic tangles near separatrices and coexisting with KAM tori and islands of regular motion in a mixed phase space.
prerequisites: [mechanics/integrable-systems-and-perturbations/kam-theorem]
tags: [hamiltonian-chaos, kam-theory, chaos]
aliases: [caos hamiltoniano]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Chaos in conservative systems differs from the dissipative kind in one basic respect: phase-space volume is preserved ([Liouville's theorem](../hamiltonian-mechanics/liouvilles-theorem.md)), so there are no attractors. Chaotic orbits do not settle on a fractal set but wander through regions of positive volume, the chaotic seas, which are interleaved with regions of regular motion on invariant tori. This "mixed" phase space is the generic situation for Hamiltonian systems with two or more degrees of freedom.

## Where chaos starts: homoclinic tangles

Consider a two-degree-of-freedom system reduced to an area-preserving Poincaré map, with a hyperbolic fixed point $X$. Its **stable manifold** $W^s$ is the set of points whose iterates approach $X$, and its **unstable manifold** $W^u$ the set approaching $X$ under backward iteration. In an integrable system, such as the pendulum, $W^s$ and $W^u$ join smoothly into a single separatrix. Under a generic perturbation they intersect transversally at a **homoclinic point** $h$. Because both manifolds are invariant, every iterate of $h$ is also an intersection point, so there are infinitely many; and since the map preserves area while the iterates crowd towards $X$, the lobes between them must become ever longer and thinner, folding back into a dense web called the homoclinic tangle. The Smale–Birkhoff theorem, stated here without proof, says that a transversal homoclinic point implies an invariant set on which some power of the map is equivalent to a Smale horseshoe, which contains periodic orbits of arbitrarily long period and orbits that follow any prescribed sequence of visits to two regions. This is the mechanism behind the chaotic layers that surround every separatrix of a perturbed [resonance](../integrable-systems-and-perturbations/resonances-in-hamiltonian-systems.md).

## Structure of a mixed phase space

The [KAM theorem](../integrable-systems-and-perturbations/kam-theorem.md) and the Poincaré–Birkhoff theorem together give a self-similar picture, best seen in the [standard map](standard-map.md):

- invariant tori with sufficiently irrational frequencies survive, slightly deformed;
- each resonant torus breaks into a chain of elliptic islands alternating with hyperbolic points;
- each island is itself a small nearly integrable system, with its own surviving tori, island chains and chaotic layers, on smaller and smaller scales;
- the chaotic layers widen as the perturbation grows and merge into a chaotic sea once the barriers between them are destroyed.

The [Lyapunov exponents](lyapunov-exponents.md) come in pairs $\pm\lambda$, and on a chaotic orbit the largest is positive. Near the boundaries of islands, chaotic orbits can stick for very long times, which makes transport and correlation decay slower than exponential (often algebraic). With two degrees of freedom the two-dimensional KAM tori separate each three-dimensional energy surface, so a chaotic region bounded by tori is confined. With three or more degrees of freedom they do not, and a connected web of chaotic layers allows extremely slow drift of the actions, known as **Arnold diffusion**, which Arnold demonstrated in a specially constructed example in 1964 and which is believed to be generic.

Stronger statistical properties form a hierarchy, ergodic, mixing, K-system, Bernoulli, each stronger than the last. Mixed systems are not ergodic on the energy surface, because the tori have positive measure. Some strongly chaotic systems without any tori are proved to be ergodic and mixing, notably Sinai's dispersing billiards; the corresponding statement for a gas of hard spheres (the Boltzmann–Sinai hypothesis) has been proved only under additional technical conditions.

## Worked example: the Hénon–Heiles system

Hénon and Heiles studied the motion of a star in an axisymmetric galaxy with the model Hamiltonian

$$
H = \tfrac12\left(p_x^2 + p_y^2\right) + \tfrac12\left(x^2 + y^2\right) + x^2 y - \tfrac13 y^3,
$$

in dimensionless units, where $(x, y)$ are coordinates in a meridian plane and $(p_x, p_y)$ their momenta. The potential $V = \tfrac12(x^2 + y^2) + x^2y - \tfrac13y^3$ has critical points where $\partial V/\partial x = x(1 + 2y) = 0$ and $\partial V/\partial y = y + x^2 - y^2 = 0$. Besides the minimum at the origin these are $(0, 1)$, and $(\pm\sqrt3/2, -1/2)$, where $x^2 = y^2 - y = 1/4 + 1/2 = 3/4$. All three are saddles at the same height,

$$
V(0, 1) = \tfrac12 - \tfrac13 = \tfrac16, \qquad V\!\left(\pm\tfrac{\sqrt3}{2}, -\tfrac12\right) = \tfrac12\cdot 1 - \tfrac34\cdot\tfrac12 + \tfrac1{24} = \tfrac16,
$$

so for energies $E < 1/6$ the motion is bounded inside a triangle. Plotting Poincaré sections at $x = 0$, Hénon and Heiles found that at $E = 1/12$ nearly all orbits lie on smooth invariant curves, at $E = 1/8$ a large chaotic sea surrounds a few island chains, and close to $E = 1/6$ almost the whole accessible section is chaotic. **Limiting case:** for small $E$ the cubic terms, of relative size about $\sqrt{E}$, are negligible and the system tends to two uncoupled harmonic oscillators of equal frequency, which is integrable.
