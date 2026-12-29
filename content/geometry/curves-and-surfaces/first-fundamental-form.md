---
id: geometry/curves-and-surfaces/first-fundamental-form
title: "Surfaces and the first fundamental form"
summary: "Parametrised surfaces, tangent planes, and the metric that gives lengths, angles and areas on them."
prerequisites: [geometry/curves-and-surfaces/curves-in-space, calculus/multivariable-calculus/surface-integrals]
tags: [surfaces, metric, isometry]
aliases: [prima forma fondamentale, superfici parametrizzate, piano tangente]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "First fundamental form"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/First_fundamental_form"
    license: "CC-BY-SA-4.0"
    note: "Coefficients E, F, G and their matrix, line element, area element via Lagrange's identity, unit sphere example."
---
A flat map of the Earth gives two numbers, longitude and latitude, for each place. To find a real distance you need more: near the pole a degree of longitude is a short walk, at the equator it is over a hundred kilometres. The missing information is a rule that converts small changes of the coordinates into true lengths, and this rule varies from point to point. For a surface in space the rule is the **first fundamental form**. Once it is known, lengths, angles and areas on the surface can be computed without looking at the surrounding space again.

## Parametrised surfaces and tangent planes

Let $U\subseteq\mathbb R^2$ be open. A **regular parametrised surface** is a continuously differentiable map $\vec x:U\to\mathbb R^3$, $(u,v)\mapsto\vec x(u,v)$, whose partial derivatives $\vec x_u$ and $\vec x_v$ are linearly independent at every point. Equivalently, $\vec x_u\times\vec x_v\ne\vec 0$. For the area formulas below we also ask that $\vec x$ be injective, so that no piece is counted twice.

A curve on the surface is obtained by moving the parameters: $\vec r(t)=\vec x(u(t),v(t))$ with $u,v$ continuously differentiable. The chain rule gives its velocity,
$$
\vec r\,'=u'\,\vec x_u+v'\,\vec x_v .
$$
So every velocity at a point $P=\vec x(u_0,v_0)$ is a combination of $\vec x_u$ and $\vec x_v$. Conversely, any combination $a\vec x_u+b\vec x_v$ is the velocity at $t=0$ of the curve with $u=u_0+at$, $v=v_0+bt$. The velocities therefore fill the whole plane spanned by $\vec x_u$ and $\vec x_v$, the **tangent plane** at $P$, and the vector $\vec x_u\times\vec x_v$ is normal to it.

## The form and what it measures

The **first fundamental form** at a point is the [dot product](../vector-algebra/dot-product.md) of space restricted to the tangent plane. In the basis $\vec x_u,\vec x_v$ it has the coefficients
$$
E=\vec x_u\cdot\vec x_u,\qquad F=\vec x_u\cdot\vec x_v,\qquad G=\vec x_v\cdot\vec x_v,\qquad g=\begin{pmatrix}E&F\\F&G\end{pmatrix},
$$
and the squared length of $a\vec x_u+b\vec x_v$ is $Ea^2+2Fab+Gb^2$. This is a positive definite [quadratic form](../../algebra/linear-algebra/quadratic-forms.md), since the length of a non-zero vector is positive and $a\vec x_u+b\vec x_v=\vec0$ forces $a=b=0$.

**Length.** Applying this to the velocity of a curve,
$$
\ell=\int_{t_0}^{t_1}\sqrt{E\,u'^2+2F\,u'v'+G\,v'^2}\;\dd t ,
$$
where $E,F,G$ are evaluated along the curve. The shorthand is $\dd s^2=E\,\dd u^2+2F\,\dd u\,\dd v+G\,\dd v^2$.

**Angle.** The angle $\beta$ between tangent vectors with components $(a,b)$ and $(c,d)$ satisfies
$$
\cos\beta=\frac{Eac+F(ad+bc)+Gbd}{\sqrt{Ea^2+2Fab+Gb^2}\,\sqrt{Ec^2+2Fcd+Gd^2}} .
$$
For the coordinate curves themselves this is $F/\sqrt{EG}$, so they meet at right angles exactly where $F=0$.

**Area.** The [surface integral](../../calculus/multivariable-calculus/surface-integrals.md) for area uses the factor $|\vec x_u\times\vec x_v|$. If $\beta$ is the angle between $\vec x_u$ and $\vec x_v$,
$$
|\vec x_u\times\vec x_v|^2=EG\sin^2\beta=EG-EG\cos^2\beta=EG-F^2=\det g ,
$$
so the area of the image of a region $D\subseteq U$ is
$$
A=\iint_D\sqrt{EG-F^2}\;\dd u\,\dd v .
$$

## Changing the parameters

The coefficients depend on the parametrisation; the lengths, angles and areas do not. Suppose $u,v$ are continuously differentiable functions of new parameters $p,q$, with $(p,q)\mapsto(u,v)$ one-to-one and with invertible Jacobian matrix $J$, and $\vec y(p,q)=\vec x(u(p,q),v(p,q))$. By the chain rule $\vec y_p=u_p\vec x_u+v_p\vec x_v$ and $\vec y_q=u_q\vec x_u+v_q\vec x_v$: the columns of $J$ are the components of $\vec y_p$ and $\vec y_q$. Taking dot products,
$$
\tilde g=J^T g\,J,\qquad \sqrt{\det\tilde g}=|\det J|\sqrt{\det g}.
$$
The factor $|\det J|$ is the one that appears in the [change of variables in a double integral](../../calculus/multivariable-calculus/change-of-variables-in-multiple-integrals.md), so the area comes out the same. For lengths, the components of a velocity transform by $J$, and the two effects cancel: with $w$ the components in the new parameters, $w^TJ^TgJw=(Jw)^Tg(Jw)$.

