---
id: geometry/differential-geometry/connections-and-covariant-derivative
title: Connections and covariant derivative
summary: A rule for differentiating tensor fields that accounts for the geometry of the space.
prerequisites: [geometry/differential-geometry/vector-fields-on-manifolds]
tags: [connection, covariant-derivative, geodesics, christoffel]
aliases: [connessioni e derivata covariante, derivata covariante]
references:
  - title: "Christoffel symbols"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Christoffel_symbols"
    license: "CC-BY-SA-4.0"
    note: "Inhomogeneous term in the transformation law, absent for linear changes; lower-index symmetry; symbols fixed by the metric alone."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
A steady wind blows from the west over a flat field. Describe it with $x$ and $y$ components and they are the same everywhere. Describe it instead with a component away from a central mast and one around it, and they change from place to place, although the wind does not. The numbers vary because the reference directions turn. To know whether a vector field really changes, the turning of the basis must be subtracted. On a curved space there is no fixed background to check against, so the subtraction has to be given as a rule. That rule is a **connection**, and the derivative corrected by it is the **covariant derivative**.

## Why the ordinary derivative fails

Let $V^\nu$ be the components of a [vector field](vector-fields-on-manifolds.md) in coordinates $x^\mu$. In new coordinates $x'^\mu$, $V'^\nu=\frac{\partial x'^\nu}{\partial x^\lambda}V^\lambda$. Differentiate this:

$$
\frac{\partial V'^\nu}{\partial x'^\mu}=\frac{\partial x^\alpha}{\partial x'^\mu}\frac{\partial x'^\nu}{\partial x^\lambda}\,\partial_\alpha V^\lambda+\frac{\partial x^\alpha}{\partial x'^\mu}\frac{\partial^2x'^\nu}{\partial x^\alpha\partial x^\lambda}\,V^\lambda .
$$

The first term is the law of a tensor. The second is not, and it vanishes only for linear changes of coordinates. So "$\partial_\mu V^\nu=0$" may hold in one system and fail in another: it says nothing about the field itself.

## The covariant derivative

Write the field with its basis vectors, $V=V^\lambda\vec e_\lambda$, where $\vec e_\lambda=\partial_\lambda$ points along the coordinate curve of $x^\lambda$. A connection says how the basis changes from point to point. The change of $\vec e_\lambda$ in the direction $\mu$ is a vector, so it can be expanded in the basis:

$$
\nabla_\mu\vec e_\lambda=\Gamma^\nu_{\mu\lambda}\,\vec e_\nu .
$$

The numbers $\Gamma^\nu_{\mu\lambda}$ are the **connection coefficients**. The product rule then gives $\nabla_\mu(V^\lambda\vec e_\lambda)=(\partial_\mu V^\lambda)\,\vec e_\lambda+V^\lambda\,\Gamma^\nu_{\mu\lambda}\,\vec e_\nu$, or in components

$$
\nabla_\mu V^\nu=\partial_\mu V^\nu+\Gamma^\nu_{\mu\lambda}V^\lambda .
$$

For a covector the sign is opposite, $\nabla_\mu\omega_\nu=\partial_\mu\omega_\nu-\Gamma^\lambda_{\mu\nu}\omega_\lambda$, because $\omega_\nu V^\nu$ is a function and its covariant derivative must be the ordinary one. A tensor gets one such term for each index.

The coefficients $\Gamma$ are not a tensor. Their own transformation law has an extra term, exactly the one needed to cancel the unwanted term above, so that $\nabla_\mu V^\nu$ is a tensor.

## Parallel transport and geodesics

Along a curve $x^\mu(\lambda)$ with tangent $u^\mu=\dd x^\mu/\dd\lambda$, a vector is **parallel transported** if $u^\mu\nabla_\mu V^\nu=0$: at every small step it is kept "the same" according to the connection. A **geodesic** is a curve that transports its own tangent, and so never turns:

$$
\frac{\dd^2x^\mu}{\dd\lambda^2}+\Gamma^\mu_{\nu\rho}\frac{\dd x^\nu}{\dd\lambda}\frac{\dd x^\rho}{\dd\lambda}=0 .
$$

It is the analogue of a straight line. On a sphere, with the connection described next, the geodesics are the great circles.

## The connection of a metric

A space has many possible connections. When there is a metric $g_{\mu\nu}$, two natural requirements select exactly one, the **Levi-Civita connection**. The coefficients must be symmetric, $\Gamma^\lambda_{\mu\nu}=\Gamma^\lambda_{\nu\mu}$ (no *torsion*), and transport must preserve lengths and angles, $\nabla_\lambda g_{\mu\nu}=0$.

To find it, write $\Gamma_{\sigma\mu\nu}=g_{\sigma\lambda}\Gamma^\lambda_{\mu\nu}$. The second requirement, with the indices in three orders, reads

$$
\begin{aligned}
\partial_\mu g_{\sigma\nu}&=\Gamma_{\sigma\mu\nu}+\Gamma_{\nu\mu\sigma},\\
\partial_\nu g_{\sigma\mu}&=\Gamma_{\sigma\nu\mu}+\Gamma_{\mu\nu\sigma},\\
\partial_\sigma g_{\mu\nu}&=\Gamma_{\mu\sigma\nu}+\Gamma_{\nu\sigma\mu}.
\end{aligned}
$$

Add the first two and subtract the third. By the symmetry in the last two indices, four of the six terms cancel and $2\Gamma_{\sigma\mu\nu}$ remains. Raising the index with the inverse metric $g^{\lambda\sigma}$,

$$
\Gamma^\lambda_{\mu\nu}=\tfrac12g^{\lambda\sigma}\left(\partial_\mu g_{\sigma\nu}+\partial_\nu g_{\sigma\mu}-\partial_\sigma g_{\mu\nu}\right).
$$

These are the **Christoffel symbols**. They contain first derivatives of the metric, so for coordinates that are lengths their units are $1/\text{m}$.

The second requirement does what it promises. If $V$ and $W$ are both transported along a curve with tangent $u$, the product rule gives

$$
\frac{\dd}{\dd\lambda}\big(g_{\mu\nu}V^\mu W^\nu\big)=u^\lambda\nabla_\lambda\big(g_{\mu\nu}V^\mu W^\nu\big)=0,
$$

because each of the three factors has zero derivative along the curve. Transported vectors keep their lengths and the angles between them. In particular the tangent of a geodesic has constant length, so a freely moving particle on a curved surface keeps its speed.

## Worked example: polar coordinates

In polar coordinates $(r,\varphi)$ the flat plane has $g_{rr}=1$ and $g_{\varphi\varphi}=r^2$. Only $\partial_rg_{\varphi\varphi}=2r$ is non-zero, so the only non-zero symbols are

$$
\Gamma^r_{\varphi\varphi}=-\tfrac12\,\partial_rg_{\varphi\varphi}=-r,\qquad
\Gamma^\varphi_{r\varphi}=\Gamma^\varphi_{\varphi r}=\frac1{2r^2}\,\partial_rg_{\varphi\varphi}=\frac1r .
$$

Now test the wind of the introduction: the constant unit vector along $x$. Its polar components follow from $V^r=\partial r/\partial x$ and $V^\varphi=\partial\varphi/\partial x$:

$$
V^r=\cos\varphi,\qquad V^\varphi=-\frac{\sin\varphi}{r}.
$$

![(a) The same constant vector (thick) at four points of a circle, with the local $r$ direction (thin, solid) and $\varphi$ direction (thin, dashed), which turn from point to point. (b) Its components at $r=2$ therefore vary with the angle, although the vector does not. The terms with $\Gamma$ remove exactly this variation.](../../../figures/geometry/differential-geometry/constant-vector-polar-components.svg)

Both components vary, as panel (b) shows. Take $r=2\unit{m}$ and $\varphi=60^\circ$. There $V^r=0.500$ and $V^\varphi=-0.433\unit{m^{-1}}$, and the ordinary derivative is $\partial_\varphi V^r=-\sin60^\circ=-0.866$. The correction is $\Gamma^r_{\varphi\varphi}V^\varphi=(-2)(-0.433)=+0.866$. The sum is $\nabla_\varphi V^r=0$. In general,

$$
\nabla_\varphi V^r=-\sin\varphi+(-r)\Big(-\frac{\sin\varphi}r\Big)=0,\qquad
\nabla_\varphi V^\varphi=-\frac{\cos\varphi}r+\frac1r\cos\varphi=0 ,
$$

and $\nabla_rV^r$ and $\nabla_rV^\varphi$ vanish in the same way. The covariant derivative recognises the vector as constant.

**Straight lines.** The geodesic equations are $\ddot r-r\dot\varphi^2=0$ and $\ddot\varphi+\frac2r\dot r\dot\varphi=0$, with dots for $\dd/\dd\lambda$. The line $x=\lambda$, $y=1$ has $r=\sqrt{1+\lambda^2}$, hence $\ddot r=1/r^3$. From $\tan\varphi=1/\lambda$ comes $\dot\varphi=-1/r^2$, so $r\dot\varphi^2=1/r^3$ too, and the first equation holds. The second says that $r^2\dot\varphi$ is constant, and here it equals $-1$. A circle at constant speed satisfies the second equation but not the first. With $r=2\unit{m}$ and $\dot\varphi=3\unit{s^{-1}}$ the left side is $-r\dot\varphi^2=-18\unit{m/s^2}$, the centripetal acceleration of [polar kinematics](../../mechanics/kinematics/kinematics-in-polar-coordinates.md). A force must supply it.

## Common mistakes

- **"Non-zero $\Gamma$ means a curved space."** The plane above is flat. Only a combination of $\Gamma$ and its derivatives, the [curvature](curvature.md) tensor, can tell.
- **"$\Gamma$ is a tensor."** For a symmetric connection one can always choose coordinates in which all $\Gamma$ vanish at one given point. A tensor that is zero in one system is zero in all.
- **Forgetting that components are not lengths.** $V^\varphi$ here is in $\mathrm{m^{-1}}$. The physical size of the angular part is $r|V^\varphi|$.
- **Taking a geodesic for the shortest path.** Going the long way round a great circle is also a geodesic. The shortest path is a geodesic, but the converse is false.

## Connections

In general relativity the paths of freely falling bodies are geodesics of spacetime. That $\Gamma$ can be made to vanish at a point is the mathematical form of the [equivalence principle](../../relativity/foundations-of-general-relativity/equivalence-principle.md). Transport around a closed loop may fail to return the same vector, and measuring this failure is the subject of [curvature](curvature.md). A connection does not need a metric: in [gauge theories](fiber-bundles-and-gauge-connections.md) the potential plays the role of $\Gamma$ and compares internal states, such as phases, at different points. The [Lie derivative](lie-derivative.md) is the other way to differentiate a tensor, by dragging it along a flow.
