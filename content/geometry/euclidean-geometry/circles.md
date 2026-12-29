---
id: geometry/euclidean-geometry/circles
title: "Circles"
summary: "Chords, tangents and inscribed angles, the power of a point, and the circle's equation."
prerequisites: [geometry/euclidean-geometry/triangles]
tags: [euclidean-geometry, circles, analytic-geometry]
aliases: [circonferenza, angoli alla circonferenza, potenza di un punto]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Circle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Circle"
    license: "CC-BY-SA-4.0"
    note: "Chord and tangent properties, inscribed angle and Thales' theorems, chord and tangent-secant theorems, equation from the Pythagorean theorem."
---
A circle is the set of points at one fixed distance from a centre. That single condition makes it look the same from every direction, and most of its theorems come from one simple observation: join the centre to two points of the circle and you get an isosceles triangle. From there we obtain how chords and tangents behave, why an angle with its vertex on the circle does not change as the vertex slides along an arc, and a number, the power of a point, on which all lines through the point that meet the circle agree.

Let the circle have centre $O$ and radius $r>0$: it consists of the points $P$ of the plane with $OP=r$. The facts about [triangles](triangles.md) used below are the angle sum, the congruence criteria and the Pythagorean theorem.

## Chords and tangents

A **chord** is a segment joining two points $A$, $B$ of the circle. Let $M$ be the foot of the perpendicular from $O$ to the line $AB$, and suppose first that $M\ne O$. The right triangles $OMA$ and $OMB$ have equal hypotenuses $r$ and a common leg $OM$, so by the Pythagorean theorem $MA=MB$. If $M=O$, the chord is a diameter and $MA=MB=r$. In both cases the perpendicular from the centre bisects the chord, and with $d=OM$ the chord has length

$$
AB=2\sqrt{r^2-d^2}.
$$

Equal chords are therefore equally far from the centre, and the longest chords are the diameters, with $d=0$.

The same computation counts the points that a line shares with the circle. A point $X$ of a line at distance $d$ from $O$, with foot $M$, satisfies $OX^2=d^2+MX^2$. So $OX=r$ requires $MX^2=r^2-d^2$: two points if $d<r$, one if $d=r$, none if $d>r$. In the middle case the line is **tangent**. Its single common point is $M$ itself, so **the tangent is perpendicular to the radius drawn to the point of contact**.

From a point $P$ outside the circle there are two tangents. Indeed, a line through $P$ that makes an acute angle $\varphi$ with $PO$ is at distance $OP\sin\varphi$ from $O$, and this equals $r$ for exactly one acute $\varphi$, which can be laid off on either side of $PO$; the perpendicular to $PO$ at $P$ is at distance $OP>r$. Call the points of contact $T$ and $T'$. Triangles $OTP$ and $OT'P$ are right-angled at the contact points, so $PT^2=OP^2-r^2=PT'^2$: the two tangent segments are equal.

## The inscribed angle theorem

**Theorem.** Let $A$, $B$, $P$ be distinct points of the circle. The angle $APB$ is half the central angle that subtends the arc $AB$ not containing $P$.

*Proof.* Draw the diameter $PQ$. If $A\ne Q$, the triangle $OPA$ is isosceles because $OP=OA$, so its angles at $P$ and $A$ are equal, say to $x$. The angle $QOA$ is supplementary to $POA$, and by the angle sum it equals $2x$. Thus angle $QOA$ is twice angle $QPA$, and likewise $QOB$ is twice $QPB$. (If $A=Q$ both angles are zero, and the statement still holds.)

- If $A$ and $B$ are on opposite sides of the line $PQ$, or one of them is $Q$, add the two equalities. The angles at $P$ add up to $APB$, and those at $O$ add up to the central angle of the arc from $A$ to $B$ through $Q$, which is the arc without $P$.
- If they are on the same side, subtract the smaller from the larger. The differences are $APB$ and the central angle of the arc $AB$ without $P$.

In both cases the factor two is preserved. $\blacksquare$

The central angle here can exceed $180^\circ$, which happens when $P$ is on the shorter arc. Three corollaries follow.

- **Same arc, same angle.** All points $P$ on the same arc between $A$ and $B$ see the chord $AB$ under the same angle. Points on the two different arcs see it under supplementary angles, because the two central angles add up to $360^\circ$.
- **Thales' theorem.** If $AB$ is a diameter, the angle $APB$ is right.
- **Diameter in the law of sines.** If a triangle $ABC$ is inscribed in the circle, then $BC=2r\sin\alpha$. Indeed, if $BC$ is not a diameter, let $BD$ be the diameter through $B$. The angle $BCD$ is right, and the angle at $D$ is $\alpha$ or $180^\circ-\alpha$, with the same sine; so $BC=BD\sin\alpha$. If $BC$ is a diameter, $\alpha=90^\circ$ and the formula is immediate.

