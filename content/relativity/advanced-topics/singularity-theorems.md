---
id: relativity/advanced-topics/singularity-theorems
title: Singularity theorems
summary: Theorems of Penrose and Hawking showing that singularities are generic under reasonable conditions.
prerequisites: [relativity/solutions/event-horizons, relativity/foundations-of-general-relativity/geodesics]
tags: [general-relativity, singularities, trapped-surface, geodesic-incompleteness, energy-conditions, raychaudhuri-equation]
aliases: [teoremi sulle singolarità, teoremi di Penrose e Hawking]
references:
  - title: Penrose–Hawking singularity theorems
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Penrose%E2%80%93Hawking_singularity_theorems
    license: CC-BY-SA-4.0
    note: "Penrose 1965, hypotheses of the null version (null energy condition, noncompact Cauchy surface, closed trapped surface), strong energy condition for the Big Bang version, Nobel Prize 2020."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A perfectly spherical ball of dust collapses to a point. But no star is perfectly spherical. If a hundred people run towards the exact centre of a square, they collide. Give each a small random push sideways, and they miss each other and run out on the far side. Could a real star do the same: contract, swirl, and bounce, with no singularity? The same doubt applied to the Big Bang, which might have been a feature of the very symmetric models used to describe it.

In 1965 Roger Penrose showed that symmetry is not the point. Once gravity has become strong enough to turn back even light, something must break down, whatever the shape. Stephen Hawking soon applied similar reasoning to the expanding universe. For his result on black holes Penrose received half of the 2020 Nobel Prize in Physics.

## What counts as a singularity

One would like to say "a place where the curvature is infinite", but such a place is not part of spacetime. The theorems use a more careful idea. Follow a freely falling body, or a light ray. If its [geodesic](../foundations-of-general-relativity/geodesics.md) cannot be continued beyond a finite proper time (for light, a finite affine parameter), though spacetime has not been cut short artificially, the geodesic is **incomplete**. The history of that body just ends, or just begins. A spacetime with an incomplete timelike or null geodesic is called singular. In the Schwarzschild black hole every body that has crossed the horizon has such an end, at $r = 0$.

## Gravity focuses

We use signature $(-,+,+,+)$. Take a cloud of freely falling particles, each with four-velocity $U^\mu$, not rotating about one another. Its **expansion** $\theta = \nabla_\mu U^\mu$, in $\mathrm{s^{-1}}$, is the rate $\dot V/V$ at which a small ball of particles changes volume. How does it change along a path? Write

$$
\frac{\dd\theta}{\dd\tau} = U^\nu\nabla_\nu\nabla_\mu U^\mu = U^\nu\nabla_\mu\nabla_\nu U^\mu-R_{\sigma\nu}U^\sigma U^\nu .
$$

The [Ricci tensor](../foundations-of-general-relativity/ricci-tensor.md) appears because the two derivatives do not commute: $(\nabla_\mu\nabla_\nu-\nabla_\nu\nabla_\mu)U^\mu = R_{\sigma\nu}U^\sigma$. In the first term, move $U^\nu$ inside the derivative:

$$
U^\nu\nabla_\mu\nabla_\nu U^\mu = \nabla_\mu\left(U^\nu\nabla_\nu U^\mu\right)-\left(\nabla_\mu U^\nu\right)\left(\nabla_\nu U^\mu\right).
$$

The bracket $U^\nu\nabla_\nu U^\mu$ is zero for free fall. What remains is the product of the matrix $\nabla_\mu U^\nu$ with itself. In the local frame moving with the particles only its $3\times3$ spatial part is non-zero, and without rotation this is symmetric. With eigenvalues $h_1,h_2,h_3$, the product is $h_1^2+h_2^2+h_3^2$, while $\theta = h_1+h_2+h_3$. Since $\sum h_i^2\ge\frac13(\sum h_i)^2$,

$$
\frac{\dd\theta}{\dd\tau}\le-\frac{\theta^2}3-R_{\mu\nu}U^\mu U^\nu .
$$

This is a consequence of the **Raychaudhuri equation**. So far it is pure geometry.

**Enter matter.** Suppose $R_{\mu\nu}U^\mu U^\nu\ge0$ for all timelike $U$. By the [field equations](../foundations-of-general-relativity/einstein-field-equations.md) with $\Lambda = 0$, for a fluid of density $\rho$ and pressure $p$ this means

