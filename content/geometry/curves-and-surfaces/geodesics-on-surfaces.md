---
id: geometry/curves-and-surfaces/geodesics-on-surfaces
title: "Geodesics on surfaces"
summary: "The straightest and locally shortest curves on a surface, with Clairaut's relation on surfaces of revolution."
prerequisites: [geometry/curves-and-surfaces/gaussian-curvature, analysis/variational-and-asymptotic-methods/euler-lagrange-equation]
tags: [differential-geometry, geodesic, surface-of-revolution]
aliases: [geodetiche, geodetiche di una superficie, relazione di Clairaut]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Clairaut's relation (differential geometry)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Clairaut%27s_relation_(differential_geometry)"
    license: "CC-BY-SA-4.0"
    note: 'Statement of the theorem: r sin(psi) is constant along a geodesic; converse for curves with no part along a parallel; angular momentum argument.'
  - title: "Differential geometry of surfaces"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Differential_geometry_of_surfaces"
    license: "CC-BY-SA-4.0"
    note: 'Sections Geodesics, Geodesic curvature (acceleration normal to the surface, k_g = 0, Euler equations) and Surfaces of revolution (meridians; parallels with stationary radius).'
---

Walk on a curved surface without ever turning left or right. The surface itself forces your path to bend, because you must stay on it, but you add no bending of your own. The path you trace is a geodesic. A thread pulled tight on a smooth convex body follows one too, since any sideways bend could be straightened to save length. This page makes both descriptions precise, "straightest" and "locally shortest", and shows how a single conserved quantity describes the geodesics of a vase, a cone or a sphere.

## Definition: no sideways acceleration

Let $S\subset\mathbb R^3$ be a regular smooth surface, oriented by a unit normal $\vec n$, and let $\gamma:I\to S$ be a smooth curve with unit speed. Since $\gamma'\cdot\gamma'=1$, differentiation gives $\gamma''\cdot\gamma'=0$. So $\gamma''$ is a combination of the two remaining directions of the orthonormal frame $\gamma',\ \vec n\times\gamma',\ \vec n$:

