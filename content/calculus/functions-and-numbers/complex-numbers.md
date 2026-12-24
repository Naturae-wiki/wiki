---
id: calculus/functions-and-numbers/complex-numbers
title: "Complex numbers"
summary: "Numbers with a real and an imaginary part, their polar form, Euler's formula and the roots of unity."
prerequisites: [calculus/functions-and-numbers/trigonometric-functions, calculus/functions-and-numbers/exponential-and-logarithmic-functions]
tags: [complex-numbers, algebra]
aliases: [Numeri complessi, "Radici n-esime dell'unità", "Formula di Eulero"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Guide to Cultivating Complex Analysis"
    author: "J. Lebl"
    url: "https://github.com/jirilebl/ca"
    license: "CC-BY-SA-4.0"
    note: "Chapter 1, sections 'Complex numbers' and 'Polar form and the exponential': definition as pairs, Euler's formula, polar form; also the passage on n-th roots and roots of unity."
---

No real number has square $-1$. Complex numbers are what we get by adding one that does, called $i$, and then computing with the usual rules. The result can be drawn: a complex number is a point of the plane, adding is following one arrow after another, and multiplying is rotating and stretching. This last fact is the reason they turn up wherever something rotates or oscillates.

The page uses [sine and cosine](trigonometric-functions.md), in particular the addition formulas, and the [exponential function](exponential-and-logarithmic-functions.md).

## Definition and arithmetic

A **complex number** is an expression $z=x+iy$ with $x,y$ real. The number $x=\operatorname{Re}z$ is its real part and $y=\operatorname{Im}z$, also a real number, is its imaginary part. Two complex numbers are equal when both parts are equal. Sums are formed part by part, and products by expanding and replacing $i^2$ with $-1$:

$$
(a+ib)(c+id)=(ac-bd)+i(ad+bc).
$$

To be sure that nothing contradictory has been introduced, one can define complex numbers as pairs $(x,y)$ of real numbers with these two operations, and call $i$ the pair $(0,1)$. The rule then gives $i^2=(-1,0)$, which is the real number $-1$. The commutative, associative and distributive laws can be checked by expanding.

The **conjugate** of $z=x+iy$ is $\bar z=x-iy$, and the **modulus** is $|z|=\sqrt{x^2+y^2}$, the distance from the origin. They are linked by

$$
z\bar z=(x+iy)(x-iy)=x^2+y^2=|z|^2 .
$$

So every $z\ne0$ has an inverse, $1/z=\bar z/|z|^2$, and we can divide. In practice one multiplies numerator and denominator by the conjugate of the denominator, which makes the denominator real. For example

$$
\frac{3+i}{1-2i}=\frac{(3+i)(1+2i)}{(1-2i)(1+2i)}=\frac{1+7i}{5}=0.2+1.4i .
$$

Check: $(1-2i)(0.2+1.4i)=0.2+2.8+(1.4-0.4)i=3+i$.

## Polar form and multiplication

A point other than the origin is fixed by its distance $r>0$ from the origin and an angle $\theta$, counted counterclockwise from the positive real axis:

$$
z=r(\cos\theta+i\sin\theta),\qquad r=|z| .
$$

The angle, in radians, is an **argument** of $z$. It is determined up to multiples of $2\pi$; the value in $(-\pi,\pi]$ is called the principal argument. The number 0 has no argument.

**Proposition.** When two nonzero complex numbers are multiplied, the moduli multiply and the arguments add.

*Proof.* Let $z=r(\cos\theta+i\sin\theta)$ and $w=s(\cos\varphi+i\sin\varphi)$. Expanding the product and using the addition formulas,

$$
\begin{aligned}
zw&=rs\left[(\cos\theta\cos\varphi-\sin\theta\sin\varphi)+i(\sin\theta\cos\varphi+\cos\theta\sin\varphi)\right]\\
&=rs\left[\cos(\theta+\varphi)+i\sin(\theta+\varphi)\right]. \qquad\square
\end{aligned}
$$

Multiplication by $i$, whose modulus is 1 and argument $\pi/2$, is a rotation by a right angle. Doing it twice is a half turn, that is, multiplication by $-1$: this is the geometric meaning of $i^2=-1$.

Addition, by contrast, is simple in the form $x+iy$ and awkward in polar form. Choosing the form that suits the operation saves most of the work: parts for sums, modulus and argument for products, powers and roots.

## Euler's formula

The function $\cos\theta+i\sin\theta$ turns sums of angles into products, just as an exponential does. This suggests the definition, for real $x$ and $y$,

$$
e^{x+iy}=e^x(\cos y+i\sin y),
$$

which for $x=0$ is **Euler's formula**, $e^{i\theta}=\cos\theta+i\sin\theta$. The proposition above, together with $e^xe^{x'}=e^{x+x'}$, shows that $e^{z+w}=e^ze^w$ for all complex $z,w$. On this page Euler's formula is therefore a definition, justified by the property it preserves. Another route defines $e^z$ by the power series of the exponential, and the formula then becomes a theorem, obtained by separating the even and odd powers of $i\theta$; see [Taylor series](../series/taylor-series.md).

The polar form becomes $z=re^{i\theta}$. For $\theta=\pi$ we get $e^{i\pi}=-1$. Adding and subtracting the formulas for $\theta$ and $-\theta$ gives

$$
\cos\theta=\frac{e^{i\theta}+e^{-i\theta}}{2},\qquad
\sin\theta=\frac{e^{i\theta}-e^{-i\theta}}{2i}.
$$

For a positive integer $n$, repeated multiplication gives **de Moivre's formula** $(\cos\theta+i\sin\theta)^n=\cos n\theta+i\sin n\theta$.

**Example.** To compute $(1+i)^8$, note that $1+i=\sqrt2\,e^{i\pi/4}$. The eighth power is $(\sqrt2)^8e^{2\pi i}=16$. Check by squaring: $(1+i)^2=2i$, then $(2i)^2=-4$, and $(-4)^2=16$.

## Roots

**Theorem.** Let $w=Re^{i\alpha}$ with $R>0$, and let $n\ge1$ be an integer. The equation $z^n=w$ has exactly $n$ complex solutions,

$$
z_k=\sqrt[n]{R}\;e^{i(\alpha+2\pi k)/n},\qquad k=0,1,\dots,n-1 .
$$

*Proof.* A solution is not zero, so write $z=re^{i\theta}$. Then $z^n=r^ne^{in\theta}$. Two nonzero numbers in polar form are equal exactly when their moduli are equal and their arguments differ by a multiple of $2\pi$. Hence $r^n=R$, which has the single positive solution $r=\sqrt[n]{R}$, and $n\theta=\alpha+2\pi k$ for some integer $k$. Two integers $k$ and $k'$ give the same $z$ exactly when $2\pi(k-k')/n$ is a multiple of $2\pi$, that is, when $n$ divides $k-k'$. So the values $k=0,\dots,n-1$ give all the solutions, each once. $\square$

