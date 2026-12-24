---
id: abstract-algebra/rings/quaternions
title: "Quaternions"
summary: "A four-dimensional number system without commutative multiplication, and its use to describe rotations."
prerequisites: [abstract-algebra/rings/rings, calculus/functions-and-numbers/complex-numbers, geometry/vector-algebra/cross-product]
tags: [rings, rotations]
aliases: [Quaternioni, Corpo dei quaternioni]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Quaternion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Quaternion"
    license: "CC-BY-SA-4.0"
    note: "Checked multiplication rules, conjugate, norm, square roots of -1, half-angle rotation, double cover, Hamilton's date, Frobenius theorem."
---

Multiplying by a complex number of modulus one rotates the plane. Is there a number system that does the same for rotations of space? There is, at a price. It needs four real components instead of three, and the order of the factors matters. That second feature is not a defect: rotations of space do not commute either, so numbers that describe them could not commute.

William Rowan Hamilton found the multiplication rules in Dublin on 16 October 1843.

## Definition and product

A **quaternion** is an expression
$$
q=a+b\,i+c\,j+d\,k,\qquad a,b,c,d\in\mathbb R .
$$
Addition works component by component. Multiplication is distributive, real numbers commute with everything, and
$$
i^2=j^2=k^2=-1,\qquad ij=k,\quad jk=i,\quad ki=j,\qquad ji=-k,\quad kj=-i,\quad ik=-j .
$$
The set of quaternions is written $\mathbb H$. For associativity, instead of checking all triple products of the units, represent $q$ by a complex matrix:
$$
M(q)=\begin{pmatrix} a+b\,\mathrm i & c+d\,\mathrm i\\ -c+d\,\mathrm i & a-b\,\mathrm i\end{pmatrix},
$$
where $\mathrm i$ is the ordinary imaginary unit of the [complex numbers](../../calculus/functions-and-numbers/complex-numbers.md). The map $M$ is linear over the reals and injective. The three matrices $M(i),M(j),M(k)$ satisfy the table above; for example
$$
M(i)M(j)=\begin{pmatrix}\mathrm i&0\\0&-\mathrm i\end{pmatrix}\begin{pmatrix}0&1\\-1&0\end{pmatrix}=\begin{pmatrix}0&\mathrm i\\ \mathrm i&0\end{pmatrix}=M(k).
$$
So $M(pq)=M(p)M(q)$, and since the matrix product is associative, so is the product of quaternions. Hence $\mathbb H$ is a noncommutative [ring](rings.md).

It is convenient to split $q=a+\mathbf v$ into a **scalar part** $a$ and a **vector part** $\mathbf v=b\,i+c\,j+d\,k$, treated as a vector of space. Expanding a product of two vector parts, the squares contribute minus the dot product, and the mixed terms contribute exactly the components of the [cross product](../../geometry/vector-algebra/cross-product.md). In general,
$$
(a+\mathbf v)(b+\mathbf w)=\big(ab-\mathbf v\cdot\mathbf w\big)+\big(a\mathbf w+b\mathbf v+\mathbf v\times\mathbf w\big).
$$
The order matters only through $\mathbf v\times\mathbf w$. Two quaternions therefore commute exactly when their vector parts are parallel, a zero vector counting as parallel to all.

## Conjugate, norm and inverse

The **conjugate** of $q=a+\mathbf v$ is $q^*=a-\mathbf v$. The product formula gives $(pq)^*=q^*p^*$, with the order reversed, because $\mathbf w\times\mathbf v=-\mathbf v\times\mathbf w$. It also gives
$$
qq^*=q^*q=a^2+\mathbf v\cdot\mathbf v=a^2+b^2+c^2+d^2=:|q|^2 .
$$
The **norm** is multiplicative: $|pq|^2=pq\,q^*p^*=p\,|q|^2p^*=|p|^2|q|^2$, where the real number $|q|^2$ could be moved freely.

If $q\neq0$ then $|q|^2>0$, and
$$
q^{-1}=\frac{q^*}{|q|^2}
$$
is a two-sided inverse. So every nonzero element is invertible. A ring with this property is called a **division ring**; it would be a field if multiplication were commutative.

Numbers make this concrete. Let $p=1+2i+3j$ and $q=2-j+k$. Then $\mathbf v\cdot\mathbf w=-3$ and $\mathbf v\times\mathbf w=3i-2j-2k$, so
$$
pq=5+7i+3j-k,\qquad qp=5+i+7j+3k .
$$
Both have squared norm $84$, and $|p|^2|q|^2=14\cdot6=84$.

## Quaternions and rotations

Let $\mathbf u$ be a unit vector and $\theta$ an angle, and set
$$
q=\cos\frac\theta2+\mathbf u\,\sin\frac\theta2 ,
$$
a quaternion of norm one. Every quaternion of norm one has this form.

**Theorem.** For each vector $\mathbf v$, the quaternion $q\,\mathbf v\,q^*$ is again a vector, namely the image of $\mathbf v$ under the rotation by $\theta$ about the axis $\mathbf u$, counterclockwise when seen from the tip of $\mathbf u$.

*Proof.* Write $C=\cos(\theta/2)$ and $S=\sin(\theta/2)$. By linearity it is enough to treat two cases.