$$
\gamma''=\kappa_g\,(\vec n\times\gamma')+\kappa_n\,\vec n .
$$

The number $\kappa_n$ is the *normal curvature*: every curve on $S$ through that point with that direction has the same one, so it belongs to the surface (see [Gaussian curvature](gaussian-curvature.md)). The number $\kappa_g$ is the **geodesic curvature**: it measures the turning seen by an inhabitant of $S$.

**Definition.** A smooth curve $\gamma$ on $S$, not necessarily of unit speed, is a **geodesic** if $\gamma''(t)$ is normal to $S$ at $\gamma(t)$ for every $t$.

The speed of a geodesic is automatically constant, because $\gamma'$ is tangent and so $\frac{\dd}{\dd t}|\gamma'|^2=2\gamma''\cdot\gamma'=0$. For a unit-speed curve the definition says exactly that $\kappa_g=0$. In a plane, $\vec n$ is constant and $\gamma''$ lies in the plane, so $\gamma''=0$: the geodesics are the straight lines, run at constant speed.

## The equations of geodesics

Take a patch $\vec x(u,v)$ and write $\gamma(t)=\vec x(u(t),v(t))$. With the coefficients $E,F,G$ of the [first fundamental form](first-fundamental-form.md), put

$$
\mathcal L(u,v,u',v')=\tfrac12|\gamma'|^2=\tfrac12\big(E\,u'^2+2F\,u'v'+G\,v'^2\big).
$$

**Proposition.** $\gamma$ is a geodesic if and only if $u(t),v(t)$ satisfy the [Euler-Lagrange equations](../../analysis/variational-and-asymptotic-methods/euler-lagrange-equation.md) of $\mathcal L$.

*Proof.* From $\gamma'=\vec x_uu'+\vec x_vv'$ we read $\partial\gamma'/\partial u'=\vec x_u$ and $\partial\gamma'/\partial u=\vec x_{uu}u'+\vec x_{uv}v'=\frac{\dd}{\dd t}\vec x_u$. Hence $\partial \mathcal L/\partial u'=\gamma'\cdot\vec x_u$ and $\partial \mathcal L/\partial u=\gamma'\cdot\frac{\dd}{\dd t}\vec x_u$, so

$$
\frac{\dd}{\dd t}\frac{\partial \mathcal L}{\partial u'}-\frac{\partial \mathcal L}{\partial u}
=\gamma''\cdot\vec x_u+\gamma'\cdot\frac{\dd}{\dd t}\vec x_u-\gamma'\cdot\frac{\dd}{\dd t}\vec x_u=\gamma''\cdot\vec x_u .
$$

The same computation holds for $v$. Both equations hold exactly when $\gamma''$ is orthogonal to $\vec x_u$ and $\vec x_v$, that is, normal to $S$. $\square$

Two facts follow. First, the equations involve $E,F,G$ alone, so a local isometry carries geodesics to geodesics: rolling a sheet of paper into a cylinder turns lines into helices, circles and generators. Second, since $EG-F^2>0$ the equations can be solved for $u'',v''$ as smooth functions of $u,v,u',v'$. The [Picard-Lindelöf theorem](../../real-analysis/metric-spaces/picard-lindelof-theorem.md) then gives, through each point and with each initial velocity, exactly one geodesic for a short time.

## Shortest curves are geodesics

**Proposition.** Let $\gamma:[0,\ell]\to S$ be a smooth unit-speed curve that is no longer than any other smooth curve on $S$ with the same ends. Then $\gamma$ is a geodesic.

*Proof.* Let $\gamma_\varepsilon$ be a smooth family of curves on $S$ with the same ends and $\gamma_0=\gamma$, and let $V=\partial\gamma_\varepsilon/\partial\varepsilon$ at $\varepsilon=0$. Differentiating the length under the integral sign, and using $|\gamma'|=1$,

$$
\frac{\dd}{\dd\varepsilon}\Big|_{0}\int_0^\ell|\gamma_\varepsilon'|\,\dd t=\int_0^\ell V'\cdot\gamma'\,\dd t=\big[V\cdot\gamma'\big]_0^\ell-\int_0^\ell V\cdot\gamma''\,\dd t=-\int_0^\ell V\cdot\gamma''\,\dd t ,
$$

because $V$ vanishes at the ends. This derivative must be zero. Suppose the tangential part $W$ of $\gamma''$ were non-zero at some interior time. In a patch around that point choose the variation, by moving $u$ and $v$, so that $V=\phi W$, with $\phi\ge0$ a smooth bump supported near that time and positive there. The derivative would be $-\int\phi|W|^2\,\dd t<0$, a contradiction. So $W=0$ inside, and at the ends by continuity. $\square$

The converse holds only locally: *every sufficiently short arc of a geodesic is the shortest curve between its ends*. The key step uses geodesic polar coordinates, in which the metric around a point $p$ is $\dd r^2+g(r,\theta)^2\,\dd\theta^2$ (we quote their existence). A curve inside this disc from $p$ to the point at distance $r_0$ has length

$$
\int\sqrt{r'^2+g^2\theta'^2}\,\dd t\ \ge\ \int|r'|\,\dd t\ \ge\ r_0 ,
$$

and a curve that leaves the disc has already covered more than $r_0$. The radial geodesic attains $r_0$.

Long geodesics can fail to be shortest. On a unit sphere, an arc of a great circle of length $3\pi/2$ is a geodesic, yet the rest of the circle joins the same ends with length $\pi/2$.

## Clairaut's relation

Rotate a unit-speed profile $(r(s),z(s))$, with $r>0$ and $r_s^2+z_s^2=1$, around the $z$ axis:

$$
\vec x(s,\varphi)=\big(r(s)\cos\varphi,\ r(s)\sin\varphi,\ z(s)\big),\qquad \mathcal L=\tfrac12\big(s'^2+r(s)^2\varphi'^2\big).
$$

The curves $\varphi=$ constant are the *meridians*; the circles $s=$ constant are the *parallels*. Let $\psi$ be the angle from the meridian direction to a unit-speed curve, so that $s'=\cos\psi$ and $r\varphi'=\sin\psi$.

**Theorem (Clairaut).** Along a unit-speed geodesic, $r\sin\psi$ is constant. Conversely, if $r\sin\psi=c$ along a smooth unit-speed curve that does not run along a parallel on any interval of time, the curve is a geodesic.

*Proof.* The angle $\varphi$ does not appear in $\mathcal L$, so its equation is $\frac{\dd}{\dd t}(r^2\varphi')=0$, and $r^2\varphi'=r\sin\psi$. For the converse, $r^2\varphi'=c$ is the $\varphi$ equation. The remaining one is $s''=r\,r_s\,\varphi'^2$. Unit speed gives $s'^2+c^2/r^2=1$; differentiating,

$$
2s's''-\frac{2c^2r_ss'}{r^3}=0,\qquad\text{so}\qquad s'\big(s''-r\,r_s\,\varphi'^2\big)=0 ,
$$

