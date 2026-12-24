---
id: geometry/differential-geometry/curvature
title: Curvature
summary: A measure of how parallel transport depends on the path, encoded in the Riemann tensor.
prerequisites: [geometry/differential-geometry/connections-and-covariant-derivative]
tags: [curvature, riemann-tensor, parallel-transport]
aliases: [curvatura]
references:
  - title: "Riemann curvature tensor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Riemann_curvature_tensor"
    license: "CC-BY-SA-4.0"
    note: "Failure of parallel transport around a loop; list of symmetries; one component on a surface, scalar equal to twice K; differing sign conventions."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Walk around a city block holding a lance, never turning it relative to your last step. Back at the start, the lance points as it did before. Now do the same on a much longer journey: from the North Pole down to the equator, a quarter of the way around it, and back to the Pole. The lance has never been turned, and yet it points $90^\circ$ away from its first direction. This failure to come back is **curvature**. It can be found by travellers who never leave the surface, with no view from outside, and that is why the idea applies to spacetime.

## Transport around a loop

Keeping a vector parallel along a path is the job of a [connection](connections-and-covariant-derivative.md); here it is the one determined by the metric. In panel (a) of the figure a vector starts at the pole N, pointing along the first leg. That leg is a geodesic, so the vector stays tangent to it and arrives at A pointing south. Along the equator it keeps its right angle with the path and still points south. On the last leg it points backwards along the motion, and it arrives at N along the direction of B.

![(a) Transport around one eighth of a sphere, N to A to B and back. The vector (solid arrows) is never turned relative to the surface, yet it returns at $90^\circ$ to its start (dashed arrow). (b) On the plane the same procedure returns the vector unchanged. The angle of rotation equals the excess of the angle sum over $180^\circ$.](../../../figures/geometry/differential-geometry/parallel-transport-octant.svg)

The angle of rotation grows with the area enclosed. On a surface, the **Gaussian curvature** $K$ at a point is the rotation angle per unit area for a small loop around it, counted positive when the vector turns in the sense in which the loop is traversed:

$$
K=\lim_{\text{area}\to0}\frac{\text{rotation angle}}{\text{area}} .
$$

An angle in radians is a pure number, so $K$ is measured in $\mathrm{m^{-2}}$. For the triangle in the figure, on a sphere of radius $a$, the angle is $\pi/2$ and the area is $4\pi a^2/8=\pi a^2/2$. The ratio is $1/a^2$, and by symmetry it is the same everywhere on the sphere.

## The Riemann tensor

In more than two dimensions the loop can lie in different planes and the vector can turn in different planes, so a single number is not enough. A tiny loop is a step along $x^\mu$, a step along $x^\nu$ and the way back. The failure to close is therefore measured by the commutator of covariant derivatives. Expand it for a vector field $V^\rho$ and a connection $\Gamma$ without torsion:

$$
\nabla_\mu\nabla_\nu V^\rho=\partial_\mu\big(\partial_\nu V^\rho+\Gamma^\rho_{\nu\sigma}V^\sigma\big)+\Gamma^\rho_{\mu\lambda}\big(\partial_\nu V^\lambda+\Gamma^\lambda_{\nu\sigma}V^\sigma\big)-\Gamma^\lambda_{\mu\nu}\nabla_\lambda V^\rho .
$$

Subtract the same expression with $\mu$ and $\nu$ exchanged. The second derivatives cancel, and so do the last terms, by the symmetry of $\Gamma$. The terms $\Gamma^\rho_{\nu\sigma}\partial_\mu V^\sigma+\Gamma^\rho_{\mu\sigma}\partial_\nu V^\sigma$ are symmetric in $\mu$ and $\nu$, so they cancel too. No derivative of $V$ survives:

$$
[\nabla_\mu,\nabla_\nu]V^\rho=R^\rho{}_{\sigma\mu\nu}V^\sigma,
$$

$$
R^\rho{}_{\sigma\mu\nu}=\partial_\mu\Gamma^\rho_{\nu\sigma}-\partial_\nu\Gamma^\rho_{\mu\sigma}+\Gamma^\rho_{\mu\lambda}\Gamma^\lambda_{\nu\sigma}-\Gamma^\rho_{\nu\lambda}\Gamma^\lambda_{\mu\sigma}.
$$

This is the **Riemann tensor**. It is a tensor although $\Gamma$ is not, because the left side of the first formula is one. If it vanishes in a region, coordinates with a constant metric exist around every point of that region, and the space is **flat** there.

With all indices lowered, $R_{\rho\sigma\mu\nu}$ changes sign when the indices of either pair are exchanged, and it is unchanged when the two pairs are swapped. Moreover $R_{\rho\sigma\mu\nu}+R_{\rho\mu\nu\sigma}+R_{\rho\nu\sigma\mu}=0$. These symmetries leave $n^2(n^2-1)/12$ independent components in dimension $n$: one for a surface, six in three dimensions, twenty in spacetime.