$$
\rho c^2+3p\ge0\quad\text{and}\quad\rho c^2+p\ge0,
$$

the **strong energy condition**: gravity attracts. Then $\dd\theta/\dd\tau\le-\theta^2/3$, or $\dd(1/\theta)/\dd\tau\ge1/3$. If the cloud converges at the start, $\theta_0<0$, then $1/\theta$ climbs from $-1/|\theta_0|$ to zero, and $\theta\to-\infty$, within

$$
\tau\le\frac3{|\theta_0|} .
$$

**The same for light.** Take a surface that sends out a flash perpendicular to itself, and let $\theta$ now be the fractional rate of change of area of a small patch of the wavefront, per unit of affine parameter $\lambda$. Two transverse directions replace three, and

$$
\frac{\dd\theta}{\dd\lambda}\le-\frac{\theta^2}2-R_{\mu\nu}k^\mu k^\nu ,
$$

with $k^\mu$ the tangent to the rays. As $g_{\mu\nu}k^\mu k^\nu = 0$, the field equations give $R_{\mu\nu}k^\mu k^\nu = (8\pi G/c^4)\,T_{\mu\nu}k^\mu k^\nu$, with or without $\Lambda$. For a fluid it is non-negative if $\rho c^2+p\ge0$, the weaker **null energy condition**. Rays that begin to converge cross within $\lambda\le2/|\theta_0|$.

**This is not yet a singularity.** Rays also cross at the focus of a lens, in flat spacetime, and go on. The theorems need one more idea.

## The universe: a complete argument

Suppose spacetime is **globally hyperbolic**: there is a slice $\Sigma$ of space, a *Cauchy surface*, that every inextensible timelike path crosses exactly once. Suppose also that the strong energy condition holds, and that everywhere on $\Sigma$ the particles that leave it perpendicularly are flying apart at a rate $\theta\ge\theta_0>0$. Then no path into the past of $\Sigma$ is longer than $3/\theta_0$.

*Proof.* We use two facts about longest paths. (a) In a globally hyperbolic spacetime, among all timelike paths from an earlier event $P$ to $\Sigma$ there is one of longest proper time, and it is a geodesic perpendicular to $\Sigma$. (b) That geodesic does not contain, between $\Sigma$ and $P$, a point where neighbouring perpendicular geodesics focus, because beyond a focus a path through a neighbour can be made longer. (On a sphere the same thing happens with shortest paths: a great circle from the equator to a point beyond the pole is no longer the shortest.)

Now suppose that some path from $\Sigma$ back to $P$ is longer than $3/\theta_0$. By (a) there is a longest one, a geodesic also longer than $3/\theta_0$. Followed into the past, the particles converge with initial rate $-\theta\le-\theta_0$, so by the previous section they focus within $3/\theta_0$. This contradicts (b). $\square$

Every particle history therefore began a finite time ago. Nothing was said about uniformity, only about a minimum rate of expansion everywhere.

## Black holes: trapped surfaces

Let a sphere emit a flash. Normally one wavefront goes outwards and grows, while the other goes inwards and shrinks. A closed surface is **trapped** if *both* shrink. On the page on [event horizons](../solutions/event-horizons.md), light sent outwards from $r<r_\text s$ moves to smaller $r$. So each sphere inside the Schwarzschild horizon is trapped.

**Penrose's theorem.** Suppose that

1. the null energy condition holds;
2. spacetime is globally hyperbolic, with a connected Cauchy surface that is not compact (space is infinite, as around an isolated star);
3. there is a closed trapped surface $S$, on which both expansions are at most $-|\theta_0|$.

Then some light ray leaving $S$ towards the future is incomplete, with affine length at most $2/|\theta_0|$.

*Idea of the proof.* Consider the boundary of the future of $S$: the events that can just be reached from $S$, and only by light. It is made of rays that leave $S$ perpendicularly, each up to its first focus at most. If all rays could be followed as far as $2/|\theta_0|$, each would focus by then, and the boundary would be a closed, finite three-dimensional surface, without edge. Slide it back to the Cauchy surface along a family of timelike lines. No two of its points land on the same place, as no two are joined by a timelike path. A closed finite surface would then cover an open and closed part of a connected infinite one, that is, all of it. This is impossible. So some ray stops earlier.

