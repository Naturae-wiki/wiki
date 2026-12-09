---
id: geometry/differential-geometry/connections-and-covariant-derivative
title: Connections and covariant derivative
summary: A rule for differentiating tensor fields that accounts for the geometry of the space.
prerequisites: [geometry/differential-geometry/vector-fields-on-manifolds]
tags: [connection, covariant-derivative, geodesics, christoffel]
aliases: [connessioni e derivata covariante, derivata covariante]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The ordinary partial derivative of the components of a vector field is not a tensor: it mixes the change of the vector with the change of the basis vectors from point to point. A connection supplies the missing rule to compare vectors at nearby points, and the covariant derivative built from it gives a result that transforms as a tensor in any coordinates.

## Covariant derivative

A covariant derivative $\nabla$ on a manifold is defined in coordinates by the connection coefficients $\Gamma^\nu_{\mu\lambda}$ (Christoffel symbols when the connection comes from a metric):

$$
\nabla_\mu V^\nu=\partial_\mu V^\nu+\Gamma^\nu_{\mu\lambda}V^\lambda,\qquad
\nabla_\mu\omega_\nu=\partial_\mu\omega_\nu-\Gamma^\lambda_{\mu\nu}\omega_\lambda ,
$$

with one such term for each index of a tensor. The coefficients $\Gamma$ are not tensor components: under a change of coordinates they acquire an inhomogeneous term that cancels the non-tensorial part of $\partial_\mu V^\nu$. A vector field is parallel transported along a curve with tangent $u^\mu$ if $u^\mu\nabla_\mu V^\nu=0$. A geodesic is a curve whose tangent is transported along itself:

$$
\frac{\dd^2x^\mu}{\dd\lambda^2}+\Gamma^\mu_{\nu\rho}\frac{\dd x^\nu}{\dd\lambda}\frac{\dd x^\rho}{\dd\lambda}=0 .
$$

## Levi-Civita connection

Given a metric $g_{\mu\nu}$, there is a unique connection that is torsion-free ($\Gamma^\lambda_{\mu\nu}=\Gamma^\lambda_{\nu\mu}$) and metric compatible ($\nabla_\lambda g_{\mu\nu}=0$), so lengths and angles are preserved by parallel transport. Its coefficients are

$$
\Gamma^\lambda_{\mu\nu}=\tfrac12g^{\lambda\sigma}\left(\partial_\mu g_{\sigma\nu}+\partial_\nu g_{\sigma\mu}-\partial_\sigma g_{\mu\nu}\right).
$$

In general relativity this is the gravitational "force field": $\Gamma$ can be made to vanish at a point by a choice of coordinates (the equivalence principle), but not its derivatives, and geodesics are the paths of freely falling particles.

## Worked example: polar coordinates

The flat plane in polar coordinates $(r,\varphi)$ has $g=\mathrm{diag}(1,r^2)$, so $g^{\varphi\varphi}=1/r^2$. The only nonzero Christoffel symbols are

$$
\Gamma^r_{\varphi\varphi}=-\tfrac12\partial_rg_{\varphi\varphi}=-r,\qquad
\Gamma^\varphi_{r\varphi}=\Gamma^\varphi_{\varphi r}=\tfrac12g^{\varphi\varphi}\partial_rg_{\varphi\varphi}=\frac1r .
$$

The geodesic equations become $\ddot r-r\dot\varphi^2=0$ and $\ddot\varphi+\tfrac2r\dot r\dot\varphi=0$, where the dot is $\dd/\dd\lambda$. They describe straight lines. Check with a circular motion $r=R$, $\varphi=\omega\lambda$, which is not a straight line: $\ddot r-r\dot\varphi^2=-R\omega^2\neq0$, and the quantity $-R\omega^2$ is exactly the radial acceleration (centripetal, directed toward the centre, magnitude $R\omega^2$) that would be needed to bend the path. For $R=2\unit{m}$ and $\omega=3\unit{s^{-1}}$ this is $18\unit{m/s^2}$. The non-zero $\Gamma$ here reflect only the curvilinear coordinates: the plane is flat.

## Beyond the Levi-Civita connection

A connection does not need a metric. The same structure acts on internal indices of a field, such as a gauge multiplet, where the connection coefficients are the gauge potentials $A_\mu$ and $\nabla_\mu\to\partial_\mu-\mathrm i A_\mu$, see [fiber bundles and gauge connections](fiber-bundles-and-gauge-connections.md). A difference of covariant derivatives measures the [curvature](curvature.md), and the difference of $\nabla_VW-\nabla_WV-[V,W]$ measures the torsion, which vanishes for the Levi-Civita connection.
