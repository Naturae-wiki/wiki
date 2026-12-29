---
id: geometry/euclidean-geometry/lines-and-planes-in-space
title: "Lines and planes in space"
summary: "Equations of lines and planes, their intersections, angles and distances."
prerequisites: [geometry/vector-algebra/dot-product, geometry/vector-algebra/cross-product]
tags: [euclidean-geometry, analytic-geometry, vectors]
aliases: [rette e piani nello spazio, geometria analitica dello spazio, rette sghembe]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Euclidean planes in three-dimensional space"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Euclidean_planes_in_three-dimensional_space"
    license: "CC-BY-SA-4.0"
    note: "Point-normal and general equation of a plane, normal by cross product, relative positions of lines and planes, distance as perpendicular distance. Angles and skew lines are derived on the page."
---
A line in space is fixed by a point and a direction to travel in. A plane is easier to fix the other way round: by a point and the one direction that is perpendicular to it, its normal. Once lines are described by directions and planes by normals, almost every question about them, where they meet, at what angle, how far apart they are, becomes a short calculation with the [dot product](../vector-algebra/dot-product.md) and the [cross product](../vector-algebra/cross-product.md).

The rule of thumb is that the dot product measures along a direction and tests perpendicularity, while the cross product produces a perpendicular direction. We use Cartesian coordinates, and identify a point $P$ with its position vector $\vec p=(x,y,z)$.

## Equations of lines and planes

The **line** through the point $\vec a$ with direction $\vec u\ne\vec 0$ is the set of points

$$
\vec p=\vec a+t\,\vec u,\qquad t\in\mathbb R .
$$

The parameter $t$ is a coordinate on the line. The description is not unique: any other point of the line can replace $\vec a$, and any nonzero multiple of $\vec u$ can replace $\vec u$.

The **plane** through $\vec a$ with normal $\vec n=(n_1,n_2,n_3)\ne\vec0$ is the set of points $\vec p$ for which $\vec p-\vec a$ is perpendicular to $\vec n$:

$$
\vec n\cdot(\vec p-\vec a)=0,\qquad\text{or}\qquad n_1x+n_2y+n_3z=d,\quad d=\vec n\cdot\vec a .
$$

Conversely, every equation $n_1x+n_2y+n_3z=d$ with coefficients not all zero describes a plane. The point $\vec a=d\,\vec n/|\vec n|^2$ satisfies it, and subtracting $\vec n\cdot\vec a=d$ gives back the first form. So the normal can be read off the coefficients.

Three points $A$, $B$, $C$ not on one line determine a plane. The vectors $\vec b-\vec a$ and $\vec c-\vec a$ are not parallel, so $\vec n=(\vec b-\vec a)\times(\vec c-\vec a)$ is nonzero and perpendicular to both, and the plane through $A$ with this normal contains all three points. It is the only one, because a normal to any plane containing them must be perpendicular to both vectors, hence parallel to $\vec n$.

## Intersections

**Line and plane.** Substitute $\vec p=\vec a+t\vec u$ into $\vec n\cdot\vec p=d$ to get $t\,(\vec n\cdot\vec u)=d-\vec n\cdot\vec a$. If $\vec n\cdot\vec u\ne0$ there is one common point, at

$$
t=\frac{d-\vec n\cdot\vec a}{\vec n\cdot\vec u}.
$$

If $\vec n\cdot\vec u=0$, the direction is parallel to the plane. Then the line lies in the plane when $\vec n\cdot\vec a=d$, and has no point in common with it otherwise.

**Two planes** $\vec n\cdot\vec p=d$ and $\vec m\cdot\vec p=f$. If $\vec n\times\vec m=\vec0$ the normals are parallel, and the planes coincide or are disjoint. If $\vec n\times\vec m\ne\vec0$, they meet in a line with direction $\vec n\times\vec m$. To see this, look for a common point of the form $\vec a=\lambda\vec n+\mu\vec m$. The two conditions are linear equations for $\lambda$, $\mu$ with determinant

$$
|\vec n|^2|\vec m|^2-(\vec n\cdot\vec m)^2=|\vec n\times\vec m|^2>0,
$$

so there is exactly one such point. Another point $\vec p$ is common to both planes when $\vec p-\vec a$ is perpendicular to $\vec n$ and to $\vec m$, which means parallel to $\vec n\times\vec m$.

**Two lines** with directions $\vec u$, $\vec v$ are parallel or equal when $\vec u\times\vec v=\vec0$. Otherwise they either meet in one point or are **skew**: not parallel and without common points. Skew lines do not exist in a plane; they are the new feature of space.

## Angles

The angle between two lines, or between two planes, is taken between $0$ and $90^\circ$, which explains the absolute values:

$$
\cos\angle(\text{lines})=\frac{|\vec u\cdot\vec v|}{|\vec u||\vec v|},\qquad
\cos\angle(\text{planes})=\frac{|\vec n\cdot\vec m|}{|\vec n||\vec m|}.
$$

The formula for planes works because, seen along their common line, each plane is a line and its normal is that line turned by $90^\circ$; turning both leaves the angle unchanged. For parallel planes the formula gives $0$, as it should. For skew lines, the angle is that between their directions.

For a line and a plane the natural angle is measured from the plane, while the dot product with $\vec n$ measures it from the normal. The two are complementary, so a sine appears:

