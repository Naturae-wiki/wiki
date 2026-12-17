---
id: geometry/vector-and-tensor-calculus/covariance-and-contravariance
title: Covariance and contravariance
summary: How vector and covector components transform under general changes of coordinates, and how the metric relates them.
prerequisites: [geometry/vector-and-tensor-calculus/cartesian-tensors, algebra/linear-algebra/dual-spaces, geometry/vector-and-tensor-calculus/curvilinear-coordinates]
tags: [tensors, coordinates, metric]
aliases: [covarianza e controvarianza]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

In curvilinear or non-orthogonal coordinates the components of a vector are not all alike: some transform like coordinate differentials (contravariant) and some like gradients (covariant). Keeping the two types apart, and linking them through the metric, is the foundation of tensor analysis in curved coordinates and in relativity.

## Two transformation rules

Let $x^\mu$ be one set of coordinates and $x'^\mu=x'^\mu(x)$ another (the upper index labels components; it is not a power). A displacement transforms as $\dd x'^\mu=\frac{\partial x'^\mu}{\partial x^\nu}\dd x^\nu$. Any quantity with the same rule is a contravariant vector:

$$
A'^\mu=\frac{\partial x'^\mu}{\partial x^\nu}A^\nu
$$

The gradient of a scalar, however, obeys the chain rule $\partial'_\mu f=\frac{\partial x^\nu}{\partial x'^\mu}\partial_\nu f$, so a covariant vector (covector) transforms with the inverse matrix:

$$
B'_\mu=\frac{\partial x^\nu}{\partial x'^\mu}B_\nu
$$

The contraction $A^\mu B_\mu$ is then invariant, since the two Jacobians multiply to $\delta^\nu_\rho$. Covectors are the elements of the dual space.

## The metric

The line element is $\dd s^2=g_{\mu\nu}\dd x^\mu\dd x^\nu$, where $g_{\mu\nu}$ is the symmetric metric tensor. It lowers indices, $A_\mu=g_{\mu\nu}A^\nu$, and its inverse $g^{\mu\nu}$ (with $g^{\mu\lambda}g_{\lambda\nu}=\delta^\mu_\nu$) raises them, $A^\mu=g^{\mu\nu}A_\nu$. The invariant length is $|\vec A|^2=g_{\mu\nu}A^\mu A^\nu=A^\mu A_\mu$. In Cartesian coordinates $g_{\mu\nu}=\delta_{\mu\nu}$, and the distinction between upper and lower components disappears; this is why it was not needed for [Cartesian tensors](cartesian-tensors.md).

## Example in polar coordinates

In the plane with $(x^1,x^2)=(r,\varphi)$, $\dd s^2=\dd r^2+r^2\dd\varphi^2$, so $g_{\mu\nu}=\operatorname{diag}(1,r^2)$ and $g^{\mu\nu}=\operatorname{diag}(1,r^{-2})$. Consider a particle moving at $r=2\unit{m}$ with $\dot\varphi=3\unit{rad/s}$ and $\dot r=0$. Its contravariant velocity components are $v^\mu=(0,3)$. The covariant components are $v_\varphi=g_{\varphi\varphi}v^\varphi=4\cdot3=12$, and the speed is $v^2=g_{\varphi\varphi}(v^\varphi)^2=4\cdot9=36$, so $v=6\unit{m/s}$, which equals $r\dot\varphi=2\cdot3$. The physical component along $\vers e_\varphi$ is $h_\varphi v^\varphi=6\unit{m/s}$, using the scale factor $h_\varphi=r$ from [curvilinear coordinates](curvilinear-coordinates.md).

**Check.** Note that $v^\varphi$ has units $\mathrm{rad/s}$ while $v_\varphi$ has units $\mathrm{m^2/s}$: the mixed units are compensated by $g_{\varphi\varphi}=r^2$.

**Limiting case.** For an orthonormal basis scaled to unit length, $g_{\mu\nu}=\delta_{\mu\nu}$ and covariant and contravariant components coincide; this is the Cartesian limit.
