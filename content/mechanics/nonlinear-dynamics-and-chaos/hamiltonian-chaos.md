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
Friction simplifies. A system that loses energy forgets its beginnings and settles on an attractor. Without friction nothing is forgotten: no motion dies out, and there is nothing to settle on. Chaos still occurs, but with a different face. **In a conservative system chaotic and regular motions live side by side at the same energy**, and which one you get depends only on where you start. The picture to keep in mind is an archipelago: islands of orderly motion in a chaotic sea, each island with its own smaller islands along its shore. This page explains where the sea comes from and follows its rise in a famous example.

## What is special about conservative chaos

By [Liouville's theorem](../hamiltonian-mechanics/liouvilles-theorem.md) the flow of a Hamiltonian system preserves phase-space volume. Three consequences follow.

- **No attractors.** A set of starting states can be stretched and folded, but not squeezed into a smaller volume. The fractal [strange attractors](strange-attractors.md) of dissipative systems cannot form.
- **Paired exponents.** The [Lyapunov exponents](lyapunov-exponents.md), the average rates (in $\unit{s^{-1}}$) at which nearby orbits separate, come in pairs $+\lambda$, $-\lambda$. Stretching in one direction is matched by contraction in another. The direction along the flow and the one across energy surfaces have exponent zero.
- **At least two degrees of freedom.** With one degree of freedom and constant energy, orbits are level curves of $H$ in a plane and cannot be chaotic. With two, the energy surface has three dimensions and there is room for tangles. A periodic driving force can take the place of the second degree of freedom.

## Where chaos starts: the homoclinic tangle

A two-degree-of-freedom system can be reduced to an area-preserving map by a [Poincaré section](poincare-sections.md). Let $X$ be a hyperbolic fixed point of this map, such as the unstable upright position of a pendulum. Two curves pass through it. The **unstable manifold** $W^u$ consists of the points that came from $X$ in the distant past; the **stable manifold** $W^s$ consists of those that will approach $X$ in the distant future.

In an integrable system the two coincide and form a smooth separatrix. This is a delicate arrangement, and a generic perturbation destroys it: $W^u$ and $W^s$ then cross at an angle, at a **homoclinic point** $h$.

One crossing forces infinitely many. Both curves are invariant, so the image of $h$ under the map lies on both, and so does every later and earlier image. These points crowd towards $X$ without ever reaching it. Between successive crossings the curves enclose **lobes**. The map carries each lobe onto another one and preserves its area, while the crossings get closer and closer together. The lobes must therefore grow long and thin, and they stretch along $W^u$, cutting through $W^s$ again and again.

![Unstable (solid) and stable (dashed) manifolds of the hyperbolic point X of the standard map; the points X at $\theta = 0$ and $\theta = 2\pi$ are the same state. Left, K = 0.2: the two curves cannot be told apart at this scale. Right, K = 1.3: they cross at h and at its images (open circles), which crowd towards X while the lobes between them become long and thin.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/homoclinic-tangle.svg)

The right panel shows this for the [standard map](standard-map.md) at $K = 1.3$. The crossing at $\theta = \pi$ has $p = 1.970$, and the angular distances of its next images from $X$ are $1.172$, $0.400$, $0.135$ and $0.046$. Each is roughly a third of the one before, as expected: the contraction factor at $X$ is $1/\lambda_X = 0.338$, where $\lambda_X = 2.962$ is the larger eigenvalue of the map linearised there.

The Smale–Birkhoff theorem, quoted without proof, turns the picture into a statement about chaos. A transversal homoclinic point implies a set of orbits on which some power of the map acts like a *Smale horseshoe*: for any prescribed random-looking sequence of visits to two small regions, there is an orbit that follows it. This is the origin of the chaotic layer around every separatrix of a perturbed [resonance](../integrable-systems-and-perturbations/resonances-in-hamiltonian-systems.md).

## The mixed phase space

Combining the tangle with the [KAM theorem](../integrable-systems-and-perturbations/kam-theorem.md) gives the general picture of a nearly integrable system:

- tori with sufficiently irrational frequency ratios survive, slightly deformed;
- each resonant torus is replaced by a chain of islands, with a chaotic layer along its separatrix;
- each island is a small nearly integrable system of its own, with its own tori, island chains and layers, and so on to ever smaller scales;
- as the perturbation grows, the layers widen, the tori between them break, and the layers merge into a sea.

With two degrees of freedom the surviving tori confine the chaotic layers between them. With three or more they do not, and orbits may creep along the connected web of layers. This is *Arnold diffusion*, which Arnold demonstrated in a specially constructed example in 1964.

## Worked example: the Hénon–Heiles system

In 1964 Hénon and Heiles asked whether a star moving in a galaxy has a third conserved quantity besides energy and angular momentum. They studied the model

$$
H = \tfrac12\left(p_x^2 + p_y^2\right) + V, \qquad V(x,y) = \tfrac12\left(x^2 + y^2\right) + x^2y - \tfrac13y^3 ,
$$

in dimensionless units, where $x$, $y$ are coordinates in a plane and $p_x$, $p_y$ the momenta.

**Which energies are bounded?** The critical points of $V$ satisfy $x(1+2y) = 0$ and $y + x^2 - y^2 = 0$. Besides the minimum at the origin they are $(0,1)$ and $(\pm\sqrt3/2,-1/2)$, all three saddles, and

$$
V(0,1) = \tfrac12-\tfrac13 = \tfrac16, \qquad V\!\left(\pm\tfrac{\sqrt3}2,-\tfrac12\right) = \tfrac12 - \tfrac38 + \tfrac1{24} = \tfrac16 .
$$

For $E<1/6$ a star that starts near the centre is held inside a triangular region with these corners.

![Sections of the Hénon–Heiles system: the values of y and $p_y$ each time an orbit crosses x = 0 with positive $p_x$. The outer line bounds the region allowed by the energy. At E = 1/12 every orbit shown seems to lie on smooth curves, although the one started at y = −0.12, $p_y$ = 0 really moves in a very thin chaotic layer. At E = 1/8 one chaotic orbit (large dots) wanders around islands of regular orbits (small dots). Just below E = 1/6 a single orbit covers almost everything.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/henon-heiles-sections.svg)

**How fast does the sea rise?** The table comes from starting orbits on a grid of spacing $0.04$ in the $(y,p_y)$ section, integrating each for $3000$ time units and calling it chaotic if its Lyapunov exponent over that time exceeds $0.012$. The last column is the median over the chaotic orbits. The cut-off is a choice, so the percentages are estimates.

| $E$ | chaotic orbits | typical exponent $\lambda$ |
|---|---|---|
| $1/12$ | $1\%$ | $0.015$ |
| $1/10$ | $9\%$ | $0.026$ |
| $1/8$ | $56\%$ | $0.051$ |
| $1/6$ | $97\%$ | $0.13$ |

**What the exponent means.** At $E = 1/8$ an initial error of $10^{-6}$ grows to order $1$ in about $\ln(10^6)/0.051 = 270$ time units, some $43$ small oscillations of period $2\pi$. For a regular orbit the error grows only in proportion to time.

**Limiting case.** For small $E$ the coordinates are of size $\sqrt E$ and the cubic terms are smaller than the quadratic ones by that same factor. The system tends to two identical uncoupled oscillators, which is integrable.

## Common mistakes and limits

- **"Chaotic means ergodic."** An ergodic system has almost every orbit exploring the whole energy surface evenly. A system with a positive measure of tori does not. Ergodicity has been proved for some special systems without tori, such as Sinai's dispersing billiards.
- **"The chaotic sea is proved to have positive area."** Pictures leave little doubt, but for the standard map this was an open problem for decades. Preprints of 2026 announce a proof for sufficiently large $K$; the only explicit bound is astronomical. At the moderate $K$ of the pictures, what is proved is that chaotic orbits exist.
- **Trusting short runs.** Chaotic orbits can stick near an island for a very long time and look regular. This also makes correlations decay slowly, often as a power of time.
- **Trusting any integrator.** A method that does not respect the Hamiltonian structure can add false damping; long runs use [symplectic integrators](../../numerical-analysis/differential-equations/symplectic-integrators.md).

## Connections

This page builds on the [KAM theorem](../integrable-systems-and-perturbations/kam-theorem.md) and uses the [standard map](standard-map.md) as its laboratory. The same mixture of order and chaos appears in the [three-body problem](../gravitation-and-central-forces/three-body-problem.md).