## Worked example: the sphere

Take radius $R$, colatitude $\theta\in(0,\pi)$ measured from the north pole, and longitude $\varphi\in(0,2\pi)$, which leaves out one meridian, a set of zero area:
$$
\vec x(\theta,\varphi)=R(\sin\theta\cos\varphi,\ \sin\theta\sin\varphi,\ \cos\theta).
$$
Differentiating, $E=R^2$, $F=0$, $G=R^2\sin^2\theta$, that is
$$
\dd s^2=R^2\,\dd\theta^2+R^2\sin^2\theta\,\dd\varphi^2 .
$$

*Parallels.* At latitude $60^\circ$, so $\theta=\pi/6$, a full turn in $\varphi$ has length $2\pi R\sin(\pi/6)=\pi R$, half of the equator.

*Area.* Here $\sqrt{EG-F^2}=R^2\sin\theta$, so the cap $\theta<\theta_0$ has area $2\pi R^2(1-\cos\theta_0)$. For $\theta_0\to\pi$ this tends to $4\pi R^2$, the area of the sphere.

*A course at constant bearing.* A ship on a sphere with $R=1$ leaves the equator and always sails north-east, at $45^\circ$ to the meridians. Its velocity has equal components along the two perpendicular unit directions, so $-\theta'=\sin\theta\,\varphi'$. From the equator to latitude $60^\circ$ the length is
$$
\ell=\int_{\pi/6}^{\pi/2}\sqrt{1+\sin^2\theta\left(\frac{\dd\varphi}{\dd\theta}\right)^2}\,\dd\theta=\sqrt2\cdot\frac{\pi}{3}\approx1.481,
$$
and the longitude gained is
$$
\Delta\varphi=\int_{\pi/6}^{\pi/2}\frac{\dd\theta}{\sin\theta}=-\ln\tan\frac{\pi}{12}\approx1.317\ \text{rad}\approx75.5^\circ .
$$
As a check, the great-circle distance between the end points is $\arccos(\cos60^\circ\cos\Delta\varphi)\approx1.445$. It is slightly shorter than the course, as it should be: a constant bearing is convenient to steer but is not the shortest route here.

![Left: on the unit sphere, the course that cuts every meridian at 45 degrees, from the equator to latitude 60 degrees. Right: the same course in the longitude-latitude plane, where it starts at 45 degrees but then flattens: a degree of longitude is worth less and less true length, so more of them are needed.](../../../figures/geometry/curves-and-surfaces/sphere-constant-bearing.svg)

## Surfaces with the same form

If two surfaces can be given parametrisations on the same $U$ with the same $E,F,G$, then corresponding curves have equal lengths. Such a correspondence is called a **local isometry**. An inhabitant who measures lengths only within small corresponding pieces cannot tell the surfaces apart. (A walk all the way round can: a cylinder has the same form as the plane, but closes up.)

A cone shows how this works. With half-angle $\alpha$ and distance $\rho>0$ from the apex,
$$
\vec x(\rho,\varphi)=(\rho\sin\alpha\cos\varphi,\ \rho\sin\alpha\sin\varphi,\ \rho\cos\alpha),\qquad \dd s^2=\dd\rho^2+\rho^2\sin^2\!\alpha\,\dd\varphi^2 .
$$
Setting $\psi=\varphi\sin\alpha$ turns this into $\dd\rho^2+\rho^2\,\dd\psi^2$, the form of the plane in polar coordinates. So the cone, cut along a line, unrolls onto a flat sector without stretching.

Take $\alpha=30^\circ$ and two points at distance $1$ from the apex on opposite sides. Walking round the parallel costs $\pi\sin30^\circ=\pi/2\approx1.571$. On the unrolled sector the points are separated by an angle $\pi/2$, and the straight segment between them has length $\sqrt2\approx1.414$. Rolled back up, it is a shorter path, one that passes closer to the apex.

## Common mistakes

- **Treating coordinate differences as distances.** On the sphere $\dd\varphi$ is an angle; the length is $R\sin\theta\,\dd\varphi$.
- **Blaming the surface for a bad parametrisation.** At $\theta=0$ the sphere has $EG-F^2=0$, so the parametrisation fails there, but the pole is an ordinary point and other coordinates cover it. At the apex of the cone the fault is in the surface itself, which has no tangent plane there.
- **Thinking that equal forms mean equal shapes in space.** The cone and the plane agree in $E,F,G$ and look different from outside.
- **Comparing coefficients in different coordinates.** Different-looking $E,F,G$ may describe the same geometry, as $\rho^2\sin^2\alpha$ and $\rho^2$ did above.

## Where it leads

A sphere cannot be unrolled like a cone. The reason is a quantity computed from $E,F,G$ and their derivatives, the [Gaussian curvature](gaussian-curvature.md), which is zero for the plane and not for the sphere. The form also decides which paths are shortest, the subject of [geodesics on surfaces](geodesics-on-surfaces.md). Dropping the surrounding space altogether and keeping a form at each point leads to metrics on [manifolds](../differential-geometry/manifolds.md).