## Ricci tensor and scalar curvature

Two contractions summarise the tensor:

$$
R_{\sigma\nu}=R^\rho{}_{\sigma\rho\nu},\qquad R=g^{\sigma\nu}R_{\sigma\nu} .
$$

The **Ricci tensor** $R_{\sigma\nu}$ describes how the volume of a small ball of neighbouring geodesics starts to shrink or grow. The **scalar curvature** $R$ is a single number at each point. For a surface everything reduces to the Gaussian curvature:

$$
R_{\rho\sigma\mu\nu}=K\,(g_{\rho\mu}g_{\sigma\nu}-g_{\rho\nu}g_{\sigma\mu}),\qquad R_{\sigma\nu}=K\,g_{\sigma\nu},\qquad R=2K .
$$

## Worked example: the sphere

On a sphere of radius $a$, with polar angle $\theta$ and azimuth $\varphi$, the metric is $g_{\theta\theta}=a^2$, $g_{\varphi\varphi}=a^2\sin^2\theta$. The non-zero Christoffel symbols are

$$
\Gamma^\theta_{\varphi\varphi}=-\frac{1}{2a^2}\,\partial_\theta\big(a^2\sin^2\theta\big)=-\sin\theta\cos\theta,\qquad
\Gamma^\varphi_{\theta\varphi}=\Gamma^\varphi_{\varphi\theta}=\frac{\cos\theta}{\sin\theta}.
$$

Put $\rho=\theta$, $\sigma=\varphi$, $\mu=\theta$, $\nu=\varphi$ in the definition. Two of the four terms vanish, and

$$
R^\theta{}_{\varphi\theta\varphi}=\partial_\theta\Gamma^\theta_{\varphi\varphi}-\Gamma^\theta_{\varphi\varphi}\Gamma^\varphi_{\theta\varphi}
=-(\cos^2\theta-\sin^2\theta)+\cos^2\theta=\sin^2\theta .
$$

Lowering the first index multiplies by $a^2$, so $R_{\theta\varphi\theta\varphi}=a^2\sin^2\theta$. Dividing by $g_{\theta\theta}g_{\varphi\varphi}=a^4\sin^2\theta$ gives $K=1/a^2$, in agreement with the loop argument, and $R=2/a^2$.

**Numbers.** For the Earth, with $a=6371\unit{km}$, $K=2.46\times10^{-14}\unit{m^{-2}}$. A triangle of $10^5\unit{km^2}$, the size of a small country, has an angle sum exceeding $180^\circ$ by $K\times\text{area}=2.46\times10^{-3}\unit{rad}=0.14^\circ$. For a city block the excess is far below anything measurable, which is why the lance came back unturned.

**Limiting case.** As $a\to\infty$, $K\to0$ and the sphere approaches the plane.

## A physical check: Foucault's pendulum

The swing plane of a [Foucault pendulum](../../mechanics/kinematics/foucault-pendulum.md) is parallel transported around its circle of latitude as the Earth turns. The cap north of latitude $\lambda$ has area $2\pi a^2(1-\sin\lambda)$. Times $K$, this predicts a rotation of $2\pi(1-\sin\lambda)$ in the sense of the Earth's rotation. In Paris, $\lambda=48.85^\circ$ and the angle is $88.9^\circ$ per sidereal day, counterclockwise. A full turn less, this is $271.1^\circ$ clockwise, the known $360^\circ\sin\lambda$.

## Common mistakes

- **Calling a cylinder curved.** It can be unrolled into a plane without stretching, so $K=0$. What bends is its position in space, the *extrinsic* curvature. The tensor of this page is *intrinsic*: it uses only lengths measured on the surface.
- **Judging from the Christoffel symbols.** Those of polar coordinates on the plane are not zero, but the Riemann tensor is.
- **"Flat means like the whole plane."** Flatness is local. The cylinder and the flat torus are flat and have a different global shape.
- **Mixing sign conventions.** Some books define $R^\rho{}_{\sigma\mu\nu}$ or the Ricci tensor with the opposite sign. A safe test is that spheres have $R>0$ when the metric is positive.

## Connections

Curvature is built on the [covariant derivative](connections-and-covariant-derivative.md). Integrated over a closed surface it gives a pure number that depends only on the shape's number of holes, a result of [topology](topology-for-physicists.md). For a connection acting on internal phases, the same commutator gives the field strength of a [gauge field](fiber-bundles-and-gauge-connections.md). In general relativity the Riemann tensor describes tides, the relative acceleration of neighbouring falling bodies, and Einstein's equations tie the Ricci tensor to matter:

$$
R_{\mu\nu}-\tfrac12Rg_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu},
$$

with $G$ the gravitational constant, $c$ the speed of light and $T_{\mu\nu}$ the energy-momentum tensor (without a cosmological constant). The [expanding universe](../../cosmology/homogeneous-universe/flrw-metric.md) is their best-known homogeneous application.
