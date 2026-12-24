---
id: abstract-algebra/fields-and-galois-theory/ruler-and-compass-constructions
title: "Ruler and compass constructions"
summary: "Why doubling the cube and trisecting a general angle are impossible, and which regular polygons can be drawn."
prerequisites: [abstract-algebra/fields-and-galois-theory/field-extensions]
tags: [algebra, fields, geometry]
aliases: [Costruzioni con riga e compasso, Numeri costruibili, Trisezione dell'angolo]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Straightedge and compass construction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Straightedge_and_compass_construction"
    license: "CC-BY-SA-4.0"
    note: "Allowed steps, constructible numbers and powers of 2, cube, trisection, Gauss-Wantzel theorem, Fermat primes, marked ruler, dates"
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/alg-NT/galois.tex: multiplicativity of degrees and the problem on the three Greek constructions"
---

With a ruler and a compass we can bisect any angle and draw a regular pentagon. Nobody has ever trisected an arbitrary angle with them, and nobody will: it is impossible, and this can be proved. The proof looks at coordinates. A ruler produces equations of degree one and a compass produces equations of degree two, so each step at most doubles the size of the field in which the coordinates live. After many steps the size is a power of 2. A problem that requires a cubic irrational number is out of reach, because 3 divides no power of 2.

## The rules of the game

We start from two points, $(0,0)$ and $(1,0)$. At each step we may draw

- the line through two points already obtained (the ruler has no marks);
- the circle centred at a point already obtained and passing through another one;

and we obtain new points as intersections of two lines, a line and a circle, or two circles drawn in this way. A real number $a$ is **constructible** if the point $(a,0)$ can be reached in finitely many steps.

Constructible numbers form a field. Sums and differences are found by carrying lengths along a line, products and quotients by similar triangles. They are also closed under square roots of positive numbers: draw a semicircle on a diameter of length $1+a$; the perpendicular to the diameter at distance 1 from one end has height $h$ with $h^2=1\cdot a$, so $h=\sqrt a$.

So whatever can be written with rational numbers, the four operations and square roots of positive numbers can be constructed. The next theorem says that nothing else can.

## The obstruction

**Theorem.** If $a$ is constructible, there is a chain of real fields $\mathbb{Q}=F_0\subseteq F_1\subseteq\dots\subseteq F_k$ with $a\in F_k$ and each $[F_{i+1}:F_i]\le2$. Consequently $[\mathbb{Q}(a):\mathbb{Q}]$ is a power of 2.

*Proof.* Suppose that all points obtained so far have coordinates in a real field $F$. A line through two of them has an equation $ax+by=c$ with coefficients in $F$. A circle centred at one and passing through another has an equation $x^2+y^2+dx+ey+f=0$ with coefficients in $F$. Consider the three kinds of intersection.

1. Two lines: we solve a linear system over $F$, and the solution is in $F$.
2. A line and a circle: we express one coordinate from the line and substitute it in the circle. This gives a quadratic equation over $F$, whose solutions lie in $F(\sqrt D)$, where $D\in F$ is the discriminant and $D\ge0$ because the intersection exists. The other coordinate lies in the same field.
3. Two circles: subtracting the equations removes $x^2+y^2$ and leaves the equation of a line over $F$. We are back in case 2.

So each new point costs an extension of degree 1 or 2. Starting from $\mathbb{Q}$ and going on step by step we get the chain. By the tower law for [field extensions](field-extensions.md), $[F_k:\mathbb{Q}]$ is a product of factors 1 and 2, hence a power of 2. Finally $\mathbb{Q}\subseteq\mathbb{Q}(a)\subseteq F_k$, so $[\mathbb{Q}(a):\mathbb{Q}]$ divides that power, and is itself a power of 2. $\blacksquare$

## Three impossible problems

**Doubling the cube.** Given a cube of edge 1, we want the edge $\sqrt[3]2$ of a cube of volume 2. The polynomial $x^3-2$ has no rational root, so as a cubic it is irreducible over $\mathbb{Q}$, and $[\mathbb{Q}(\sqrt[3]2):\mathbb{Q}]=3$. This is not a power of 2.

**Trisecting an angle.** One angle that cannot be trisected is enough to exclude a general method. An angle of $60^\circ$ can be drawn, since its cosine is $1/2$. If it could be trisected, $c=\cos20^\circ$ would be constructible, being the abscissa of a point on the unit circle. From $\cos3\theta=4\cos^3\theta-3\cos\theta$ with $\theta=20^\circ$ we get

$$
8c^3-6c-1=0 .
$$

Put $u=2c$, so $u^3-3u-1=0$. A rational root would be $1$ or $-1$, but the values there are $-3$ and $1$. So the cubic is irreducible, $c$ has degree 3, and it is not constructible. Numerically $c\approx0.939693$, and $8c^3-6c\approx6.638156-5.638156=1$, as it should be.

Special angles can be trisected: from $90^\circ$ we get $30^\circ$, whose cosine is $\sqrt3/2$.

**Squaring the circle.** A square with the area of the unit circle has side $\sqrt\pi$. If it were constructible, so would be $\pi$, which would then be algebraic. Lindemann proved in 1882 that $\pi$ is transcendental; we use this theorem without proof.

## Regular polygons

Drawing a regular polygon with $n$ sides in the unit circle amounts to constructing $\cos(2\pi/n)$.

### The pentagon, with numbers

Let $\zeta=\cos72^\circ+\uI\sin72^\circ$, so $1+\zeta+\zeta^2+\zeta^3+\zeta^4=0$. Dividing by $\zeta^2$ and putting $y=\zeta+\zeta^{-1}=2\cos72^\circ$, we have $\zeta^2+\zeta^{-2}=y^2-2$ and therefore

$$
y^2+y-1=0,\qquad y=\frac{\sqrt5-1}{2}\approx0.618034 .
$$

So $\cos72^\circ=(\sqrt5-1)/4\approx0.309017$. The formula is also a recipe. Let $M=(-\tfrac12,0)$ and draw the circle with centre $M$ through $(0,1)$. Its radius is $\sqrt{1/4+1}=\sqrt5/2$, so it cuts the positive horizontal axis at $P$ with abscissa $(\sqrt5-1)/2=y$. The perpendicular bisector of $OP$ meets the unit circle in two vertices of the pentagon.

![A regular pentagon from ruler and compass. The arc centred at $M$ carries the distance from $M$ to $(0,1)$ onto the axis, giving $P$; the vertical line halfway between $O$ and $P$ marks the angle of 72 degrees.](../../../figures/abstract-algebra/fields-and-galois-theory/pentagon-construction.svg)

### Which polygons

**Theorem (Gauss–Wantzel).** A regular polygon with $n\ge3$ sides is constructible if and only if $n=2^k p_1\cdots p_r$, where $k\geq 0$ and $p_1,\dots,p_r$ (possibly none) are distinct **Fermat primes**, that is, primes of the form $2^m+1$ with $m\geq 1$.

*Why the condition is necessary.* Suppose the $n$-gon is constructible and an odd prime $p$ divides $n$. Taking one vertex every $n/p$, we get the $p$-gon. The number $\zeta_p=\cos(2\pi/p)+\uI\sin(2\pi/p)$ has degree $p-1$ over $\mathbb{Q}$, because its minimal polynomial is $x^{p-1}+\dots+x+1$. It is a root of $x^2-2\cos(2\pi/p)\,x+1$, so its degree over the real field $\mathbb{Q}(\cos(2\pi/p))$ is 2. Then $\cos(2\pi/p)$ has degree $(p-1)/2$, which must be a power of 2, and $p=2^m+1$. If $p^2$ divided $n$, the same reasoning would apply to the $p^2$-gon. There $\zeta_{p^2}$ has degree $p(p-1)$, and its cosine has degree $p(p-1)/2$, divisible by the odd number $p$: impossible.

Here we have taken two facts for granted: the degrees $p-1$ and $p(p-1)$, which belong to the theory of *cyclotomic fields*. We do not prove sufficiency either. It says that the needed square roots exist, and follows from [Galois theory](galois-theory.md): when $n$ has the stated form, the field generated by $\zeta_n$ has a commutative symmetry group whose order is a power of 2.

The known Fermat primes are five: 3, 5, 17, 257 and 65537. So among the polygons from 3 to 20 sides we can draw those with 3, 4, 5, 6, 8, 10, 12, 15, 16, 17 and 20 sides, and not those with 7, 9, 11, 13, 14, 18 or 19. The case $n=9$ agrees with the trisection: a 9-gon would give the angle of $40^\circ$ and, by bisection, $20^\circ$.

## Common mistakes

- **"Degree a power of 2 means constructible."** The theorem gives a necessary condition. The real roots of $x^4-x-1$ have degree 4 but are not constructible: the splitting field of this polynomial has degree 24 (a fact we quote without proof), and for a constructible number all the conjugates lie in an extension of degree a power of 2.
- **"Impossible" means "impossible with any tool".** A ruler with two marks on it, slid into position, does trisect angles and double cubes. The theorem is about the rules listed above.
- **An approximation is not a counterexample.** Constructions with a tiny error exist for each of the three problems; the claim concerns exact ones.
- **Forgetting the word "distinct".** We have $9=3\cdot3$, a product of Fermat primes, but the 9-gon cannot be drawn.

## Where it leads

The idea of measuring difficulty with a chain of fields returns, with $n$-th roots in place of square roots, in the [insolvability of the quintic](insolvability-of-the-quintic.md). To decide exactly which numbers are constructible, one looks at the [splitting field](splitting-fields.md) of the minimal polynomial: the number is constructible, if real, precisely when that field has degree a power of 2. We do not prove this criterion here.
