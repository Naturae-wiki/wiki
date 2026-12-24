---
id: geometry/differential-geometry/vector-fields-on-manifolds
title: Vector fields on manifolds
summary: Smooth assignments of tangent vectors to points of a manifold, with flows and commutators.
prerequisites: [geometry/differential-geometry/manifolds]
tags: [vector-fields, tangent-space, flows]
aliases: [campi vettoriali su varietà]
references:
  - title: "Lie bracket of vector fields"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lie_bracket_of_vector_fields"
    license: "CC-BY-SA-4.0"
    note: "Bracket as the commutator of derivations; antisymmetry; the bracket vanishes if and only if the flows commute locally."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
A weather map covered with little arrows is a vector field: at each place the arrow gives the speed and direction of the wind. Release a balloon and it follows the arrows, tracing a path. Release one from every place at once and the whole map starts to move. These are the two faces of a **vector field**: a rule that attaches an arrow to every point, and a flow that carries the points along. On a curved space there is a difficulty with the first face. An arrow drawn on a globe sticks out into the surrounding space, and a [manifold](manifolds.md) need not have any surrounding space. So the arrow is defined by what it does: it tells how fast any quantity changes as one moves along it.

## Tangent vectors as derivatives

Let $M$ be a manifold of dimension $n$, with coordinates $x^\mu$ ($\mu=1,\dots,n$) near a point $p$. Take a smooth curve $\gamma(\lambda)$ with $\gamma(0)=p$, and a smooth function $f$ on $M$. The rate at which $f$ changes along the curve is, by the chain rule,

$$
V(f)=\frac{\dd}{\dd\lambda}f(\gamma(\lambda))\Big|_{\lambda=0}=V^\mu\frac{\partial f}{\partial x^\mu},\qquad V^\mu=\frac{\dd x^\mu(\gamma(\lambda))}{\dd\lambda}\Big|_{\lambda=0},
$$

with a sum over the repeated index. The operator $V=V^\mu\partial_\mu$, where $\partial_\mu=\partial/\partial x^\mu$, is the **tangent vector** to the curve at $p$. All tangent vectors at $p$ form a vector space of dimension $n$, the **tangent space** $T_pM$, and the $\partial_\mu$ are a basis of it. The derivative $\partial_\mu$ is itself the arrow along the coordinate curve on which only $x^\mu$ varies.

The number $V(f)$ mentions no coordinates, so it cannot depend on them. In new coordinates $x'^\nu$ the chain rule gives $\partial_\mu=\frac{\partial x'^\nu}{\partial x^\mu}\partial'_\nu$, hence

$$
V'^\nu=\frac{\partial x'^\nu}{\partial x^\mu}V^\mu .
$$

This is the [contravariant](../vector-and-tensor-calculus/covariance-and-contravariance.md) law, found here as a consequence and not put in by hand.

## Vector fields and their flows

A **vector field** chooses one vector $V|_p\in T_pM$ at every point, with components $V^\mu(x)$ that are smooth functions. Its **integral curves** are the paths whose tangent is the field itself:

$$
\frac{\dd x^\mu}{\dd t}=V^\mu\big(x(t)\big).
$$

If $t$ is a time in seconds and $x^\mu$ a length in metres, $V^\mu$ is a velocity in $\mathrm{m/s}$. The equation has exactly one solution through each point, so integral curves never cross. The map $\phi_t$ that carries every point along its own curve for a parameter $t$ is the **flow** of $V$. Flowing for $t$ and then for $s$ is the same as flowing for $t+s$.

**A stretching flow.** On the line, let $V=x\,\partial_x$. The equation $\dot x=x$ gives $\phi_t(x_0)=x_0e^t$, so $x_0=2$ is carried to $2e^{0.5}=3.297$ at $t=0.5$.

**A rotation.** On the plane, $V=-y\,\partial_x+x\,\partial_y$ gives $\dot x=-y$, $\dot y=x$, and its flow is rotation by the angle $t$, as in panel (a) of the figure. In polar coordinates the same field looks simpler. With $r^2=x^2+y^2$,

$$
V^r=\frac{x\dot x+y\dot y}{r}=\frac{-xy+yx}{r}=0,\qquad V^\varphi=\frac{x\dot y-y\dot x}{r^2}=\frac{x^2+y^2}{r^2}=1,
$$

so $V=\partial_\varphi$: the field that increases the angle and nothing else.

![(a) The rotation field (arrows) and its flow, which carries the point $p$ along a circle to $\phi_t(p)$. (b) Follow $V=\partial_x$ for $s=1$, then $W=x\,\partial_y$ (dashed, stronger at larger $x$) for $t=0.5$, then both backwards. The path climbs by $1$ at $x=2$ but descends only $0.5$ at $x=1$, so it ends $0.5$ above the start: the gap is $st\,[V,W]$.](../../../figures/geometry/differential-geometry/flow-and-commutator.svg)

## The commutator

