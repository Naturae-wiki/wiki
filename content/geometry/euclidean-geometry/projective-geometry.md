---
id: geometry/euclidean-geometry/projective-geometry
title: "Projective geometry"
summary: "Geometry with points at infinity, homogeneous coordinates, duality, the cross ratio and Desargues's theorem."
prerequisites: [geometry/euclidean-geometry/isometries-and-affine-transformations, geometry/euclidean-geometry/conic-sections]
tags: [projective-plane, homogeneous-coordinates, cross-ratio]
aliases: [geometria proiettiva, piano proiettivo, birapporto]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Desargues's theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Desargues%27s_theorem"
    license: "CC-BY-SA-4.0"
    note: "Statement, duality with the converse, need for points at infinity, planes where the theorem fails."
  - title: "Guide to Cultivating Complex Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ca"
    license: "CC-BY-SA-4.0"
    note: "Section \"Cross ratio\": definition with the same ordering of the points, value at infinity, invariance under linear fractional maps."
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "File alg-geom/proj-var.tex: homogeneous coordinates, projective space as affine space plus points at infinity."
---
In a photograph of a straight railway the two rails, parallel on the ground, meet at a point of the horizon. The camera sends lines to lines, but it does not respect parallelism: the picture contains a point that corresponds to no point of the ground. Projective geometry adds the missing points. Each family of parallel lines receives one common **point at infinity**, and all these new points together form one new line, the **line at infinity**.

After this addition any two distinct lines meet in exactly one point, with no exception for parallels. The price is that lengths, angles and midpoints lose their meaning. What survives is incidence (which points lie on which lines) and one number attached to four points of a line, the cross ratio.

## Homogeneous coordinates

A **point** of the real projective plane $\mathbb P^2$ is a triple $[x:y:z]$ of real numbers, not all zero, where proportional triples count as the same point: $[x:y:z]=[\lambda x:\lambda y:\lambda z]$ for $\lambda\neq0$. In other words, a point of $\mathbb P^2$ is a line through the origin of $\mathbb R^3$.

If $z\ne0$, we can divide by it: $[x:y:z]=[x/z:y/z:1]$ is the ordinary point $(x/z,\,y/z)$. The points $[x:y:0]$ are the points at infinity, and $[x:y:0]$ is the direction of the vector $(x,y)$, with opposite vectors giving the same point.

A **line** of $\mathbb P^2$ is the set of points satisfying $ax+by+cz=0$, with $(a,b,c)\ne(0,0,0)$. For $(a,b)\neq(0,0)$ it is the usual line $ax+by+c=0$ plus its direction $[b:-a:0]$. For $a=b=0$ it is $z=0$, the line at infinity. Lines, too, are described by triples up to a factor.

**Two lines meet in one point.** Two distinct lines have non-proportional triples $\ell,m\in\mathbb R^3$. The vectors orthogonal to both are the multiples of the [cross product](../vector-algebra/cross-product.md) $\ell\times m\ne0$, which is therefore the only common point. In the same way, the line through two distinct points $p,q$ is $p\times q$.

For example, $x+y=1$ and $x+y=3$ have triples $(1,1,-1)$ and $(1,1,-3)$. The cross product is $(-2,2,0)$, the point $[1:-1:0]$: their common direction.

## Duality

The incidence condition $ax+by+cz=0$ treats the point $[x:y:z]$ and the line $[a:b:c]$ in the same way. Exchange the words *point* and *line*, *collinear* and *concurrent*, and a true statement about incidence becomes another true statement, since the algebra that proves it is the same. "Two points lie on one line" becomes "two lines pass through one point". Every theorem of this kind comes with a second one free of charge.

Three points $p,q,r$ are collinear exactly when the three vectors are linearly dependent, that is when $\det(p,q,r)=0$. The same determinant, applied to three lines, tests whether they pass through a common point.

## Projective maps and the cross ratio

A **projective transformation** of $\mathbb P^2$ is $[v]\mapsto[Mv]$ with $M$ an invertible $3\times3$ matrix; $M$ and $\lambda M$ give the same map. It sends lines to lines. The [affine transformations](isometries-and-affine-transformations.md) are those that send the line at infinity to itself, with last row $(0,0,1)$ after rescaling.

Such maps do not keep ratios of lengths. They do keep a ratio of ratios. For four distinct points of a line, with coordinates $a,b,c,d$ along it, the **cross ratio** is

$$
(a,b;c,d)=\frac{(a-c)(b-d)}{(b-c)(a-d)} .
$$

**Theorem.** Projective transformations preserve the cross ratio of four distinct collinear points, and so does central projection from one line to another.

*Proof.* Points of a projective line are vectors of a two-dimensional space, up to a factor. In a basis of that space give the point with coordinate $a$ the vector $\hat a=(a,1)$, and similarly for the others. Then $\det(\hat a,\hat c)=a-c$, so

$$
(a,b;c,d)=\frac{\det(\hat a,\hat c)\,\det(\hat b,\hat d)}{\det(\hat b,\hat c)\,\det(\hat a,\hat d)} .
$$

