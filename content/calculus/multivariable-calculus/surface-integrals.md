---
id: calculus/multivariable-calculus/surface-integrals
title: "Surface integrals"
summary: "Areas of curved surfaces and the flux of a vector field through them, by parametrisation."
prerequisites: [calculus/multivariable-calculus/multiple-integrals, calculus/multivariable-calculus/line-integrals, geometry/vector-algebra/cross-product]
tags: [surface-area, flux, parametrisation]
aliases: [integrali di superficie, integrali superficiali, flusso di un campo vettoriale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Surface integral"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Surface_integral"
    license: "CC-BY-SA-4.0"
    note: "Definitions of scalar integral and flux, area of a graph, dependence on parametrisation, non-orientable surfaces."
---
How much paint covers a dome, and how much water passes each second through a net held in a stream? Both questions ask for a sum over a curved surface. For the paint, add up small pieces of area. For the water, add up small pieces of area too, but weigh each by how directly the flow crosses it: a piece of net parallel to the current catches nothing.

A surface integral makes both sums precise. The method is to describe the surface by two parameters, as a map describes the globe by longitude and latitude, and to correct for the distortion of the map. The correction factor comes from a cross product, and the rest is an ordinary [double integral](multiple-integrals.md).

## Parametrised surfaces and the area element

Let $D$ be a bounded region of the $(u,v)$ plane whose boundary has zero area, and let $\vec r:D\to\mathbb R^3$ have continuous partial derivatives $\vec r_u$ and $\vec r_v$, bounded on $D$. Call $S=\vec r(D)$ a **regular parametrised surface** if $\vec r$ is one-to-one and $\vec r_u\times\vec r_v\neq\vec 0$, except possibly on a set of zero area in $D$, such as its boundary.

With $u$ alone changing by $\Delta u$, the point moves by about $\vec r_u\,\Delta u$; with $v$ alone changing, by about $\vec r_v\,\Delta v$. A small rectangle of parameters becomes a small patch, nearly the parallelogram with these two sides. The length of a [cross product](../../geometry/vector-algebra/cross-product.md) is the area of the parallelogram, which motivates the definitions

$$
\dd S=|\vec r_u\times\vec r_v|\,\dd u\,\dd v,\qquad
\iint_S f\,\dd S=\iint_D f(\vec r(u,v))\,|\vec r_u\times\vec r_v|\,\dd u\,\dd v
$$

for $f$ continuous and bounded on $S$. Taking $f=1$ gives the **area** of $S$.

![A patch of the surface $z=1-x^2-y^2$ with its grid lines. The tangent vectors $\vec r_u$ and $\vec r_v$ follow its edges (lengths not to scale), and their cross product $\vec N$ is normal to the surface.](../../../figures/calculus/multivariable-calculus/surface-patch-normal.svg)

**Graphs.** For $z=g(x,y)$ take $\vec r(x,y)=(x,y,g(x,y))$. Then $\vec r_x=(1,0,g_x)$ and $\vec r_y=(0,1,g_y)$, so

$$
\vec r_x\times\vec r_y=(-g_x,\,-g_y,\,1),\qquad \dd S=\sqrt{1+g_x^2+g_y^2}\;\dd x\,\dd y .
$$

The factor is at least $1$: a tilted roof is larger than the floor under it. For the plane $z=x$ it is $\sqrt2$, as expected for a slope of $45^\circ$.

## The parametrisation does not matter

A definition through a parametrisation needs a check that another one gives the same answer. Let $(u,v)=G(s,t)$ be a one-to-one change of parameters from $E$ onto $D$, satisfying the hypotheses of the [change of variables theorem](change-of-variables-in-multiple-integrals.md), and let $\vec q(s,t)=\vec r(G(s,t))$. By the chain rule,

$$
\vec q_s=\vec r_u\,u_s+\vec r_v\,v_s,\qquad \vec q_t=\vec r_u\,u_t+\vec r_v\,v_t .
$$

Expand the cross product. The terms $\vec r_u\times\vec r_u$ and $\vec r_v\times\vec r_v$ vanish, and $\vec r_v\times\vec r_u=-\vec r_u\times\vec r_v$, so

$$
\vec q_s\times\vec q_t=(u_sv_t-u_tv_s)\;\vec r_u\times\vec r_v=\det G'\;\,\vec r_u\times\vec r_v .
$$

Taking lengths, and then changing variables,

$$
\iint_E f(\vec q)\,|\vec q_s\times\vec q_t|\,\dd s\,\dd t=\iint_E f(\vec r\circ G)\,|\vec r_u\times\vec r_v|\,|\det G'|\,\dd s\,\dd t=\iint_D f(\vec r)\,|\vec r_u\times\vec r_v|\,\dd u\,\dd v .
$$

The integral of a function is therefore the same for all parametrisations related by such changes of parameters: it belongs to the surface. The computation also shows that the vector $\vec r_u\times\vec r_v$ keeps its direction if $\det G'>0$ and reverses it if $\det G'<0$. This matters for flux.

## Flux and orientation

An **orientation** of $S$ is a continuous choice of a unit normal $\vec n$ at its points. For a closed surface, one that encloses a region, the usual choice points outwards. The **flux** of a continuous vector field $\vec F$ through the oriented surface is the integral of the normal component:

$$
\iint_S\vec F\cdot\vec n\,\dd S=\pm\iint_D\vec F(\vec r(u,v))\cdot(\vec r_u\times\vec r_v)\,\dd u\,\dd v .
$$

The sign is $+$ if $\vec r_u\times\vec r_v$ points along $\vec n$, and $-$ if it points the other way. The square root is gone: $\vec n$ is $\vec r_u\times\vec r_v$ divided by its length, and that length cancels against the one in $\dd S$. Reversing the orientation changes the sign of the flux, just as reversing a path changes the sign of the [line integral](line-integrals.md) of a field.

Not every surface has an orientation. On a Möbius strip, a normal carried once along the central circle returns pointing the opposite way, so no continuous choice exists. The strip has an area, but the flux through it as a whole is not defined.

## Worked examples

**The sphere.** With $\vec r=R\,(\sin\vartheta\cos\varphi,\,\sin\vartheta\sin\varphi,\,\cos\vartheta)$, for $0\le\vartheta\le\pi$ and $0\le\varphi\le2\pi$, the two tangent vectors are perpendicular. Their lengths are $|\vec r_\vartheta|=R$ and $|\vec r_\varphi|=R\sin\vartheta$, so $\dd S=R^2\sin\vartheta\,\dd\vartheta\,\dd\varphi$. The area is

$$
\int_0^{2\pi}\int_0^\pi R^2\sin\vartheta\,\dd\vartheta\,\dd\varphi=4\pi R^2 .
$$

The parametrisation degenerates at the poles, where $\sin\vartheta=0$, but this happens on the boundary of the parameter rectangle and has no effect. For the field $\vec F=(x,y,z)$ the outward normal component is $R$ at each point, so the flux is $R\cdot4\pi R^2=4\pi R^3$.

**A paraboloid cap: area.** Let $S$ be the part of $z=1-x^2-y^2$ with $z\ge0$, over the unit disc. Here $g_x=-2x$ and $g_y=-2y$. In polar coordinates,

$$
\text{area}=\int_0^{2\pi}\int_0^1\sqrt{1+4r^2}\;r\,\dd r\,\dd\theta=\frac{\pi}{6}\left(5\sqrt5-1\right)\approx5.330 .
$$

It exceeds the area $\pi\approx3.142$ of the disc below. It also exceeds the lateral area $\pi\sqrt2\approx4.443$ of the cone with the same base and apex, which lies inside the cap.

**The same cap: flux.** Let $\vec F=(x,y,z)$ and orient $S$ upwards, so the normal vector is $(2x,2y,1)$. On the surface

$$
\vec F\cdot(2x,2y,1)=2r^2+(1-r^2)=1+r^2,\qquad
\int_0^{2\pi}\int_0^1(1+r^2)\,r\,\dd r\,\dd\theta=2\pi\left(\frac12+\frac14\right)=\frac{3\pi}{2}.
$$

The [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md) gives an independent check. Close the cap with the flat disc $z=0$. There the outward normal is $(0,0,-1)$ and $\vec F\cdot\vec n=-z=0$, so the disc adds nothing. The divergence of $\vec F$ is $3$, and the volume under the cap is $\int_0^{2\pi}\int_0^1(1-r^2)\,r\,\dd r\,\dd\theta=\pi/2$. The total flux must then be $3\pi/2$, as found.

## Common mistakes and where it leads

- **Using $\dd u\,\dd v$ as if it were the area.** On the sphere, omitting $R^2\sin\vartheta$ gives $2\pi^2$ for the area, whatever the radius.
- **Not stating the orientation.** "The flux through $S$" has no definite sign until a normal is chosen. On a closed surface made of several faces, each face needs its own outward normal.
- **Covering the surface twice.** Letting $\vartheta$ run up to $2\pi$, with $|\sin\vartheta|$ in the area element, doubles the area of the sphere.
- **Confusing the two integrals.** The integral of a function uses the length $|\vec r_u\times\vec r_v|$; flux uses the vector itself.

Flux is the language of conservation laws, and of Gauss's law for the electric field. The [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md) turns the flux through a closed surface into a triple integral, and [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md) turns the flux of a curl into a line integral along the edge. Both are unified by [differential forms](../../geometry/differential-geometry/differential-forms.md).
