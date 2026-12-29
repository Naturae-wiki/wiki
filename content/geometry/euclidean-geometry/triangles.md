---
id: geometry/euclidean-geometry/triangles
title: "Triangles"
summary: "Congruence, similarity, the Pythagorean theorem and the laws of sines and cosines."
prerequisites: [calculus/functions-and-numbers/trigonometric-functions]
tags: [euclidean-geometry, triangles, trigonometry]
aliases: [triangoli, teorema di Pitagora, teorema di Carnot]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Active Prelude to Calculus"
    author: "Matthew Boelkins"
    url: "https://github.com/active-calculus/prep"
    license: "CC-BY-SA-4.0"
    note: "Section on right triangles (sec-trig-right): angle sum, congruence criteria SSS, SAS, ASA, AAS, similarity by a scale factor, Pythagorean theorem."
  - title: "Triangle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Triangle"
    license: "CC-BY-SA-4.0"
    note: "Congruence criteria SAS, ASA, SSS, AAS, similarity by equal angles, angle sum, area as half base times altitude."
---
A triangle is rigid. Join three rods at their ends and the shape cannot flex, while four rods joined in the same way can lean over. So a few measurements fix a triangle completely, and everything else about it can be computed. This page says which measurements are enough (congruence), what survives when the triangle is enlarged (similarity), and how to calculate the missing parts (the Pythagorean theorem and the laws of cosines and sines).

Throughout, triangle $ABC$ lies in the Euclidean plane and its vertices are not on one line. The side opposite $A$ has length $a$, and likewise $b$ and $c$; the angles at $A$, $B$, $C$ are $\alpha$, $\beta$, $\gamma$, each strictly between $0$ and $\pi$. Sines and cosines are those of the [trigonometric functions](../../calculus/functions-and-numbers/trigonometric-functions.md).

## Congruence and the angle sum

Two triangles are **congruent** if their vertices can be paired so that corresponding sides and corresponding angles are all equal. It is enough to check three well-chosen quantities:

- **SAS**: two sides and the angle between them;
- **ASA** or **AAS**: two angles and one corresponding side;
- **SSS**: all three sides.

We take SAS as an axiom, as many modern treatments do. SSS will follow from the law of cosines below, and ASA from the law of sines.

The angles satisfy $\alpha+\beta+\gamma=\pi$. To prove it, draw through $C$ the line parallel to $AB$. The angles it makes with $CA$ and $CB$, on the outer sides of the triangle, are alternate to $\alpha$ and $\beta$, hence equal to them. Together with $\gamma$ they fill a straight angle at $C$. The proof uses Euclid's parallel axiom, and the result fails without it: in [spherical geometry](spherical-geometry.md) a triangle can have three right angles.

## Similarity

Two triangles are **similar** if corresponding angles are equal and corresponding sides are in one common ratio $k$, the scale factor. Equal angles already force the common ratio, and this is the key fact.

**Theorem (AA).** If two angles of one triangle equal two angles of another, the triangles are similar.

*Proof.* The third angles agree by the angle sum. Call $ABC$ the triangle whose side $AB$ is at least as long as the corresponding side of the other. Copy the other onto it so that they share the angle at $A$: its remaining vertices fall at $D$ on the segment $AB$ and at $E$ on the ray $AC$. If $D=B$, the equal angles at $B$ put $DE$ along $BC$, so $E=C$, the triangles are congruent and $k=1$. Otherwise, since the angles at $D$ and $B$ are equal, $DE$ is parallel to $BC$, and $E$ lies between $A$ and $C$. The triangles $DEB$ and $DEC$ have the same base $DE$ and the same height, the distance between the parallels, so they have equal areas $S$. Let $T$ be the area of $ADE$. Triangles $ADE$ and $DEB$ have the same height from $E$, so $T/S=AD/DB$; in the same way, with height from $D$, $T/S=AE/EC$. Hence $AD/DB=AE/EC$, which gives

$$
\frac{AD}{AB}=\frac{AE}{AC}.
$$

For the third side, draw through $E$ the parallel to $AB$, meeting $BC$ at $F$. Then $DEFB$ is a parallelogram and $BF=DE$. Applying what was just proved at the vertex $C$, $CE/CA=CF/CB$; subtracting both sides from $1$ gives $AE/AC=BF/BC=DE/BC$. All three ratios agree. $\blacksquare$

Lengths scale by $k$, and areas by $k^2$, since base and height both scale.

## The Pythagorean theorem

**Theorem.** If $\gamma=\pi/2$, then $a^2+b^2=c^2$.

*Proof.* Drop the altitude from $C$ to the hypotenuse. The angles at $A$ and $B$ are acute, so its foot $H$ lies between them. Triangles $CBH$ and $ABC$ share the angle at $B$ and each has a right angle, so they are similar, and $BH/a=a/c$. Triangles $ACH$ and $ABC$ share the angle at $A$, so $AH/b=b/c$. Therefore