$$
\sin\angle(\text{line, plane})=\frac{|\vec n\cdot\vec u|}{|\vec n||\vec u|}.
$$

## Distances

**Point to plane.** Let $Q$ have position $\vec q$, and let $\vec p$ be any point of the plane $\vec n\cdot\vec p=d$. Then $\vec n\cdot(\vec q-\vec p)=\vec n\cdot\vec q-d$, the same for every $\vec p$. Since $|\vec n\cdot\vec w|\le|\vec n||\vec w|$ for any $\vec w$,

$$
|\vec q-\vec p|\ \ge\ \frac{|\vec n\cdot\vec q-d|}{|\vec n|}.
$$

Equality holds when $\vec q-\vec p$ is parallel to $\vec n$, that is at the foot of the perpendicular $\vec p=\vec q-\dfrac{\vec n\cdot\vec q-d}{|\vec n|^2}\,\vec n$, which lies in the plane. So the right-hand side is the distance.

**Point to line.** The vectors $\vec q-\vec a$ and $\vec u$ span a parallelogram of area $|(\vec q-\vec a)\times\vec u|$. Its base is $|\vec u|$ and its height is the distance, which is therefore $|(\vec q-\vec a)\times\vec u|/|\vec u|$.

**Two non-parallel lines** $\vec a+s\vec u$ and $\vec b+t\vec v$. Put $\vec n=\vec u\times\vec v\neq\vec 0$. The vector joining a point of the first to a point of the second is $\vec w=\vec b-\vec a+t\vec v-s\vec u$, and $\vec n\cdot\vec w=\vec n\cdot(\vec b-\vec a)$ whatever $s$ and $t$ are. As before, $|\vec w|\ge|\vec n\cdot(\vec b-\vec a)|/|\vec n|$. Equality is reached: $\vec u,\vec v,\vec n$ form a basis of space, so $\vec b-\vec a=s\vec u-t\vec v+\lambda\vec n$ for some $s,t,\lambda$, and these $s,t$ make $\vec w=\lambda\vec n$. Hence

$$
\text{distance}=\frac{|(\vec b-\vec a)\cdot(\vec u\times\vec v)|}{|\vec u\times\vec v|}.
$$

The numerator is a [triple product](../vector-algebra/triple-products.md). It vanishes exactly when the two lines meet.

## Worked example

Let $A=(1,0,0)$, $B=(0,2,0)$, $C=(0,0,3)$, and let $O$ be the origin. The normal is

$$
\vec n=(-1,2,0)\times(-1,0,3)=(6,3,2),\qquad |\vec n|=7,
$$

and the plane is $6x+3y+2z=6$; all three points satisfy it. Its distance from $O$ is $6/7\approx0.857$, reached at $H=\tfrac{6}{49}(6,3,2)$.

Check with a volume. The tetrahedron $OABC$ has volume $\tfrac16\cdot1\cdot2\cdot3=1$. The triangle $ABC$ has area $\tfrac12|\vec n|=\tfrac72$, and $\tfrac13\cdot\tfrac72\cdot\tfrac67=1$ as well.

The line $\vec p=t(1,1,1)$ meets the plane at $t=6/11$. It makes with the plane an angle whose sine is $11/(7\sqrt3)\approx0.907$, about $65.1^\circ$. The plane makes with the floor $z=0$ an angle whose cosine is $2/7$, about $73.4^\circ$.

Finally, the line $AB$ and the $z$ axis are skew. With $\vec u=(-1,2,0)$ and $\vec v=(0,0,1)$ we have $\vec u\times\vec v=(2,1,0)$, and the distance is $2/\sqrt5\approx0.894$. It is reached at $K=(\tfrac45,\tfrac25,0)$, which is on $AB$ because $2\cdot\tfrac45+\tfrac25=2$.

![The plane through $A$, $B$, $C$ of the worked example. The red segment $OH$ is the distance from the origin to the plane, the green segment $OK$ the distance between the skew lines $AB$ and the vertical axis.](../../../figures/geometry/euclidean-geometry/plane-distance-and-skew-lines.svg)

## Common mistakes

- **Forgetting to divide by the length of the normal.** The number $\vec n\cdot\vec q-d$ alone changes if the equation is multiplied by a constant; the distance does not.
- **Using a cosine for a line and a plane.** That gives the angle with the normal: $24.9^\circ$ instead of $65.1^\circ$ in the example.
- **Using the same parameter for two lines.** To find a meeting point, give each line its own parameter. Two lines can cross even though points with equal parameters never coincide.
- **Applying the skew formula to parallel lines.** There $\vec u\times\vec v=\vec0$ and the formula reads $0/0$. Use the distance from a point of one line to the other.
- **Taking one linear equation for a line.** In space $2x+y=2$ is a vertical plane; a line needs two equations.

## Where it leads

Finding the common points of several planes is solving a [system of linear equations](../../algebra/linear-algebra/systems-of-linear-equations.md), and the case analysis above is its geometric picture. Planes and their angles also describe the faces of the [regular polyhedra](regular-polyhedra.md). For a curved surface, the plane that fits best at a point is the tangent plane, and its normal is the starting point of the [first fundamental form](../curves-and-surfaces/first-fundamental-form.md).