![Left: two points on the same arc see the chord $AB$ under the same angle, half of the central angle $100^\circ$. Right: the circle of the worked example, with a tangent of length 5 and a horizontal secant from $P=(9,2)$; the product of the secant's two distances is 25.](../../../figures/geometry/euclidean-geometry/inscribed-angle-and-power.svg)

## The power of a point

The **power** of a point $P$ with respect to the circle is the number $OP^2-r^2$. It is positive outside, zero on the circle and negative inside.

**Theorem.** If a line through $P$ meets the circle at $X$ and $Y$ (with $X=Y$ for a tangent), then $PX\cdot PY=|OP^2-r^2|$.

*Proof.* Let $\vec w$ be the vector from $O$ to $P$ and $\vers{u}$ a unit vector along the line. The point at signed distance $t$ from $P$ lies on the circle when $|\vec w+t\vers{u}|^2=r^2$, that is

$$
t^2+2(\vec w\cdot\vers{u})\,t+\left(|\vec w|^2-r^2\right)=0.
$$

The product of the two roots of a monic quadratic is its constant term, so $t_1t_2=OP^2-r^2$, and the direction $\vers{u}$ has dropped out. Taking absolute values gives the claim. $\blacksquare$

Outside the circle the roots have the same sign, since both points are on the same side of $P$; inside they have opposite signs. For a tangent $t_1=t_2$, and we recover $PT^2=OP^2-r^2$. For two chords crossing at an interior point, the theorem says that the products of their parts are equal.

## The equation

In Cartesian coordinates, with $O=(p,q)$, the Pythagorean theorem turns $OP=r$ into

$$
(x-p)^2+(y-q)^2=r^2.
$$

Expanded, this has the form $x^2+y^2+Dx+Ey+F=0$ with $D=-2p$ and $E=-2q$. Conversely, completing the squares in such an equation gives

$$
\left(x+\tfrac D2\right)^2+\left(y+\tfrac E2\right)^2=\frac{D^2+E^2-4F}{4}.
$$

It is a circle when the right-hand side is positive, a single point when it is zero, and has no real solutions when it is negative. With the coefficients of $x^2$ and $y^2$ equal to one, substituting any point into the left side of the expanded equation gives its power.

The tangent at a point $(x_0,y_0)$ of the circle passes through that point and is perpendicular to the radius. Its equation is $(x_0-p)(x-p)+(y_0-q)(y-q)=r^2$: setting $(x,y)=(x_0,y_0)$ satisfies it, and its normal vector is the radius.

## Worked example

Take $x^2+y^2-4x-2y-20=0$. Completing squares, $(x-2)^2+(y-1)^2=25$, so the centre is $(2,1)$ and the radius $5$. The point $P=(9,2)$ has power $81+4-36-4-20=25$, which agrees with $OP^2-r^2=50-25$. Tangents from $P$ therefore have length $5$.

Check with the horizontal line $y=2$. It gives $x^2-4x-20=0$, so $x=2\pm\sqrt{24}$, and the distances from $x=9$ are $7\mp\sqrt{24}$, about $2.10$ and $11.90$. Their product is $49-24=25$.

The contact points are $(5,5)$ and $(6,-2)$. The first is on the circle, since $3^2+4^2=25$. Its tangent is $3(x-2)+4(y-1)=25$, or $3x+4y=35$, and $P$ satisfies it: $27+8=35$. The second gives $4x-3y=30$, and $36-6=30$.

An interior point also works. The power of $(3,1)$ is $1-25=-24$, and the horizontal diameter through it runs from $(-3,1)$ to $(7,1)$, with parts $6$ and $4$.

## Common mistakes

- **Choosing the wrong arc.** The central angle to halve belongs to the arc opposite to $P$. In the figure, a point on the short arc would see $AB$ under $130^\circ$, not $50^\circ$.
- **Measuring the secant from the wrong point.** The product is $PX\cdot PY$, both from $P$, and not $PX\cdot XY$.
- **Reading signs off the equation.** The centre of $(x-2)^2+(y+3)^2=4$ is $(2,-3)$ and the radius is $2$.
- **Calling every such equation a circle.** $x^2+y^2+2x+2=0$ means $(x+1)^2+y^2=-1$, which no real point satisfies.

## Where it leads

A circle is the section of a cone by a plane perpendicular to its axis; tilting the plane gives the other [conic sections](conic-sections.md). On a sphere the great circles take over the role of lines, as in [spherical geometry](spherical-geometry.md). The vector calculation used for the power is a first use of the [dot product](../vector-algebra/dot-product.md) in geometry.