**Why shape does not matter.** Being trapped is an inequality. If it holds with some margin, it survives any small deformation. The runners may be pushed sideways, but once a trapped surface has formed the conclusion stands.

![Left: flashes from two spheres around a Schwarzschild hole. The solid circle is the sphere, the dashed ones the two wavefronts a moment later. Outside the horizon one is larger and one smaller; inside, both are smaller, and the sphere is trapped. Right: size of the universe against time before now, for models with the same expansion rate today. With gravity that always attracts (dust, radiation) the curves bend down and reach zero after the straight line does, at most one Hubble time ago. The dotted model, with 70 per cent of a cosmological constant, bends the other way at late times](../../../figures/relativity/advanced-topics/trapped-surface-and-hubble-bound.svg)

## Worked examples

**Inside Schwarzschild.** Along a radial ray the conserved energy gives $(\dd r/\dd\lambda)^2 = \mathcal E^2$, with $\mathcal E$ constant. Inside the horizon both families have $\dd r/\dd\lambda = -\mathcal E$. The area is $4\pi r^2$, so $\theta = -2\mathcal E/r$ for both. The bound gives $2/|\theta| = r/\mathcal E$. The actual affine length from $r$ to the centre is $r/\mathcal E$. The bound is reached exactly, because there is no matter and spherical symmetry keeps the wavefront free of distortion.

**A universe of dust.** In a homogeneous universe expanding at the rate $H$, $\theta = 3H$, and the bound on the past is $3/\theta = 1/H$. For $H = 70\unit{km/s}$ per megaparsec, $1/H = 14.0$ billion years. Flat dust models have age $2/(3H) = 9.3$ billion years, and radiation $1/(2H) = 7.0$. Both respect it.

**Our universe** contains something that acts as a cosmological constant, with $p = -\rho c^2$ and $\rho c^2+3p = -2\rho c^2<0$. The strong energy condition fails, and the argument cannot be run from today. A flat model with $30\%$ matter has age $13.5$ billion years, below $1/H$, but with less matter it would exceed it. One may start from an earlier slice, when matter and radiation dominated. Still earlier, a phase of inflation would violate the condition again. For this reason the theorem does not prove that our universe had a beginning.

## Checks

- **Dimensions.** $\theta$ in $\mathrm{s^{-1}}$, and $3/\theta$ is a time. $R_{\mu\nu}U^\mu U^\nu$ is $\mathrm{m^{-2}\,(m/s)^2} = \mathrm{s^{-2}}$, like $\theta^2$.
- **Starting from rest.** With $\theta = 0$ the equation gives $\ddot V/V = -R_{\mu\nu}U^\mu U^\nu$, as on the page on the Ricci tensor.
- **Flat spacetime.** Particles thrown towards one point obey $\theta = -3/(\tau_0-\tau)$ and focus at exactly $3/|\theta_0|$. Yet no path ends there. The hypotheses fail: the slice perpendicular to all these particles, on which they converge at the rate $\theta_0$, is a hyperboloid inside one light cone, and it is not a Cauchy surface of flat spacetime.

## Common mistakes

- **"The theorems prove infinite curvature."** They prove that some history ends. They do not say why, nor where, nor what an observer would see. In Penrose's case the ray may even continue into a region where assumption 2 fails, as happens inside an ideal rotating hole.
- **"They prove that a black hole forms."** That the singularity is hidden behind a horizon is a separate, unproved conjecture, *cosmic censorship*.
- **"Focusing is the singularity."** It is a crossing of paths. The contradiction with the global hypotheses is what gives incompleteness.
- **Forgetting the hypotheses.** Quantum fields can violate the energy conditions, and Hawking radiation is an example. The theorems tell us where classical general relativity ceases to be complete, not what happens there.
- **Mixing up the energy conditions.** A cosmological constant spoils the strong condition but not the null one, so Penrose's theorem is not affected by it.

## Connections

The page extends to general shapes what [event horizons](../solutions/event-horizons.md) showed for a sphere. The focusing of light is also the root of the area law in *black hole thermodynamics*. *Penrose diagrams* display the causal relations used in the proofs.
