---
id: geometry/euclidean-geometry/conic-sections
title: "Conic sections"
summary: "Ellipse, parabola and hyperbola as slices of a cone, by foci and by equation."
prerequisites: [geometry/euclidean-geometry/circles]
tags: [euclidean-geometry, conics, analytic-geometry]
aliases: [coniche, sezioni coniche, "ellisse, parabola e iperbole"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Conic section"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Conic_section"
    license: "CC-BY-SA-4.0"
    note: "Plane sections and degenerate cases, focus-directrix definition, sum and difference of focal distances, Dandelin spheres, standard parameters, discriminant."
---
Shine a torch at a wall. Held square to the wall it lights up a [circle](circles.md); tilted a little, an oval; tilted more, the far end of the oval runs away and the bright region opens up. The beam is a cone, the wall is a plane, and the edge of the light is a **conic section**. There are three kinds, ellipse, parabola and hyperbola, according to how steeply the plane cuts the cone.

The same curves have two other descriptions that make no mention of a cone: by distances to special points called foci, and by equations of second degree. This page derives the equations from the foci, then shows that slicing a cone gives equations of the same three forms.

## Definition by foci

Fix two points $F_1$, $F_2$ of a plane at distance $2c$, and a length $a>0$.

- **Ellipse**, for $0\le c<a$: the points $P$ with $PF_1+PF_2=2a$.
- **Hyperbola**, for $0<a<c$: the points $P$ with $|PF_1-PF_2|=2a$.
- **Parabola**: the points equally distant from one point $F$ and from a line not through $F$, the directrix.

Put the foci at $(-c,0)$ and $(c,0)$, and write $d_1$, $d_2$ for the distances of $P=(x,y)$ from them. For the ellipse, square $d_1=2a-d_2$. Since $d_1^2-d_2^2=4cx$, this gives $4cx=4a^2-4a\,d_2$, so

$$
d_2=a-ex,\qquad e=\frac ca .
$$

Squaring again, $x^2-2cx+c^2+y^2=a^2-2cx+e^2x^2$. The terms in $cx$ cancel, and with $b^2=a^2-c^2$ we get $b^2x^2/a^2+y^2=b^2$, that is

$$
\frac{x^2}{a^2}+\frac{y^2}{b^2}=1 .
$$

Conversely, let $P$ satisfy this equation. Then $|x|\le a$, and reading the last algebra backwards, $d_2^2=(a-ex)^2$; by symmetry $d_1^2=(a+ex)^2$. Because $e<1$, both brackets are positive, so $d_1+d_2=2a$.

For the hyperbola, $d_1=d_2\pm2a$ leads in the same way to $\pm d_2=ex-a$, and the square is the same equation as before. Now $a^2-c^2$ is negative; with $b^2=c^2-a^2$,

$$
\frac{x^2}{a^2}-\frac{y^2}{b^2}=1 .
$$

Conversely, on this curve $|x|\ge a$ and $e>1$. For $x\ge a$ we have $d_1=ex+a$ and $d_2=ex-a$, with difference $2a$; for $x\le-a$ the roles are exchanged. The curve has two branches, and far away it approaches the lines $y=\pm bx/a$.

For the parabola take $F=(p,0)$ with $p>0$ and directrix $x=-p$. Equality of the squared distances, $(x-p)^2+y^2=(x+p)^2$, is equivalent to $y^2=4px$.

## Eccentricity

The number $e=c/a$ is the **eccentricity**. When $c>0$, the formula $d_2=|a-ex|$ can be written $d_2=e\,|a/e-x|$: the distance from the focus is $e$ times the distance from the line $x=a/e$, the **directrix**. So one rule covers all three curves, with $e<1$ for an ellipse, $e=1$ for a parabola and $e>1$ for a hyperbola. A circle has $e=0$: its foci coincide with the centre and it has no directrix.

Put the focus at the origin and the directrix at $x=D$, with $D>0$. For points on the focus side of the directrix, polar coordinates turn the rule into $\rho=e(D-\rho\cos\theta)$, so

$$
\rho=\frac{\ell}{1+e\cos\theta},\qquad \ell=eD .
$$

This is the form in which conics appear as the [orbits](../../mechanics/gravitation-and-central-forces/orbit-equation.md) of an inverse-square force, with the attracting body at a focus.

![Left: the cone and plane of the worked example seen edge-on, with the two spheres that touch the cone and touch the plane at the foci. Right: conics with the same focus (dot) and the same $\ell$, for $e=0.5$, $1$ and $2$; only one branch of the hyperbola is drawn.](../../../figures/geometry/euclidean-geometry/dandelin-spheres-and-eccentricity.svg)

## Slices of a cone

Take the double cone $z^2=k^2(x^2+y^2)$, with $k=\tan\varphi$, where $\varphi$ is the angle between its generating lines and the horizontal. Any plane that is not vertical can be written, after turning the axes about the axis of the cone, as $z=mx+h$. Cut the cone with it, where $m=\tan\theta\ge0$ is the slope and $h\ne0$, so that the plane misses the apex. Substituting,

$$
(k^2-m^2)\,x^2-2mh\,x+k^2y^2=h^2 .
$$

In the plane itself, true lengths along the slope are $u=x\sqrt{1+m^2}$, and $y$ is already a true length.

- If $m=k$, then $k^2y^2=2mhx+h^2$, a parabola.
- If $m\ne k$, put $x_0=mh/(k^2-m^2)$ and complete the square:

$$
(k^2-m^2)(x-x_0)^2+k^2y^2=\frac{h^2k^2}{k^2-m^2}.
$$

For $m<k$ all coefficients are positive and this is an ellipse. For $m>k$ the right side and the first coefficient are negative, and it is a hyperbola. Vertical planes, $x=h$ with $h\neq0$, give $z^2-k^2y^2=k^2h^2$, again a hyperbola.

In the coordinate $u$, the coefficient of the square is $(k^2-m^2)/(1+m^2)$. For the ellipse $e^2=1-b^2/a^2$, and for the hyperbola $e^2=1+b^2/a^2$; both become

$$
e^2=1-\frac{k^2-m^2}{k^2(1+m^2)}=\frac{m^2(1+k^2)}{k^2(1+m^2)}=\frac{\sin^2\theta}{\sin^2\varphi}.
$$

So $e=\sin\theta/\sin\varphi$: a horizontal plane gives $e=0$, a plane exactly as steep as the generators gives $e=1$. Such a plane is parallel to just one generator, while the steeper planes, which give hyperbolas, are parallel to two. If $h=0$ the section degenerates into a point, a line or two crossing lines.

## Where the foci come from

The algebra does not explain why foci appear. Two spheres, named after Dandelin, do. In the elliptic case, look at the cone from the side, along the plane: the picture is a triangle formed by the two edges of the cone and the trace of the plane. Its inscribed circle, and the circle touching the trace from the other side and the prolonged edges, have centres on the axis. Rotated about the axis, they give two spheres, each touching the cone along a horizontal circle and touching the plane at one point, $F_1$ or $F_2$.

Let $P$ be a point of the section, and let the generator through $P$ touch the spheres at $Q_1$ and $Q_2$. Tangent segments from one point to one sphere are equal, because $PT^2=OP^2-r^2$ as for a circle. Hence $PF_1=PQ_1$ and $PF_2=PQ_2$. As $P$ lies between the two horizontal circles, $PF_1+PF_2=Q_1Q_2$, which is the same length for every generator. So the section lies on an ellipse with foci $F_1$ and $F_2$; being itself a closed curve of that kind, it is the whole of it, and the touching points are the foci.

## Worked example

Take $k=1$, so $\varphi=45^\circ$, and the plane $z=\tfrac12x+3$. Then $\tfrac34x^2-3x+y^2=9$, or $\tfrac34(x-2)^2+y^2=12$. The extreme points have $x=-2$ and $x=6$, at heights $2$ and $6$, so

$$
2a=\sqrt{8^2+4^2}=4\sqrt5,\qquad a^2=20,\quad b^2=12,\quad c^2=8 .
$$

Hence $e=\sqrt{8/20}\approx0.632$. As a check, $\sin\theta=1/\sqrt5$ and $\sin\varphi=1/\sqrt2$ give $e=\sqrt{2/5}\approx0.632$. Seen from above, the curve has half-widths $4$ and $\sqrt{12}\approx3.46$, not $\sqrt{20}$ and $\sqrt{12}$: the shadow of the ellipse is a different ellipse.

## Common mistakes and where it leads

- **Mixing the two relations.** $c^2=a^2-b^2$ holds for the ellipse and $c^2=a^2+b^2$ for the hyperbola.
- **Confusing the centre of the ellipse with the axis of the cone.** In the example the axis meets the plane at $x=0$, while the centre is at $x=2$.
- **Expecting every quadratic equation to be a genuine conic.** For $Ax^2+Bxy+Cy^2+\dots=0$ the sign of $B^2-4AC$ gives the type: negative for an ellipse, zero for a parabola, positive for a hyperbola. This applies to non-degenerate curves; $x^2+y^2=-1$ is empty and $x^2-y^2=0$ is a pair of lines. We state this without proof; it rests on rotating the axes to diagonalise a [quadratic form](../../algebra/linear-algebra/quadratic-forms.md).

In [projective geometry](projective-geometry.md) the three types become one curve, distinguished by how it meets the line at infinity.
