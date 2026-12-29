---
id: geometry/euclidean-geometry/isometries-and-affine-transformations
title: "Isometries and affine transformations"
summary: "Motions that keep distances or straight lines, classified in the plane, with matrices for each."
prerequisites: [algebra/linear-algebra/matrices, algebra/group-theory/groups-and-subgroups, geometry/euclidean-geometry/triangles]
tags: [isometries, affine-maps, transformations]
aliases: [isometrie, affinità, trasformazioni affini]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Euclidean plane isometry"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Euclidean_plane_isometry"
    license: "CC-BY-SA-4.0"
    note: "Four types of plane isometry, form Ap + b with A orthogonal, at most three reflections, composition of rotations."
  - title: "Understanding Linear Algebra"
    author: "David Austin"
    url: "https://github.com/davidaustinm/ula"
    license: "CC-BY-4.0"
    note: "Section 2.6: matrices of geometric operations; homogeneous coordinates used to write translations as matrices."
---
Slide a cardboard triangle across a table, spin it, or flip it over: its sides and angles do not change. A map of the plane that behaves in this way, keeping every distance, is an **isometry**. Now draw the triangle on a rubber sheet and stretch the sheet evenly in one direction. Lengths and angles change, but straight lines stay straight, parallel lines stay parallel and midpoints stay midpoints. That is an **affine transformation**.

The two kinds of map answer the question of what "the same figure" means. Congruent [triangles](triangles.md) are related by an isometry; any two triangles with non-collinear vertices are related by an affine map. Both kinds have a short description by [matrices](../../algebra/linear-algebra/matrices.md), and in the plane the isometries can be listed completely.

## Every isometry is an orthogonal matrix plus a shift

A map $f:\mathbb R^n\to\mathbb R^n$ is an isometry if $|f(x)-f(y)|=|x-y|$ for all points $x,y$. Nothing about linearity is assumed.

**Theorem.** A map $f$ is an isometry if and only if $f(x)=Ax+b$ with $b\in\mathbb R^n$ and $A$ an orthogonal matrix, that is $A^{\mathsf T}A=I$.

*Proof.* If $f(x)=Ax+b$ with $A$ orthogonal, then

$$
|f(x)-f(y)|^2=(x-y)^{\mathsf T}A^{\mathsf T}A\,(x-y)=|x-y|^2 .
$$

Conversely, let $f$ be an isometry, put $b=f(0)$ and $g(x)=f(x)-b$. Then $g$ is an isometry with $g(0)=0$, so $|g(x)|=|g(x)-g(0)|=|x|$. Dot products are determined by lengths, therefore they are kept as well:

$$
g(x)\cdot g(y)=\tfrac12\left(|g(x)|^2+|g(y)|^2-|g(x)-g(y)|^2\right)=\tfrac12\left(|x|^2+|y|^2-|x-y|^2\right)=x\cdot y .
$$

Hence the vectors $a_i=g(e_i)$, images of the standard basis, are orthonormal, and $n$ orthonormal vectors form a basis of $\mathbb R^n$. The component of $g(x)$ along $a_i$ is $g(x)\cdot g(e_i)=x\cdot e_i=x_i$, so $g(x)=\sum_i x_i a_i=Ax$, where $A$ is the matrix with columns $a_i$. Its columns are orthonormal, which says $A^{\mathsf T}A=I$. $\square$

Taking determinants in $A^{\mathsf T}A=I$ gives $\det A=\pm1$. The isometry **preserves orientation** if $\det A=1$ and **reverses** it if $\det A=-1$. Compositions and inverses of isometries are isometries, so they form a [group](../../algebra/group-theory/groups-and-subgroups.md), and the orientation-preserving ones form a subgroup.

## The four types in the plane

**Theorem.** An isometry of the plane other than the identity is exactly one of these: a translation, a rotation about a point, a reflection in a line, or a **glide reflection**, meaning a reflection in a line followed by a nonzero translation along that line.

*Proof.* The first column of a $2\times2$ orthogonal matrix is a unit vector $(\cos\theta,\sin\theta)$; the second is one of the two unit vectors perpendicular to it. So $A$ is one of

$$
R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix},\qquad
S_\theta=\begin{pmatrix}\cos\theta&\sin\theta\\ \sin\theta&-\cos\theta\end{pmatrix},
$$

with determinants $1$ and $-1$.

*Case $A=R_\theta$.* If $\theta$ is a multiple of $2\pi$, then $f(x)=x+b$ is a translation or the identity. Otherwise

$$
\det(I-R_\theta)=(1-\cos\theta)^2+\sin^2\theta=2-2\cos\theta>0,
$$

so the equation $c=R_\theta c+b$ has exactly one solution $c$. Subtracting it from $f(x)=R_\theta x+b$ gives $f(x)-c=R_\theta(x-c)$: a rotation by $\theta$ about $c$.

*Case $A=S_\theta$.* Let $u=(\cos\frac\theta2,\sin\frac\theta2)$ and $w=(-\sin\frac\theta2,\cos\frac\theta2)$. The subtraction formulas for sine and cosine give $S_\theta u=u$ and $S_\theta w=-w$. Write $x=su+tw$ and $b=\beta u+\gamma w$. Then

$$
f(x)=(s+\beta)\,u+(\gamma-t)\,w .
$$

