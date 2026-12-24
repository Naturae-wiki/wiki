---
id: geometry/differential-geometry/lie-derivative
title: Lie derivative
summary: The rate of change of a tensor field along the flow of a vector field.
prerequisites: [geometry/differential-geometry/vector-fields-on-manifolds]
tags: [lie-derivative, symmetry, killing-vectors]
aliases: [derivata di Lie]
references:
  - title: "Lie derivative"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lie_derivative"
    license: "CC-BY-SA-4.0"
    note: "Definition by the flow, with pullback of covariant tensors and the inverse differential for vectors; Cartan formula in words."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Put a drop of dye in a river and watch it for a second. It moves, and it also changes shape: it may turn, swell or be sheared into a streak. Someone floating with the water would ignore the motion and notice only the change of shape. The **Lie derivative** takes this floating point of view. Given a flow on a space and any field on it, it asks how fast the field changes as seen by an observer carried along, whose measuring grid is carried along too. If the answer is zero, the flow is a symmetry of the field. That makes the Lie derivative the language in which geometry and relativity speak about symmetry.

## Definition by dragging back

Let $V$ be a [vector field](vector-fields-on-manifolds.md) with flow $\phi_t$, and let $T$ be a tensor field. The values of $T$ at $p$ and at $\phi_t(p)$ belong to different points and cannot be subtracted directly. The flow provides the missing link: carry the value at $\phi_t(p)$ back to $p$, call it $(\phi_t^*T)(p)$, and compare there:

$$
\mathcal L_VT=\lim_{t\to0}\frac{\phi_t^*T-T}{t}.
$$

The result is a tensor field of the same kind as $T$. If $t$ is a time, $\mathcal L_VT$ has the units of $T$ per second. Only the field $V$ is needed: no metric, no other rule for comparing points.

For a function there is nothing to carry back except the point, and $\mathcal L_Vf=V^\mu\partial_\mu f$, the ordinary derivative along $V$.

## Formulas in components

For small $t$ the flow sends $x^\mu$ to $x'^\mu=x^\mu+tV^\mu(x)$, up to order $t^2$. Its matrix of derivatives and the inverse matrix are