using $c^2=r^4\varphi'^2$. The bracket vanishes wherever $s'\ne0$. Such times are dense by hypothesis, so by continuity it vanishes always. $\square$

Every meridian is a geodesic ($c=0$). On a parallel $s'=s''=0$ and $\varphi'\neq0$, so the $s$ equation demands $r_s=0$: a parallel is a geodesic exactly where the profile radius is stationary, such as the equator of a sphere. Since $|\sin\psi|\le1$, a geodesic with constant $c$ stays where $r\ge|c|$.

## Two worked examples

**Sphere.** On the unit sphere, cross the equator, where $r=1$, at $\psi=30^\circ$ from the meridian. Then $c=0.5$, and the curve can rise until $r=\cos(\text{latitude})=0.5$, at latitude $60^\circ$. This agrees with geometry: the curve is a great circle whose plane is tilted by $90^\circ-30^\circ=60^\circ$.

**Cone.** Take a cone whose slant distance $\rho$ from the apex and radius $r$ satisfy $r=\rho/4$. Cut along a generator, it unrolls into a plane sector of angle $2\pi/4=90^\circ$. Two points at $\rho=1$ on opposite sides lie $45^\circ$ apart in the sector. The shortest path on this side is the straight chord, of length $2\sin22.5^\circ\approx0.765$; the arc of the parallel measures $\pi/4\approx0.785$ and the way over the apex measures $2$. By symmetry an equal path runs round the other side of the cone.

![Left: the cone cut open into a sector of 90 degrees, where the shortest geodesic (red) is a straight chord and the parallel (blue) an arc. Right: the same two curves on the cone; the geodesic climbs towards the apex.](../../../figures/geometry/curves-and-surfaces/geodesic-on-a-cone.svg)

Check Clairaut. The chord meets the generator at $67.5^\circ$ at its ends, so $r\sin\psi=0.25\times0.924\approx0.231$. At its midpoint it is perpendicular to the generator, with $\rho=\cos22.5^\circ\approx0.924$, so $r\sin\psi=0.924/4\approx0.231$.

## Common mistakes

- **Trusting $r\sin\psi=c$ on parallels.** Every parallel satisfies it, with $\psi=90^\circ$, but most parallels are not geodesics. The hypothesis in the converse cannot be dropped.
- **Reading "geodesic" as "shortest".** The property is local, as the long arc on the sphere shows.
- **Assuming a shortest curve exists.** In the plane without the origin, no curve from $(-1,0)$ to $(1,0)$ has the least length $2$, although lengths come as close to $2$ as we like.
- **Forgetting the parametrisation.** A line traversed at varying speed has the right shape, but $\gamma''$ is not normal; it becomes a geodesic after a change of parameter.

## Where it leads

Geodesics play the part of lines in [spherical](../euclidean-geometry/spherical-geometry.md) and [hyperbolic geometry](../euclidean-geometry/hyperbolic-geometry.md). The angles of a triangle with geodesic sides reveal the total curvature inside it, which is the content of the [Gauss-Bonnet theorem](gauss-bonnet-theorem.md). The same equations, written for spacetime, describe free fall in [general relativity](../../relativity/foundations-of-general-relativity/geodesics.md).
