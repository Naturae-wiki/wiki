---
id: geometry/vector-and-tensor-calculus/covariance-and-contravariance
title: Covariance and contravariance
summary: How vector and covector components transform under general changes of coordinates, and how the metric relates them.
prerequisites: [geometry/vector-and-tensor-calculus/cartesian-tensors, algebra/linear-algebra/dual-spaces, geometry/vector-and-tensor-calculus/curvilinear-coordinates]
tags: [tensors, coordinates, metric]
aliases: [covarianza e controvarianza]
references:
  - title: "Covariance and contravariance of vectors"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Covariance_and_contravariance_of_vectors"
    license: "CC-BY-SA-4.0"
    note: "Transformation of the two kinds of component, dot products with the basis, raising and lowering with the metric."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Switch your ruler from metres to centimetres. A velocity of $5\unit{m/s}$ becomes $500\unit{cm/s}$: the unit shrank by a hundred, so the number grew by a hundred. A temperature gradient of $2\unit{K/m}$ becomes $0.02\unit{K/cm}$: this number shrank along with the unit. Both quantities have a direction, yet their components respond in opposite ways. Components of the first kind are called **contravariant**, because they change against the unit. Those of the second kind are **covariant**, because they change with it. Multiply one of each, and the change of units cancels: $5\times2=500\times0.02=10\unit{K/s}$, the rate at which a moving thermometer warms up. The whole subject is this observation, extended to coordinates that stretch, tilt and bend.

## The two transformation laws

Let $x^\mu$, with $\mu=1,\dots,n$, be coordinates and $x'^\mu$ new ones, given as smooth, invertible functions of the old. The upper index is a label, not a power. An index that appears once up and once down in a term is summed.

Small displacements follow from the chain rule, $\dd x'^\mu=\frac{\partial x'^\mu}{\partial x^\nu}\,\dd x^\nu$. Anything whose components change in the same way, such as the velocity $\dd x^\mu/\dd t$, is a **contravariant vector**, written with an upper index:

$$
A'^\mu=\frac{\partial x'^\mu}{\partial x^\nu}\,A^\nu .
$$

The derivatives $\partial_\mu f=\partial f/\partial x^\mu$ of a scalar field $f$ follow the chain rule the other way round, $\partial'_\mu f=\frac{\partial x^\nu}{\partial x'^\mu}\,\partial_\nu f$. Anything that changes like this is a **covariant vector**, or *covector*, written with a lower index:

$$
B'_\mu=\frac{\partial x^\nu}{\partial x'^\mu}\,B_\nu .
$$

The two matrices are inverse to each other, and that is why the sum $A^\mu B_\mu$ is the same number in all coordinates:

$$
A'^\mu B'_\mu=\frac{\partial x'^\mu}{\partial x^\nu}\frac{\partial x^\lambda}{\partial x'^\mu}\,A^\nu B_\lambda=\delta^\lambda_\nu\,A^\nu B_\lambda=A^\nu B_\nu .
$$

A covector is thus a machine that turns a vector into a number without needing lengths or angles. In linear algebra it is an element of the [dual space](../../algebra/linear-algebra/dual-spaces.md).

## Two kinds of component on oblique axes

When lengths and angles are available, one and the same arrow $\vec v$ has components of both kinds. Take basis vectors $\vec e_1$ and $\vec e_2$ that are not perpendicular.

- The contravariant components build the vector: $\vec v=v^1\vec e_1+v^2\vec e_2$. They are read off by drawing lines *parallel* to the axes.
- The covariant components are the dot products $v_\mu=\vec v\cdot\vec e_\mu$. For basis vectors of unit length they are read off by dropping *perpendiculars* on the axes.

![The same vector on two axes 60 degrees apart, with unit basis vectors. (a) Lines parallel to the axes cut off the contravariant components, 2 and 1.5. (b) Perpendiculars dropped on the axes cut off the covariant components, 2.75 and 2.5. On perpendicular axes the two constructions would coincide.](../../../figures/geometry/vector-and-tensor-calculus/oblique-components.svg)

In the figure the axes are $60^\circ$ apart, so $\vec e_1\cdot\vec e_2=\cos60^\circ=0.5$, and $\vec v=2\vec e_1+1.5\vec e_2$. Then

$$
v_1=2\cdot1+1.5\cdot0.5=2.75, \qquad v_2=2\cdot0.5+1.5\cdot1=2.5 .
$$

Pairing the two kinds gives the squared length, $v^\mu v_\mu=2\cdot2.75+1.5\cdot2.5=9.25$, hence $|\vec v|=3.04$. The Cartesian components confirm it: $(2+0.75)^2+(1.5\sin60^\circ)^2=7.5625+1.6875=9.25$. The naive sum $2^2+1.5^2=6.25$ is wrong, because Pythagoras' theorem needs perpendicular axes.

Both kinds of component are useful. The contravariant ones say how far to go along each axis to follow the arrow. The covariant ones are what a measurement along an axis would give, such as the work done by a force per unit step in that direction. On perpendicular axes with unit vectors these two questions have the same answer, which is why elementary courses never separate them.

## The metric