The map $t\mapsto\gamma-t$ is the reflection of the coordinate $t$ about $\gamma/2$. So $f$ reflects in the line $t=\gamma/2$, parallel to $u$, and then translates by $\beta u$ along it. It is a reflection when $\beta=0$ and a glide reflection when $\beta\ne0$.

The types do not overlap. Orientation separates the first two from the last two; a rotation or a reflection has fixed points, while a nonzero translation or a glide reflection has none. $\square$

![The four plane isometries acting on a flag (outlined: before; filled: after): translation, rotation about the marked point, reflection in the dashed line, glide reflection along the dashed line.](../../../figures/geometry/euclidean-geometry/four-plane-isometries.svg)

Two reflections in lines crossing at angle $\varphi$ compose to a rotation by $2\varphi$, and two reflections in parallel lines at distance $d$ compose to a translation by $2d$. Consequently every plane isometry is a product of at most three reflections, with three needed for a glide.

## Affine transformations

An **affine transformation** of $\mathbb R^n$ is a map $f(x)=Ax+b$ with $A$ invertible, not necessarily orthogonal. For points $p,q$ and a real number $t$,

$$
f\bigl((1-t)p+tq\bigr)=(1-t)f(p)+tf(q),
$$

because $b=(1-t)b+tb$. This one identity contains the main properties. Lines go to lines, and the ratio in which a point divides a segment is kept, so midpoints go to midpoints. Lines with parallel directions $v$ and $kv$ go to lines with directions $Av$ and $kAv$, again parallel. In the plane, areas are multiplied by $|\det A|$, the area of the image of the unit square.

**Three points decide.** Given triangles $PQR$ and $P'Q'R'$ in the plane, both non-degenerate, there is exactly one affine transformation with $P\mapsto P'$, $Q\mapsto Q'$, $R\mapsto R'$. Indeed $A$ must send the basis $Q-P,\,R-P$ to the basis $Q'-P',\,R'-P'$. One matrix does so, it is invertible, and then $b=P'-AP$.

This gives cheap proofs. In an equilateral triangle the medians are the axes of symmetry. They meet at the centre, at distance $r$ from each vertex and, since half of each side is seen from the centre under $60^\circ$, at distance $r\cos60^\circ=r/2$ from each side: two thirds of the way along each median. Every triangle is an affine image of an equilateral one, and affine maps keep midpoints, lines and ratios, so the same is true in every triangle.

A translation is not linear, but one extra coordinate turns every affine map of the plane into a matrix product:

$$
\begin{pmatrix}A&b\\0&1\end{pmatrix}\begin{pmatrix}x\\1\end{pmatrix}=\begin{pmatrix}Ax+b\\1\end{pmatrix}.
$$

Composition becomes multiplication of $3\times3$ matrices. The same trick, with any last row that keeps the matrix invertible, leads to [projective geometry](projective-geometry.md).

## Worked examples

**Identify an isometry.** Let $f(x,y)=(y+3,\,x+1)$. The matrix has rows $(0,1)$ and $(1,0)$, with determinant $-1$: a reflection or a glide. The fixed direction is $u=(1,1)/\sqrt2$. Split $b=(3,1)=(2,2)+(1,-1)$ into parts along and across $u$. The axis is the line $y=x$ shifted by half of $(1,-1)$, that is $y=x-1$, and the glide vector is $(2,2)$. Check with the point $(1,0)$ of the axis: $f(1,0)=(3,2)=(1,0)+(2,2)$.

**Order matters.** Let $R$ be the quarter turn $(x,y)\mapsto(-y,x)$ and $T$ the translation by $(2,0)$. Rotating first gives $(2-y,\,x)$, whose fixed point is $(1,1)$. Translating first gives $(-y,\,x+2)$, whose fixed point is $(-1,1)$. Both are quarter turns, about different centres.

**Triangle to triangle.** Send $(0,0),(1,0),(0,1)$ to $(1,1),(3,2),(2,4)$. The columns of $A$ are the differences $(2,1)$ and $(1,3)$, and $b=(1,1)$. Since $\det A=5$, the image has area $5/2$. The centroid $(\frac13,\frac13)$ goes to $(2,\frac73)$, which is the average of the three image vertices, as it should be.

## Common mistakes and where this leads

- **Taking $\det A=\pm1$ as a test for an isometry.** The shear $(x,y)\mapsto(x+y,y)$ has determinant $1$ and keeps areas, but it sends $(0,1)$, of length $1$, to $(1,1)$, of length $\sqrt2$. The test is $A^{\mathsf T}A=I$.
- **Expecting two rotations to give a rotation.** Half turns about two different centres compose to a translation, because the angles add up to a full turn.
- **Using affine maps for metric statements.** Right angles, circles and angle bisectors are in general not preserved; a circle becomes an ellipse.
- **Forgetting invertibility.** If $\det A=0$, the plane collapses onto a line or a point.

Isometries that map a figure to itself form its symmetry group, studied for solids in [regular polyhedra](regular-polyhedra.md) and for crystals in [point groups and space groups](../../algebra/group-theory/point-groups-and-space-groups.md). Replacing the plane by a curved surface, and asking for its isometries, leads to [spherical](spherical-geometry.md) and [hyperbolic geometry](hyperbolic-geometry.md).
