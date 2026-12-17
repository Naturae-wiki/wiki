---
id: geometry/differential-geometry/vector-fields-on-manifolds
title: Vector fields on manifolds
summary: Smooth assignments of tangent vectors to points of a manifold, with flows and commutators.
prerequisites: [geometry/differential-geometry/manifolds]
tags: [vector-fields, tangent-space, flows]
aliases: [campi vettoriali su varietà]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

On a [manifold](manifolds.md) there is no preferred way to compare vectors at different points, nor even to say what a vector is when the space is not a subset of $\mathbb R^n$. The solution is to define a tangent vector at a point $p$ by what it does: it differentiates functions along some direction. A vector field is a smooth choice of such a vector at every point.

## Tangent vectors

Let $M$ be an $n$-dimensional manifold and $x^\mu$ local coordinates near $p$. A curve $\gamma(\lambda)$ through $p$ defines a tangent vector $V$ acting on a smooth function $f$ by

$$
V(f)=\frac{\dd}{\dd\lambda}f(\gamma(\lambda))\Big|_{\lambda=0}=V^\mu\frac{\partial f}{\partial x^\mu},\qquad V^\mu=\frac{\dd x^\mu(\gamma(\lambda))}{\dd\lambda}\Big|_{\lambda=0}.
$$

The operators $\partial_\mu=\partial/\partial x^\mu$ form a basis of the tangent space $T_pM$, an $n$-dimensional vector space, and the numbers $V^\mu$ are the components of $V$, so one writes $V=V^\mu\partial_\mu$. If new coordinates $x'^\nu$ are used, the chain rule gives $V'^\nu=\frac{\partial x'^\nu}{\partial x^\mu}V^\mu$, the contravariant transformation law. The vector itself is independent of the coordinates.

## Vector fields and flows

A vector field $V$ assigns to every point $p$ a tangent vector $V|_p$, with components $V^\mu(x)$ depending smoothly on position. Its integral curves solve the system

$$
\frac{\dd x^\mu}{\dd t}=V^\mu\big(x(t)\big),
$$

and their collection is the flow $\phi_t$ of $V$: the map that carries each point along its integral curve for a parameter interval $t$. For example, on $\mathbb R$ with $V=x\,\partial_x$ the equation $\dot x=x$ gives $\phi_t(x_0)=x_0e^{t}$; the point $x_0=2$ is carried to $2e^{0.5}\approx3.297$ at $t=0.5$. The rotation field $V=-y\,\partial_x+x\,\partial_y$ on the plane gives $\dot x=-y$, $\dot y=x$ and the flow is rotation by angle $t$. In physics, velocity fields of fluids and the Hamiltonian vector field in phase space are vector fields.

## Commutator of vector fields

The product of two vector fields acting on a function is a second-order operator, but their commutator is again first-order:

$$
[V,W]f=V(Wf)-W(Vf),\qquad [V,W]^\mu=V^\nu\partial_\nu W^\mu-W^\nu\partial_\nu V^\mu .
$$

The terms with second derivatives of $f$ cancel because partial derivatives commute. The commutator is antisymmetric, bilinear and satisfies the Jacobi identity, so vector fields on $M$ form an infinite-dimensional Lie algebra. For $V=\partial_x$ and $W=x\,\partial_y$ on $\mathbb R^2$ one finds $[V,W]^y=V(x)-W(0)=1$, so $[\partial_x,x\partial_y]=\partial_y$. Geometrically, $[V,W]$ measures the failure of the flows of $V$ and $W$ to commute: moving along $V$ for a short time $s$, then $W$ for $t$, then back along $V$ and $W$ does not close, and the gap is $st\,[V,W]$ to leading order. Fields with $[V,W]=0$ can be taken as coordinate vectors $\partial_\mu$ simultaneously.

**Example from rotations.** The fields $R_x=y\partial_z-z\partial_y$, $R_y=z\partial_x-x\partial_z$, $R_z=x\partial_y-y\partial_x$ generate rotations about the three axes in $\mathbb R^3$. A direct computation gives $[R_x,R_y]=-R_z$ (and cyclic permutations). The minus sign, opposite to the matrix generators of $\mathfrak{so}(3)$, is expected: a group acting on points induces vector fields whose bracket is the negative of the Lie algebra bracket (an anti-homomorphism), and it disappears if one uses $-R_i$ instead. Up to this sign, the rotation group acts on space by vector fields whose commutators reproduce its algebra, see [SO(3)](../../algebra/lie-groups-and-lie-algebras/so3-group.md).

## Beyond vectors

Vector fields supply the basic way to differentiate along a direction. To integrate over a manifold one needs the dual objects, [differential forms](differential-forms.md); to differentiate a field along a flow one needs the [Lie derivative](lie-derivative.md), and, when comparing vectors at different points along a path, a [connection](connections-and-covariant-derivative.md).