The numbers $g_{\mu\nu}=\vec e_\mu\cdot\vec e_\nu$ hold everything about lengths and angles of the basis. They form the **metric**, a symmetric matrix. In coordinates the basis vectors are $\vec e_\mu=\partial\vec r/\partial x^\mu$, and the distance between neighbouring points is

$$
\dd s^2=\dd\vec r\cdot\dd\vec r=g_{\mu\nu}\,\dd x^\mu\,\dd x^\nu .
$$

Taking the dot product of $\vec v=v^\nu\vec e_\nu$ with $\vec e_\mu$ shows how to convert one kind of component into the other:

$$
v_\mu=g_{\mu\nu}v^\nu, \qquad v^\mu=g^{\mu\nu}v_\nu, \qquad g^{\mu\lambda}g_{\lambda\nu}=\delta^\mu_\nu .
$$

The metric *lowers* an index and its inverse matrix $g^{\mu\nu}$ *raises* it. For orthonormal axes $g_{\mu\nu}=\delta_{\mu\nu}$, the two kinds coincide, and nothing is lost by writing all indices as subscripts. That is the special case of [Cartesian tensors](cartesian-tensors.md).

## Worked example: polar coordinates

In the plane let $x^1=r$ and $x^2=\varphi$. A step $\dd r$ is a length, while a step $\dd\varphi$ covers an arc $r\,\dd\varphi$, so $\dd s^2=\dd r^2+r^2\,\dd\varphi^2$. Hence $g_{rr}=1$, $g_{\varphi\varphi}=r^2$ and the off-diagonal terms vanish.

A particle at $r=2\unit{m}$ moves with $\dot r=1\unit{m/s}$ and $\dot\varphi=3\unit{rad/s}$.

- Contravariant components: $v^r=1\unit{m/s}$, $v^\varphi=3\unit{rad/s}$.
- Covariant components: $v_r=1\unit{m/s}$, $v_\varphi=r^2v^\varphi=4\cdot3=12\unit{m^2/s}$, the angular momentum per unit mass.
- Speed: $v^2=v^\mu v_\mu=1\cdot1+3\cdot12=37\unit{m^2/s^2}$, so $v=6.08\unit{m/s}$.

The **physical components**, along unit vectors, are neither of the two. With the scale factor $h_\varphi=r$ of [curvilinear coordinates](curvilinear-coordinates.md) the transverse velocity is $h_\varphi v^\varphi=6\unit{m/s}$, and $1^2+6^2=37$ again.

Now let the temperature have $\partial_rT=5\unit{K/m}$ and $\partial_\varphi T=4\unit{K/rad}$ at that point. The particle sees it change at the rate $v^\mu\partial_\mu T=1\cdot5+3\cdot4=17\unit{K/s}$. No metric is needed for this. The physical components of the gradient are $5$ and $4/2=2\unit{K/m}$, and $1\cdot5+6\cdot2=17\unit{K/s}$ agrees.

**Dimensional check.** Components of one vector can have different units here. The metric component $g_{\varphi\varphi}$, in $\mathrm{m^2}$ per square radian, makes up for it, so that every term of $v^\mu v_\mu$ is a squared speed.

**Check against Cartesian components.** Put the particle on the $x$ axis, at $(2,0)\unit{m}$. There the radial direction is $x$ and the transverse one is $y$, so its Cartesian velocity is $(1,6)\unit{m/s}$. The transformation law uses the derivatives of $\varphi=\arctan(y/x)$, which are $\partial\varphi/\partial x=-y/r^2=0$ and $\partial\varphi/\partial y=x/r^2=0.5\unit{rad/m}$. Hence $v^\varphi=0\cdot1+0.5\cdot6=3\unit{rad/s}$, the value we started from.

## Common mistakes

- **Thinking of two kinds of arrow.** With a metric, $v^\mu$ and $v_\mu$ describe the same vector. The distinction belongs to the components.
- **Summing two upper or two lower indices.** $A^\mu B^\mu$ changes with the coordinates. The metric must come between them: $g_{\mu\nu}A^\mu B^\nu$.
- **Taking the partial derivatives in polar coordinates as "the gradient vector".** They are covariant components. Turning them into an arrow requires $g^{\mu\nu}$.
- **Treating coordinates as a vector.** The displacements $\dd x^\mu$ are contravariant, but the coordinates themselves, such as $(r,\varphi)$, do not follow the law unless the change of coordinates is linear.
- **Expecting derivatives of components to behave.** $\partial_\mu A^\nu$ is not a tensor when the matrix $\partial x'^\mu/\partial x^\nu$ varies from point to point. Repairing this needs a [covariant derivative](../differential-geometry/connections-and-covariant-derivative.md), a name that uses "covariant" in a broader sense: respecting changes of coordinates.

## Connections

This page combines [Cartesian tensors](cartesian-tensors.md), [curvilinear coordinates](curvilinear-coordinates.md) and [dual spaces](../../algebra/linear-algebra/dual-spaces.md). In relativity the metric has a time part with the opposite sign to the space part, so that lowering an index flips some signs even in the simplest coordinates; see the [Lorentz and Poincaré groups](../../algebra/lie-groups-and-lie-algebras/lorentz-and-poincare-groups.md). The two laws also make sense on spaces that have no global coordinates at all, which are the subject of [manifolds](../differential-geometry/manifolds.md).
