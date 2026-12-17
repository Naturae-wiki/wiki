---
id: geometry/differential-geometry/manifolds
title: Manifolds
summary: Spaces that look locally like Euclidean space, with charts and smooth structure.
prerequisites: [geometry/vector-and-tensor-calculus/covariance-and-contravariance]
tags: [manifolds, charts, coordinates]
aliases: [varietà, varietà differenziabili]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A manifold is a space that, near each of its points, looks like ordinary Euclidean space, even though globally it may be curved or have a different topology. The surface of a sphere is the standard example: a small patch is nearly flat, yet no single flat map covers the whole sphere without a defect. The concept provides the arena for general relativity, for the configuration spaces of mechanics and for gauge theories.

## Charts and atlases

An $n$-dimensional manifold $M$ is covered by open sets $U_\alpha$, each equipped with a chart: a one-to-one continuous map $\varphi_\alpha:U_\alpha\to\mathbb R^n$ whose inverse is also continuous. The $n$ numbers $x^\mu=\varphi_\alpha(p)$ are local coordinates of the point $p$. A collection of charts that covers $M$ is an atlas. Where two charts overlap, the transition map $\varphi_\beta\circ\varphi_\alpha^{-1}$ takes coordinates $x^\mu$ to coordinates $x'^\mu$. If all transition maps are infinitely differentiable, $M$ is a smooth manifold; then it is meaningful to ask whether a function on $M$ is smooth, independently of the chart used. As in the study of [covariance and contravariance](../vector-and-tensor-calculus/covariance-and-contravariance.md), the objects defined on $M$ are those that transform in a prescribed way between charts.

## Example: the two-sphere

Let $S^2=\{(x,y,z):x^2+y^2+z^2=1\}$. Stereographic projection from the north pole $(0,0,1)$ is a chart on $S^2$ minus the north pole,

$$
(u,v)=\left(\frac{x}{1-z},\frac{y}{1-z}\right),
$$

and projection from the south pole gives a second chart on $S^2$ minus the south pole, $(u',v')=\left(\frac{x}{1+z},\frac{y}{1+z}\right)$. Together they cover $S^2$ and no single chart does. On the overlap, using $x^2+y^2=1-z^2$,

$$
u^2+v^2=\frac{1-z^2}{(1-z)^2}=\frac{1+z}{1-z},\qquad
u'=\frac{u}{u^2+v^2},\quad v'=\frac{v}{u^2+v^2},
$$

a smooth map away from the origin. **Numerical check:** at the point $(x,y,z)=(\tfrac{\sqrt3}{2},0,\tfrac12)$, $u=\frac{\sqrt3/2}{1/2}=\sqrt3$ and $u'=\frac{\sqrt3/2}{3/2}=\frac{1}{\sqrt3}$, while the formula gives $u/(u^2+v^2)=\sqrt3/3=\frac1{\sqrt3}$. Both agree.

## Dimension and examples in physics

The dimension of a manifold is the number of coordinates needed locally, and it is the same everywhere on a connected manifold. Familiar examples are

- Euclidean space $\mathbb R^n$ (one chart);
- the circle $S^1$ (dimension $1$), the sphere $S^2$ (dimension $2$) and the torus $T^2=S^1\times S^1$ (dimension $2$);
- the rotation group $\mathrm{SO}(3)$ (dimension $3$), which is any matrix [Lie group](../../algebra/lie-groups-and-lie-algebras/lie-groups-and-lie-algebras.md) viewed as a manifold;
- the configuration space of a plane pendulum ($S^1$), of a double pendulum ($T^2$) and of a rigid body ($\mathrm{SO}(3)$ together with position);
- spacetime in general relativity, a four-dimensional manifold with a Lorentzian metric, and the phase space of Hamiltonian mechanics, a manifold with a symplectic structure.

## What is added to a manifold

A manifold as defined here has no distance, no angles and no notion of parallel vectors. Further structure is added on top of it: tangent vectors and [vector fields](vector-fields-on-manifolds.md), differential forms, a metric, and a [connection](connections-and-covariant-derivative.md). The global properties, such as whether $M$ can be covered by a single chart, belong to [topology](topology-for-physicists.md).