If $\mathbf v$ is parallel to $\mathbf u$, it commutes with $q$, so $q\mathbf vq^*=\mathbf v\,qq^*=\mathbf v$. The axis is fixed.

If $\mathbf v$ is perpendicular to $\mathbf u$, the product formula gives $\mathbf u\mathbf v=\mathbf u\times\mathbf v=-\mathbf v\mathbf u$ and $\mathbf u\mathbf u=-1$. Hence $\mathbf u\mathbf v\mathbf u=-\mathbf u\mathbf u\mathbf v=\mathbf v$, and
$$
\begin{aligned}
(C+S\mathbf u)\,\mathbf v\,(C-S\mathbf u)&=C^2\mathbf v+CS(\mathbf u\mathbf v-\mathbf v\mathbf u)-S^2\,\mathbf u\mathbf v\mathbf u\\
&=(C^2-S^2)\,\mathbf v+2CS\;\mathbf u\times\mathbf v\\
&=\cos\theta\;\mathbf v+\sin\theta\;\mathbf u\times\mathbf v .
\end{aligned}
$$
This is the rotation by $\theta$ in the plane perpendicular to $\mathbf u$. $\blacksquare$

If the rotation of $q$ is followed by that of $r$, the result is $r(q\mathbf vq^*)r^*=(rq)\mathbf v(rq)^*$. **Composition of rotations is multiplication of quaternions**, with the first rotation on the right.

The quaternions $q$ and $-q$ give the same rotation, because the two signs cancel. No other coincidences occur: if $q$ and $r$ give the same rotation, then $r^*q$ commutes with every vector, so it is real, and being of norm one it equals $\pm1$. Every rotation of space has an axis and an angle (Euler's theorem, quoted here), so it comes from some $q$. The unit quaternions thus cover the [rotation group](../../algebra/lie-groups-and-lie-algebras/so3-group.md) exactly twice. Through the matrices $M(q)$ they are the same group as [SU(2)](../../algebra/lie-groups-and-lie-algebras/su2-group.md).

## Worked example: two quarter turns

Turn by $90^\circ$ about the $z$ axis, then by $90^\circ$ about the $x$ axis. The quaternions are $q=(1+k)/\sqrt2$ and $r=(1+i)/\sqrt2$, and
$$
rq=\tfrac12(1+i)(1+k)=\tfrac12(1+i-j+k).
$$
Here $\cos(\theta/2)=\tfrac12$, so $\theta=120^\circ$, and the axis is $(1,-1,1)/\sqrt3$. In the opposite order
$$
qr=\tfrac12(1+k)(1+i)=\tfrac12(1+i+j+k),
$$
again a turn by $120^\circ$, but about $(1,1,1)/\sqrt3$. The angle is the same, the axis is not.

To check the second result, follow the unit vectors. The turn about $x$ fixes $i$, and the turn about $z$ then sends $i$ to $j$. It also sends $j$ first to $k$, which the second turn leaves alone, and $k$ first to $-j$, then to $i$. So $i\to j\to k\to i$: a cycle of the three axes, which is indeed a third of a turn about the diagonal.

![The rotation given by $(1+i+j+k)/2$, seen from the tip of its axis $(1,1,1)$: a turn by $120^\circ$ that carries each coordinate axis to the next](../../../figures/abstract-algebra/rings/diagonal-rotation.svg)

## What survives without commutativity

Much of ordinary algebra still works in $\mathbb H$. Linear equations can be solved, because we can divide: $ax=b$ with $a\neq0$ has the unique solution $x=a^{-1}b$. But the side matters, since $xa=b$ has the solution $x=ba^{-1}$, which is usually different. For this reason the notation $b/a$ is best avoided.

The complex numbers appear inside $\mathbb H$ many times. For any unit vector $\mathbf u$, the quaternions $a+b\mathbf u$ with $a,b$ real add and multiply exactly like complex numbers, with $\mathbf u$ in the role of the imaginary unit. Every quaternion lies in at least one of these copies: take $\mathbf u$ along its vector part. So a calculation that involves a single quaternion, such as a power, can be done as if it were a complex number; noncommutativity shows up when two quaternions with different axes meet.

## Common mistakes and where it leads

- **Forgetting the half angle.** The quaternion $k$ has $\cos(\theta/2)=0$: it is a half turn about $z$, not a quarter turn.
- **Rotating with $q\mathbf v$ alone.** In general that product has a nonzero scalar part; the factor $q^*$ on the right is needed.
- **Using commutative algebra by habit.** For instance $(p+q)^2=p^2+pq+qp+q^2$, which is $p^2+2pq+q^2$ only when $p$ and $q$ commute.
- **Counting roots as over a field.** The equation $x^2=-1$ has infinitely many solutions in $\mathbb H$: every unit vector $\mathbf u$ satisfies $\mathbf u\mathbf u=-1$. The bound on the number of roots in [polynomial rings](polynomial-rings.md) assumes commutativity.

A rotation can also be given by three [Euler angles](../../mechanics/rigid-body/euler-angles.md), but at certain positions two of their axes coincide; unit quaternions avoid this by using four numbers with one constraint. On the algebraic side, a theorem of Frobenius, not proved here, says that the reals, the complex numbers and the quaternions are the only finite-dimensional associative division algebras over the reals, up to isomorphism.