$$
\frac{\partial x'^\nu}{\partial x^\mu}=\delta^\nu_\mu+t\,\partial_\mu V^\nu,\qquad
\frac{\partial x^\mu}{\partial x'^\nu}=\delta^\mu_\nu-t\,\partial_\nu V^\mu .
$$

**A vector field** $W$ is carried back with the inverse matrix:

$$
(\phi_t^*W)^\mu=\big(\delta^\mu_\nu-t\,\partial_\nu V^\mu\big)\big(W^\nu+t\,V^\lambda\partial_\lambda W^\nu\big)
=W^\mu+t\big(V^\lambda\partial_\lambda W^\mu-W^\nu\partial_\nu V^\mu\big)+\dots
$$

The bracket is the commutator of the two fields, so $\mathcal L_VW=[V,W]$.

**A $1$-form** has a lower index and is carried back with the direct matrix. The same steps give

$$
(\mathcal L_V\omega)_\mu=V^\nu\partial_\nu\omega_\mu+\omega_\nu\,\partial_\mu V^\nu .
$$

**A metric** has two lower indices and gets one such term for each:

$$
(\mathcal L_Vg)_{\mu\nu}=V^\lambda\partial_\lambda g_{\mu\nu}+g_{\lambda\nu}\,\partial_\mu V^\lambda+g_{\mu\lambda}\,\partial_\nu V^\lambda .
$$

The pattern is general: a transport term, then a minus for each upper index and a plus for each lower one. The product rule holds. As a check, $\omega_\mu W^\mu$ is a function, and adding the two formulas gives $\mathcal L_V(\omega_\mu W^\mu)=V^\nu\partial_\nu(\omega_\mu W^\mu)$, since the terms with $\partial V$ cancel.

## Differential forms: Cartan's formula

For a [differential form](differential-forms.md) $\omega$ let $\iota_V\omega$ be the form with $V$ inserted in the first slot. Then

$$
\mathcal L_V\omega=\iota_V\,\dd\omega+\dd(\iota_V\omega).
$$

For a $1$-form this can be verified directly. The first term is $V^\nu(\partial_\nu\omega_\mu-\partial_\mu\omega_\nu)$. The second is $\partial_\mu(V^\nu\omega_\nu)=\omega_\nu\partial_\mu V^\nu+V^\nu\partial_\mu\omega_\nu$. In the sum two terms cancel, and the component formula above remains.

**Worked example.** On the line take $V=x\,\partial_x$, whose flow is $x\to xe^t$. For the field $\partial_x$ the bracket formula gives $\mathcal L_V\partial_x=0-\partial_x(x)\,\partial_x=-\partial_x$. For $\dd x$, Cartan's formula gives $\mathcal L_V\dd x=\dd(\iota_V\dd x)=\dd(x)=\dd x$. The signs are opposite, as they must be, because the pairing $\dd x(\partial_x)=1$ is constant. The flow confirms them. Carried back, $\partial_x$ is shrunk by $e^{-t}$ and $\dd x$ is stretched by $e^{t}$, and the derivatives of these factors at $t=0$ are $-1$ and $+1$.

## Symmetries of a metric

If $\mathcal L_\xi g=0$, the flow of $\xi$ changes no length and no angle. Such a $\xi$ is a **Killing vector field**, and its flow is a family of *isometries*. On the Euclidean plane, $g_{\mu\nu}=\delta_{\mu\nu}$ is constant and the formula reduces to $(\mathcal L_\xi g)_{\mu\nu}=\partial_\mu\xi_\nu+\partial_\nu\xi_\mu$. The figure compares three flows.

![A unit square (dashed: before) and its inscribed circle carried by three flows for $t=0.4$; blue arrows show the field $V$. (a) A rotation moves the square without deforming it. (b) A dilation enlarges it by $e^{0.4}=1.49$ and keeps the right angles. (c) A shear keeps the area but turns the circle into an ellipse. The Lie derivative of the metric tells the three cases apart.](../../../figures/geometry/differential-geometry/lie-derivative-dragged-square.svg)

- **Rotation**, $\xi=(-y,x)$. The diagonal entries are $2\partial_x(-y)=0$ and $2\partial_y(x)=0$, and the mixed one is $\partial_x(x)+\partial_y(-y)=1-1=0$. Rotations are isometries.
- **Dilation**, $\xi=(x,y)$. The diagonal entries are $2$ and the mixed one is $0$, so $\mathcal L_\xi g=2g$. All lengths grow at the same relative rate, and angles are kept: a *conformal* Killing field.
- **Shear**, $\xi=(y,0)$. The diagonal entries vanish and the mixed one is $\partial_y(y)=1$. The angle between the sides changes. In the figure it falls from $90^\circ$ to $\arctan(1/0.4)=68.2^\circ$.

The plane has exactly three independent Killing fields: two translations and the rotation. They are closed under the commutator. This is general, because $\mathcal L_{[V,W]}T=\mathcal L_V\mathcal L_WT-\mathcal L_W\mathcal L_VT$: if $V$ and $W$ both leave the metric unchanged, so does $[V,W]$. For example, $[\partial_x,\,-y\,\partial_x+x\,\partial_y]=\partial_y$, a translation. The symmetries of a space thus form a Lie algebra.

Half of $\mathcal L_Vg$ is, in fluid mechanics, the *rate-of-strain tensor* of the velocity field $V$: the part of the motion that deforms, with the rigid motion removed.

## Killing fields and conserved quantities

Let $u^\mu$ be the tangent of a [geodesic](connections-and-covariant-derivative.md), so $u^\nu\nabla_\nu u^\mu=0$. With the Levi-Civita connection the formula for $\mathcal L_\xi g$ becomes $\nabla_\mu\xi_\nu+\nabla_\nu\xi_\mu$. If $\xi$ is a Killing field this vanishes, and along the geodesic

$$
u^\nu\nabla_\nu(\xi_\mu u^\mu)=u^\nu u^\mu\nabla_\nu\xi_\mu=\tfrac12u^\nu u^\mu\big(\nabla_\nu\xi_\mu+\nabla_\mu\xi_\nu\big)=0 .
$$

So $\xi_\mu u^\mu$ is constant. In the plane geodesics are straight lines, and the rotation field gives $x\dot y-y\dot x$, the angular momentum per unit mass. Check it on a particle at $(1,2)\unit{m}$ with velocity $(3,0.5)\unit{m/s}$: the value is $0.5-6=-5.5\unit{m^2/s}$. After $2\unit{s}$ it is at $(7,3)\unit{m}$, and $7\cdot0.5-3\cdot3=-5.5\unit{m^2/s}$ again. In general relativity the same argument gives the energy and the angular momentum of a body falling around a spherical star.

## Common mistakes

- **Confusing it with the covariant derivative.** $\nabla_VT$ at a point depends only on the value of $V$ there. $\mathcal L_VT$ depends also on the derivatives of $V$, because the neighbouring flow lines decide how the grid deforms. For a function $f$, $\mathcal L_{fV}W=f\mathcal L_VW-W(f)\,V$, with an extra term.
- **Reading $\mathcal L_VT=0$ as "constant components".** In general that is true only in coordinates in which $V$ is itself a coordinate field, $V=\partial_1$. There $\mathcal L_VT=\partial_1T$, component by component.
- **Mistaking a coordinate change for a physical one.** Under $x^\mu\to x^\mu+\varepsilon\xi^\mu$, with $\varepsilon$ small, the components of every tensor field change, at a fixed coordinate value, by $-\varepsilon\mathcal L_\xi T$. In general relativity such changes of the metric describe the same geometry.

## Connections

The page builds on [vector fields and their flows](vector-fields-on-manifolds.md). In Hamiltonian mechanics Cartan's formula shows in one line that the motion preserves the [symplectic form](../../mechanics/hamiltonian-mechanics/symplectic-structure.md), and with it the phase-space volume of [Liouville's theorem](../../mechanics/hamiltonian-mechanics/liouvilles-theorem.md). The link between symmetries and conserved quantities is the geometric side of [Noether's theorem](../../mechanics/lagrangian-mechanics/noethers-theorem.md).