Applying two vector fields in succession gives an operator with second derivatives, which is not a vector field. The difference of the two orders is one. Write it out:

$$
V(Wf)=V^\nu\partial_\nu\big(W^\mu\partial_\mu f\big)=V^\nu(\partial_\nu W^\mu)\,\partial_\mu f+V^\nu W^\mu\,\partial_\nu\partial_\mu f .
$$

Exchanging $V$ and $W$ leaves the last term unchanged, because partial derivatives commute. It cancels in the difference, and what remains is a first-order operator, the **commutator** or **Lie bracket**:

$$
[V,W]f=V(Wf)-W(Vf),\qquad [V,W]^\mu=V^\nu\partial_\nu W^\mu-W^\nu\partial_\nu V^\mu .
$$

It is antisymmetric and linear in each field, and it satisfies the Jacobi identity. The vector fields on $M$ therefore form a Lie algebra, of infinite dimension.

## What the commutator measures

Follow $V$ for a short parameter $s$, then $W$ for $t$, then $V$ for $-s$ and $W$ for $-t$. Does the path close? Moving along $V$ changes a function $f$ according to its Taylor series, $f\to(1+sV+\tfrac12s^2V^2+\dots)f$. The value of $f$ at the end of the four steps is

$$
(1+sV+\tfrac12s^2V^2)(1+tW+\tfrac12t^2W^2)(1-sV+\tfrac12s^2V^2)(1-tW+\tfrac12t^2W^2)f+\dots
$$

evaluated at the start. The terms in $s$, $t$, $s^2$ and $t^2$ alone cancel. The products with one $V$ and one $W$ are $VW-VW-WV+VW=VW-WV$, each times $st$. So the path misses its starting point by $st\,[V,W]$, up to terms of third order.

**Worked check.** Take $V=\partial_x$ and $W=x\,\partial_y$. The formula gives $[V,W]^x=0$ and $[V,W]^y=\partial_x(x)=1$, that is $[V,W]=\partial_y$. In panel (b), start at $(1,0)$ with $s=1$ and $t=0.5$. The four steps lead to $(2,0)$, then $(2,\,0.5\cdot2)=(2,1)$, then $(1,1)$, then $(1,\,1-0.5\cdot1)=(1,0.5)$. The gap is $(0,0.5)=st\,\partial_y$, exactly as predicted.

In the opposite case, $[V,W]=0$ everywhere, the two flows commute, at least for small parameters. If in addition $V$ and $W$ are linearly independent, then near each point they can be used together as coordinate directions, $V=\partial_1$ and $W=\partial_2$. Coordinate fields always commute, since $\partial_1\partial_2=\partial_2\partial_1$.

## Example: rotations in space

The rotations about the three axes of $\mathbb R^3$ are generated by

$$
R_x=y\,\partial_z-z\,\partial_y,\qquad R_y=z\,\partial_x-x\,\partial_z,\qquad R_z=x\,\partial_y-y\,\partial_x .
$$

In components $R_x=(0,-z,y)$ and $R_y=(z,0,-x)$. The bracket formula gives the $x$ component $R_x(z)-R_y(0)=y$, the $y$ component $R_x(0)-R_y(-z)=-x$ and the $z$ component $R_x(-x)-R_y(y)=0$. So $[R_x,R_y]=y\,\partial_x-x\,\partial_y=-R_z$, and cyclically for the others. Rotations about different axes do not commute, and their commutator is again a rotation, as in the group [SO(3)](../../algebra/lie-groups-and-lie-algebras/so3-group.md). The minus sign, absent for the matrix generators, has a simple origin: operators on functions compose in the opposite order to motions of points. Using $-R_x,-R_y,-R_z$ removes it.

## Common mistakes and limits

- **Subtracting vectors at different points.** $V|_p$ and $V|_q$ live in different vector spaces. Comparing them requires a rule: a flow, which gives the [Lie derivative](lie-derivative.md), or a [connection](connections-and-covariant-derivative.md).
- **Thinking that every flow lasts forever.** For $V=x^2\partial_x$ the solution $x=x_0/(1-x_0t)$ with $x_0>0$ reaches infinity at $t=1/x_0$. On a compact manifold this cannot happen.
- **Expecting a field without zeros.** A smooth field on the sphere must vanish somewhere; the rotation field does so at the two poles. On a torus a field without zeros exists.
- **Reading components as physical sizes.** For the rotation $V^\varphi=1$ everywhere, while the speed $r$ grows with the distance.

## Connections

The integral curves are the trajectories in [phase space](../../mechanics/nonlinear-dynamics-and-chaos/phase-space.md) studied in dynamics. In [symplectic geometry](../../mechanics/hamiltonian-mechanics/symplectic-structure.md) each energy function defines a vector field whose flow is the motion. The next pages build on both faces of the idea: [differential forms](differential-forms.md) are the objects that take vectors in and give numbers out, and the [Lie derivative](lie-derivative.md) extends the commutator to every kind of tensor.