The solutions are equally spaced on a circle, and for $n\ge3$ they are the vertices of a regular polygon. For $w=1$ they are the **$n$-th roots of unity**, the powers $1,\omega,\dots,\omega^{n-1}$ of $\omega=e^{2\pi i/n}$. For $n\ge2$ their sum $S$ is zero: multiplying by $\omega$ only permutes them, so $\omega S=S$, and $\omega\ne1$ forces $S=0$.

![Left: the six sixth roots of unity, vertices of a regular hexagon. Right: the three cube roots of $8i$, on the circle of radius 2; the first has argument $\pi/6$, one third of the argument of $8i$, and the others follow at steps of $2\pi/3$.](../../../figures/calculus/functions-and-numbers/complex-roots.svg)

**Example.** Find the cube roots of $8i$. Here $R=8$ and $\alpha=\pi/2$, so the roots have modulus 2 and arguments $\pi/6$, $5\pi/6$ and $3\pi/2$:

$$
z_0=\sqrt3+i,\qquad z_1=-\sqrt3+i,\qquad z_2=-2i .
$$

Check: $(\sqrt3+i)^2=2+2\sqrt3\,i$, and $(2+2\sqrt3\,i)(\sqrt3+i)=2\sqrt3-2\sqrt3+(2+6)i=8i$. The three roots add up to 0, as they should: they are $z_0$ times the three cube roots of unity.

## Common mistakes

- **Using rules for real square roots.** From $\sqrt a\sqrt b=\sqrt{ab}$ with $a=b=-1$ one would get $-1=i\cdot i=\sqrt{1}=1$. The rule holds for $a,b\ge0$ and fails here.
- **Finding the argument from the arctangent alone.** For $z=-1-i$ the quotient $y/x$ is 1 and $\arctan 1=\pi/4$, but $z$ is in the third quadrant and its principal argument is $-3\pi/4$. See [inverse trigonometric functions](inverse-trigonometric-functions.md).
- **Comparing sizes.** A statement such as $z>w$ has no meaning for complex numbers in general. No order is compatible with the arithmetic: in an ordered field nonzero squares are positive, but $i^2=-1$ and $1^2=1$ cannot both be. Moduli can be compared.
- **Adding moduli.** In general $|z+w|\neq|z|+|w|$; one has $|z+w|\le|z|+|w|$. With $z=1$ and $w=i$ the two sides are $\sqrt2$ and 2.

## Where it leads

Every quadratic equation with real coefficients has complex solutions: when the discriminant is negative they are a conjugate pair. Much more is true, since every nonconstant polynomial with complex coefficients has a complex root. This page does not prove it; a proof follows from [Liouville's theorem](../../analysis/complex-analysis/liouville-and-maximum-modulus-theorems.md). Calculus with functions of a complex variable begins with [holomorphic functions](../../analysis/complex-analysis/holomorphic-functions.md).
