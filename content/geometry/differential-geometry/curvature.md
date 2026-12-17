---
id: geometry/differential-geometry/curvature
title: Curvature
summary: A measure of how parallel transport depends on the path, encoded in the Riemann tensor.
prerequisites: [geometry/differential-geometry/connections-and-covariant-derivative]
tags: [curvature, riemann-tensor, parallel-transport]
aliases: [curvatura]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

On a flat plane, carrying a vector around a closed loop returns it unchanged. On a sphere it does not: the vector comes back rotated. This failure of parallel transport to be path independent is curvature, and it is captured by the Riemann tensor, built from the [connection](connections-and-covariant-derivative.md).

## The Riemann tensor

For a connection $\Gamma^\rho_{\mu\nu}$ the Riemann curvature tensor is

$$
R^\rho{}_{\sigma\mu\nu}=\partial_\mu\Gamma^\rho_{\nu\sigma}-\partial_\nu\Gamma^\rho_{\mu\sigma}+\Gamma^\rho_{\mu\lambda}\Gamma^\lambda_{\nu\sigma}-\Gamma^\rho_{\nu\lambda}\Gamma^\lambda_{\mu\sigma}.
$$

It is a genuine tensor, even though $\Gamma$ is not, and is equivalent to the commutator of covariant derivatives acting on a vector:

$$
[\nabla_\mu,\nabla_\nu]V^\rho=R^\rho{}_{\sigma\mu\nu}V^\sigma
$$

for a torsion-free connection. A space is flat, meaning that coordinates exist in which the metric is constant, if and only if $R^\rho{}_{\sigma\mu\nu}=0$ everywhere. For the Levi-Civita connection, $R_{\rho\sigma\mu\nu}$ is antisymmetric in $\rho\sigma$ and in $\mu\nu$, symmetric under exchange of the two pairs, and obeys $\nabla_{[\lambda}R_{\rho\sigma]\mu\nu}=0$ (the Bianchi identity).

## Ricci tensor and scalar curvature

Contracting indices gives the Ricci tensor and the curvature scalar:

$$
R_{\sigma\nu}=R^\rho{}_{\sigma\rho\nu},\qquad R=g^{\sigma\nu}R_{\sigma\nu} .
$$

The Einstein equations $R_{\mu\nu}-\tfrac12Rg_{\mu\nu}=\dfrac{8\pi G}{c^4}T_{\mu\nu}$ equate this geometric tensor to the energy-momentum tensor of matter. Tidal forces between nearby free-fall paths are governed by $R^\rho{}_{\sigma\mu\nu}$ through the geodesic deviation equation $\ddot\xi^\rho=-R^\rho{}_{\sigma\mu\nu}u^\sigma\xi^\mu u^\nu$.

## Worked example: the two-sphere

Take a sphere of radius $a=1$ with coordinates $(\theta,\varphi)$ and metric $g=\mathrm{diag}(1,\sin^2\theta)$. The nonzero Christoffel symbols are $\Gamma^\theta_{\varphi\varphi}=-\sin\theta\cos\theta$ and $\Gamma^\varphi_{\theta\varphi}=\cot\theta$. Then

$$
R^\theta{}_{\varphi\theta\varphi}=\partial_\theta\Gamma^\theta_{\varphi\varphi}-\Gamma^\theta_{\varphi\varphi}\Gamma^\varphi_{\theta\varphi}
=-(\cos^2\theta-\sin^2\theta)+\cos^2\theta=\sin^2\theta .
$$

Lowering the index, $R_{\theta\varphi\theta\varphi}=\sin^2\theta=g_{\theta\theta}g_{\varphi\varphi}$, so the Gaussian curvature is $K=1$. The Ricci tensor is $R_{\theta\theta}=1$, $R_{\varphi\varphi}=\sin^2\theta$ and $R=1+1=2$. For radius $a$ one finds $K=1/a^2$ and $R=2/a^2$; dimensional check: curvature has dimensions $[L]^{-2}$. In the limit $a\to\infty$, $K\to0$ and the sphere becomes the flat plane.

**Geometric check.** On the unit sphere a triangle with three right angles (one octant) has angle sum $3\pi/2$, while a flat triangle has $\pi$. The excess is $\pi/2$ and equals $K\times\text{area}=1\times4\pi/8=\pi/2$. This is the local content of the Gauss-Bonnet theorem, see [topology for physicists](topology-for-physicists.md).

## Curvature of a gauge connection

In the language of [differential forms](differential-forms.md), the curvature of a connection one-form is a two-form, $F=\dd A+A\wedge A$. For the Levi-Civita connection this is the Riemann tensor, and for the electromagnetic or Yang-Mills potential it is the field strength; both are discussed in [fiber bundles and gauge connections](fiber-bundles-and-gauge-connections.md).
