---
id: geometry/euclidean-geometry/spherical-geometry
title: "Spherical geometry"
summary: "Great circles as straight lines, triangles whose angles exceed two right angles, and distances on the globe."
prerequisites: [geometry/euclidean-geometry/triangles, geometry/vector-algebra/dot-product]
tags: [sphere, great-circles, spherical-triangles]
aliases: [geometria sferica, trigonometria sferica, eccesso sferico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Spherical trigonometry"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Spherical_trigonometry"
    license: "CC-BY-SA-4.0"
    note: "Conventions on sides and angles, cosine and sine rules, polar triangle, Girard's theorem on area and excess."
  - title: "Guide to Cultivating Complex Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ca"
    license: "CC-BY-SA-4.0"
    note: "Appendix on metric spaces, example of the great circle distance as an arccosine of the dot product."
---
An aircraft taking the shortest way from Rome to New York sets off towards the north-west, although New York lies slightly south of Rome. On a flat map the route looks like a detour; on a globe, a string pulled tight between the two cities follows it. The surface of a sphere has its own geometry, in which the role of straight lines is played by the shortest paths that stay on the surface.

Much of plane geometry survives in this world, but not all of it. There are no parallel lines, the angles of a triangle add up to more than two right angles, and the surplus tells the area. All of it can be derived with the [dot product](../vector-algebra/dot-product.md) and some care.

## Great circles and distance

Take the sphere of radius $R$ centred at the origin, and describe its points as $R\,\mathbf u$ with $\mathbf u$ a unit vector. A **great circle** is the intersection of the sphere with a plane through the centre. The equator and the meridians are great circles; the other parallels of latitude are not, because their planes miss the centre.

Two points $R\,\mathbf u$ and $R\,\mathbf v$ that are neither equal nor opposite lie on exactly one great circle, cut by the plane that $\mathbf u$ and $\mathbf v$ span. The shorter arc between them subtends the angle between the two vectors, so its length is

$$
d=R\,\arccos(\mathbf u\cdot\mathbf v).
$$

**This arc is the shortest path.** Choose axes so that the first point is the north pole, and let $\theta$ be the angle from the pole and $\varphi$ the longitude. A smooth path $\theta(t),\varphi(t)$, with $0\le t\le1$, from the pole to a point with $\theta=\theta_1\le\pi$, followed from the last time it leaves the pole, has length at least

$$
R\int_0^1\sqrt{\dot\theta^2+\sin^2\theta\,\dot\varphi^2}\,\dd t\;\ge\;R\int_0^1|\dot\theta|\,\dd t\;\ge\;R\,\theta_1 .
$$

The value $R\theta_1$ is reached by moving along the meridian, an arc of a great circle. $\square$

Two different planes through the centre meet in a line, which cuts the sphere in two opposite points. So **any two great circles meet**, twice: on the sphere there are no parallel lines.

## Spherical triangles

A **spherical triangle** has three vertices $A,B,C$, not on one great circle, joined by arcs of great circles shorter than half a circumference. Its **sides** $a,b,c$, opposite to $A,B,C$, are measured as angles at the centre of the sphere; the lengths are $Ra,Rb,Rc$. Its **angles** $\alpha,\beta,\gamma$ are those between the tangent directions of the arcs at each vertex. Sides and angles all lie between $0$ and $\pi$.

**Law of cosines.** In every spherical triangle

$$
\cos a=\cos b\cos c+\sin b\sin c\cos\alpha .
$$

*Proof.* Let $\mathbf u$ be the unit vector of $A$, and let $\mathbf p,\mathbf q$ be the unit vectors tangent at $A$ to the arcs towards $B$ and $C$. They are orthogonal to $\mathbf u$, and $\mathbf p\cdot\mathbf q=\cos\alpha$. Walking an angle $c$ from $A$ towards $B$, and an angle $b$ towards $C$, we arrive at

$$
\mathbf v=\cos c\,\mathbf u+\sin c\,\mathbf p,\qquad \mathbf w=\cos b\,\mathbf u+\sin b\,\mathbf q .
$$

The angle between $\mathbf v$ and $\mathbf w$ is $a$. In $\mathbf v\cdot\mathbf w$ the mixed terms vanish, since $\mathbf u\cdot\mathbf p=\mathbf u\cdot\mathbf q=0$, and what remains is the formula. $\square$

**Small triangles are nearly flat.** Insert $\cos x\approx1-x^2/2$ and $\sin x\approx x$ and keep terms up to second order: $1-\frac{a^2}2=1-\frac{b^2}2-\frac{c^2}2+bc\cos\alpha$. This is $a^2=b^2+c^2-2bc\cos\alpha$, the law of cosines of plane [triangles](triangles.md).

## Angles and area: Girard's theorem

**Theorem.** A spherical triangle with angles $\alpha,\beta,\gamma$ on a sphere of radius $R$ has area

$$
T=R^2(\alpha+\beta+\gamma-\pi).
$$

*Proof.* Two great circles crossing at angle $\alpha$ divide the sphere into four **lunes**, regions shaped like orange segments. A lune of angle $\alpha$ occupies the fraction $\alpha/2\pi$ of the sphere, hence its area is $\frac{\alpha}{2\pi}\,4\pi R^2=2\alpha R^2$. The lune that contains the triangle at the vertex $A$ and the opposite lune, its image under $\mathbf u\mapsto-\mathbf u$, have together area $4\alpha R^2$.

Draw the three great circles that carry the sides. They cut the sphere into eight triangles: $ABC$, its opposite $A'B'C'$ and six more. The first two each lie in one lune of all three pairs. For the others, describe each region by which side of the three great circles it is on, compared with $ABC$. The pair of lunes at $A$ consists of the regions where the answers for the circles $AB$ and $AC$ agree, both "same" or both "opposite", and similarly at $B$ and $C$. Three answers of two kinds either all agree, which happens for $ABC$ and $A'B'C'$, or exactly one pair among them agrees. So the three pairs of lunes cover $ABC$ and $A'B'C'$ three times and the rest of the sphere once (boundary arcs have no area).

Opposite triangles have equal area $T$. Adding up,

$$
4\alpha R^2+4\beta R^2+4\gamma R^2=4\pi R^2+2\cdot2T,
$$

because the two triangles are counted two extra times each. Solving for $T$ gives the claim. $\square$

Since $T>0$, the sum of the angles exceeds $\pi$. The surplus $E=\alpha+\beta+\gamma-\pi=T/R^2$ is the **spherical excess**.

![The triangle with one vertex at the pole and two on the equator, a quarter turn apart: three right angles, and one eighth of the sphere.](../../../figures/geometry/euclidean-geometry/spherical-triangle-octant.svg)

## Worked examples

**Three right angles.** The north pole and two points of the equator at longitudes $0^\circ$ and $90^\circ$ form a triangle with three right angles. The excess is $3\cdot\frac\pi2-\pi=\frac\pi2$, so $T=\frac\pi2R^2$. Check: eight copies cover the sphere, and $8\cdot\frac\pi2R^2=4\pi R^2$.

**Rome to New York.** Rome is at latitude $41.9^\circ$ N, longitude $12.5^\circ$ E; New York at $40.7^\circ$ N, $74.0^\circ$ W. Use the triangle with the pole: two sides are $90^\circ$ minus the latitudes, and the angle between them is the difference of longitude $86.5^\circ$. The law of cosines becomes

$$
\cos d=\sin41.9^\circ\sin40.7^\circ+\cos41.9^\circ\cos40.7^\circ\cos86.5^\circ\approx0.470,
$$

so $d\approx61.97^\circ=1.0816$ rad. With $R=6371$ km the distance is about $6890$ km. The great circle reaches a latitude of about $50.4^\circ$ on the way, well north of both cities.

**How flat is a region of the Earth?** A triangle of area $10\,000\ \mathrm{km}^2$ has excess $10^4/6371^2\approx2.46\times10^{-4}$ rad, about $51$ seconds of arc. Small, but within reach of careful surveying.

## Common mistakes and where this leads

- **Following the parallel of latitude.** Between two points at latitude $40^\circ$ whose longitudes differ by $90^\circ$, the parallel is about $7666$ km long and the great circle about $7294$ km.
- **Mixing degrees and radians.** In Girard's formula the angles must be in radians. The sides, too, are angles: divide lengths by $R$ first.
- **Looking for similar triangles.** On a given sphere the angles fix the area, and in fact the whole triangle: two triangles with the same three angles are congruent. (We quote the reason without proof: a second law of cosines, $\cos\alpha=-\cos\beta\cos\gamma+\sin\beta\sin\gamma\cos a$, gives the sides from the angles.) A bigger copy with the same angles needs a bigger sphere.
- **Applying the plane theorem of Pythagoras.** For $\alpha=\frac\pi2$ the correct relation is $\cos a=\cos b\cos c$. With $b=c=60^\circ$ it gives $\cos a=\frac14$, so $a\approx75.5^\circ$, where the plane formula would give about $84.9^\circ$.

No flat map can keep all distances: flat triangles have no excess. The general reason is the [Gaussian curvature](../curves-and-surfaces/gaussian-curvature.md), equal to $1/R^2$ on the sphere, and Girard's theorem is a special case of the [Gauss–Bonnet theorem](../curves-and-surfaces/gauss-bonnet-theorem.md). Shortest paths on other surfaces are treated in [geodesics on surfaces](../curves-and-surfaces/geodesics-on-surfaces.md). The opposite world, with angle sums below $\pi$, is [hyperbolic geometry](hyperbolic-geometry.md).