$$
a^2=c\cdot BH,\qquad b^2=c\cdot AH,\qquad a^2+b^2=c\,(BH+AH)=c^2.\qquad\blacksquare
$$

![Left: the altitude from the right angle cuts the 3-4-5 triangle into two triangles similar to it, with hypotenuse parts $a^2/c=1.8$ and $b^2/c=3.2$. Right: with $\alpha=30^\circ$, $b=10$ and $a=6$, the side $a$ reaches the base line at two points, so two triangles fit the data.](../../../figures/geometry/euclidean-geometry/altitude-and-ambiguous-case.svg)

## Laws of cosines and sines

**Law of cosines.** In every triangle $c^2=a^2+b^2-2ab\cos\gamma$.

*Proof.* Put $C$ at the origin, $B=(a,0)$ and $A=(b\cos\gamma,\,b\sin\gamma)$. By the Pythagorean theorem the squared distance between $A$ and $B$ is

$$
c^2=(b\cos\gamma-a)^2+b^2\sin^2\gamma=b^2(\cos^2\gamma+\sin^2\gamma)-2ab\cos\gamma+a^2,
$$

and the bracket equals $1$. $\blacksquare$

Three consequences follow. For $\gamma=\pi/2$ the formula returns the Pythagorean theorem, and conversely, if $a^2+b^2=c^2$, then $\cos\gamma=0$ and the angle is right. Since $\cos\gamma>-1$, we get $c^2<(a+b)^2$, which is the triangle inequality $c<a+b$. Finally, the three sides determine $\cos\gamma$, hence $\gamma$, because the cosine is strictly decreasing on $[0,\pi]$; with SAS this proves SSS.

**Law of sines.** In every triangle, with area $S$,

$$
\frac{a}{\sin\alpha}=\frac{b}{\sin\beta}=\frac{c}{\sin\gamma}=\frac{abc}{2S}.
$$

*Proof.* In the coordinates above the base $CB$ has length $a$ and the height is $b\sin\gamma$, so $S=\tfrac12ab\sin\gamma$. Dividing $abc$ by $2S=ab\sin\gamma$ gives $c/\sin\gamma$. Placing $A$ or $B$ at the origin instead gives the other two equalities. $\blacksquare$

The common value is the diameter of the circumscribed circle, as the page on [circles](circles.md) shows. Two angles give the third, and one side then gives the other two sides, which proves ASA and AAS.

## Worked example

Let $a=5$, $b=8$ and $\gamma=60^\circ$. Then

$$
c^2=25+64-2\cdot5\cdot8\cdot\tfrac12=49,\qquad c=7.
$$

The same law, rearranged, gives the other angles:

$$
\cos\alpha=\frac{64+49-25}{2\cdot8\cdot7}=\frac{11}{14},\qquad \cos\beta=\frac{25+49-64}{2\cdot5\cdot7}=\frac17,
$$

so $\alpha\approx38.21^\circ$ and $\beta\approx81.79^\circ$. As a check, the three angles add up to $180^\circ$. The law of sines gives $5/\sin\alpha\approx8.083$ and $7/\sin60^\circ\approx8.083$, in agreement. The area is $\tfrac12\cdot5\cdot8\cdot\sin60^\circ=10\sqrt3\approx17.32$.

**Two sides and an angle not between them** may leave a choice. Take $\alpha=30^\circ$, $b=10$, $a=6$. The law of sines gives $\sin\beta=10\cdot0.5/6\approx0.833$, so $\beta\approx56.44^\circ$ or $\beta\approx123.56^\circ$. Both leave room for a positive third angle, and the two triangles have $c\approx11.98$ and $c\approx5.34$. They are the two drawn in the figure. There is therefore no SSA criterion in general. It does hold when the given angle is right: the Pythagorean theorem then supplies the third side.

## Common mistakes

- **Trusting the arcsine.** An angle and its supplement have the same sine, so the law of sines alone does not tell an acute angle from an obtuse one. The law of cosines does, since the cosine changes sign at $90^\circ$.
- **Using $a^2+b^2=c^2$ without a right angle.** In the example $25+64=89$, not $49$. The sign of $a^2+b^2-c^2$ says whether $\gamma$ is acute, right or obtuse.
- **Counting AAA as congruence.** Three equal angles give similarity; the size stays free.
- **Scaling areas like lengths.** Doubling the sides multiplies the area by four.

## Where it leads

The law of cosines, written with vectors, is the component formula of the [dot product](../vector-algebra/dot-product.md). The motions that carry a triangle onto a congruent one are the [isometries](isometries-and-affine-transformations.md) of the plane. In [hyperbolic geometry](hyperbolic-geometry.md), where the parallel axiom fails, the angle sum drops below two right angles and similar triangles are congruent.