Each vector appears once above and once below, so rescaling any of them changes nothing; the formula also makes sense for a point at infinity, $\hat a=(1,0)$. An invertible linear map $N$ from this plane to another multiplies each of the four determinants by the same factor $\det N$, which cancels. A projective transformation restricted to a line is a map of this kind. So is projection from a point $o$ onto a line $m$, with $o$ on neither line: $p$ goes to $(o\times p)\times m$, which is linear in $p$. It is invertible because it never gives zero: $o\times p\ne0$ since $p\ne o$, and the line $op$ is not $m$ since $o$ is not on $m$. $\square$

**Check with numbers.** For $0,1,2,3$ the cross ratio is $\frac{(-2)(-2)}{(-1)(-3)}=\frac43$. The map $t\mapsto1/(t+1)$ sends these to $1,\frac12,\frac13,\frac14$, no longer equally spaced. The new cross ratio is

$$
\frac{(1-\frac13)(\frac12-\frac14)}{(\frac12-\frac13)(1-\frac14)}=\frac{1/6}{1/8}=\frac43 .
$$

This is how equal distances can be recognized in a perspective photograph, where they look unequal.

## Desargues's theorem

**Theorem.** Let $ABC$ and $A'B'C'$ be two triangles in $\mathbb P^2$, each with non-collinear vertices, with $A\ne A'$, $B\neq B'$, $C\ne C'$ and with corresponding sides on different lines. Suppose the lines $AA'$, $BB'$, $CC'$ pass through one point $O$, different from all six vertices. Then the three points $P=AB\cap A'B'$, $Q=BC\cap B'C'$ and $R=CA\cap C'A'$ are collinear.

*Proof.* Let $o$ be a vector for $O$. Since $O,A,A'$ are distinct and collinear, $o$ is a combination of vectors for $A$ and $A'$ with both coefficients nonzero. Absorb the coefficients into the vectors, which does not change the points: we can choose $a,a'$ with $o=a-a'$. Do the same for the other two pairs:

$$
o=a-a'=b-b'=c-c' .
$$

From the first equality $a-b=a'-b'$. This vector is nonzero because $A\ne B$. Written as $a-b$ it lies on the line $AB$; written as $a'-b'$ it lies on $A'B'$. So it represents $P$. Likewise $b-c$ represents $Q$ and $c-a$ represents $R$. But

$$
(a-b)+(b-c)+(c-a)=0,
$$

so the three vectors are linearly dependent, and $P,Q,R$ are collinear. $\square$

![Desargues's theorem: the triangles $ABC$ and $A'B'C'$ are in perspective from $O$, and corresponding sides meet at $P$, $Q$, $R$ on one line (dashed).](../../../figures/geometry/euclidean-geometry/desargues-configuration.svg)

The dual statement is the converse: under the dual hypotheses, if $P,Q,R$ are collinear, then $AA'$, $BB'$, $CC'$ are concurrent. The proof used coordinates, and the basic incidence rules of a plane alone would not be enough: we quote without proof that there are abstract planes satisfying them in which the theorem fails.

**An example with a point at infinity.** Take $O=(0,0)$, $A=(1,0)$, $B=(0,1)$, $C=(1,1)$ and $A'=(3,0)$, $B'=(0,2)$, $C'=(3,3)$. The sides $x+y=1$ and $2x+3y=6$ meet at $P=(-3,4)$. The sides $y=1$ and $y=2+x/3$ meet at $Q=(-3,1)$. The sides $CA$ and $C'A'$ are $x=1$ and $x=3$: parallel, so $R=[0:1:0]$. The line $PQ$ is $x=-3$, which is vertical and does contain $R$. In Euclidean language this case would need a separate statement.

## Conics, common mistakes, where this leads

Setting $x\to x/z$, $y\to y/z$ and clearing denominators turns a [conic](conic-sections.md) into a homogeneous equation, and $z=0$ shows its points at infinity. The hyperbola $xy=1$ becomes $xy=z^2$ and has two, $[1:0:0]$ and $[0:1:0]$. The parabola $yz=x^2$ has one, $[0:1:0]$. The circle $x^2+y^2=z^2$ has no real one. Projectively the three are the same curve, seen with different lines at infinity.

- **Treating $[0:0:0]$ as a point.** It is excluded; a cross product equal to zero means that the two points, or lines, coincide.
- **Giving a line two points at infinity.** The directions $(x,y)$ and $(-x,-y)$ are the same point, so a projective line closes up like a circle.
- **Mixing conventions for the cross ratio.** Reordering the points changes its value, for instance from $\frac43$ to $\frac34$ or $-\frac13$. Fix one order and keep it.

Over any field the same definitions work, and curves given by homogeneous equations are the subject of [projective varieties](../algebraic-geometry/projective-varieties.md) and of [Bézout's theorem](../algebraic-geometry/bezouts-theorem.md), whose count of intersections needs the points at infinity, together with complex coordinates and multiplicities.
