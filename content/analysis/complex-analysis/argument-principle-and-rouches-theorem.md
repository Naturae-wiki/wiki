---
id: analysis/complex-analysis/argument-principle-and-rouches-theorem
title: "Argument principle and Rouché's theorem"
summary: "Counting zeros and poles by how often the image winds around the origin."
prerequisites: [analysis/complex-analysis/residue-theorem]
tags: [complex-analysis, zeros, winding-number]
aliases: ["principio dell'argomento", "teorema di Rouché", "indicatore logaritmico"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Guide to Cultivating Complex Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ca"
    license: "CC-BY-SA-4.0"
    note: "ca.tex, subsections The argument principle, Rouché's theorem (including the symmetric inequality) and Hurwitz's theorem: statements and proof ideas"
---

Walk once around a closed curve and watch the value of a function as you go. The value traces a closed curve of its own, which may loop around the origin several times. The number of loops tells you how many zeros the function has inside your path, minus the number of poles, without solving any equation. Because a number of loops is a whole number, it cannot change a little when the function changes a little: it stays the same. That remark is Rouché's theorem, and it lets one count the zeros of a complicated function by counting those of a simple one.

## The argument principle

Let $C$ be a simple closed contour, traversed counterclockwise. Let $f$ be meromorphic on an open set containing $C$ and its interior (holomorphic except for poles), with no zeros and no poles **on** $C$. Let $N$ and $P$ be the numbers of zeros and poles of $f$ inside $C$, each counted with its multiplicity: a double zero counts twice, a triple pole three times. Then

$$
\frac{1}{2\pi i}\oint_C\frac{f'(z)}{f(z)}\,\dd z=N-P .
$$

Both numbers are finite, because zeros and poles are isolated and the closed region bounded by $C$ is compact.

*Proof.* The integrand $f'/f$ is holomorphic wherever $f$ is holomorphic and nonzero, so its singularities inside $C$ are the zeros and poles of $f$. Let $a$ be one of them. Near $a$ we can write

$$
f(z)=(z-a)^m g(z),\qquad g \text{ holomorphic},\ g(a)\neq 0,
$$

with $m>0$ for a zero of multiplicity $m$, and $m<0$ for a pole of order $-m$ (see [Laurent series](laurent-series.md)). Differentiating and dividing,

$$
\frac{f'(z)}{f(z)}=\frac{m(z-a)^{m-1}g(z)+(z-a)^mg'(z)}{(z-a)^mg(z)}=\frac{m}{z-a}+\frac{g'(z)}{g(z)} .
$$

The last term is holomorphic near $a$ because $g(a)\ne0$. So $f'/f$ has a simple pole at $a$ with residue $m$. The [residue theorem](residue-theorem.md) says that the integral divided by $2\pi i$ is the sum of these residues. Zeros contribute their multiplicities, which add up to $N$, and poles contribute minus their orders, which add up to $-P$. $\square$

The same computation with an extra holomorphic factor $h$ gives residues $m\,h(a)$, so that $\frac{1}{2\pi i}\oint_C h\,f'/f\,\dd z$ is the sum of $h$ over the zeros minus the sum over the poles, with multiplicity. With $h(z)=z$, exactly one simple zero and no poles inside, this integral *is* the zero.

## Why it is called the argument principle

Parametrise $C$ by $z(t)$, $a\le t\le b$, and let $w(t)=f(z(t))$ be the image curve. By the chain rule $w'(t)=f'(z(t))\,z'(t)$, so

$$
\oint_C\frac{f'(z)}{f(z)}\,\dd z=\int_a^b\frac{w'(t)}{w(t)}\,\dd t=\oint_{f(C)}\frac{\dd w}{w} .
$$

Since $w$ never vanishes on $C$, one can write $w(t)=\rho(t)e^{i\varphi(t)}$ with $\rho>0$ and $\varphi$ continuous and piecewise differentiable. Then $w'/w=\rho'/\rho+i\varphi'$. The first term integrates to $\ln\rho(b)-\ln\rho(a)=0$ because the image curve is closed. What remains is $i\,[\varphi(b)-\varphi(a)]$. Therefore

$$
N-P=\frac{\varphi(b)-\varphi(a)}{2\pi},
$$

the total change in the argument of $f$ along $C$, measured in full turns: the **winding number** of the image curve about $0$. The function $\varphi$ has to be followed continuously along the curve; the jumps of a fixed branch of the argument, discussed in [branch cuts and Riemann surfaces](branch-cuts-and-riemann-surfaces.md), must not be included.

A quick check: $f(z)=z^2/(z-\tfrac12)$ on the unit circle has $N=2$ and $P=1$, so its image winds once. The simpler $f(z)=z^n$ sends $e^{i\theta}$ to $e^{in\theta}$, which winds $n$ times, and for negative $n$ it winds clockwise.

## Rouché's theorem

**Theorem.** Let $f$ and $g$ be holomorphic on an open set containing a simple closed contour $C$ and its interior. If

$$
|f(z)-g(z)|<|f(z)|+|g(z)|\qquad\text{for every } z\in C,
$$

then $f$ and $g$ have the same number of zeros inside $C$, counted with multiplicity.

*Proof.* If $f$ or $g$ vanished at a point of $C$, the two sides would be equal there; so both are nonzero on $C$. Let $q=g/f$. It is meromorphic, and dividing the hypothesis by $|f|$ gives

$$
|1-q(z)|<1+|q(z)|\qquad (z\in C).
$$

If $q(z)$ were a real number $-s\le 0$, both sides would equal $1+s$. So on $C$ the values of $q$ avoid the half-line $(-\infty,0]$. On the complement of that half-line the principal logarithm $\operatorname{Log}$ is holomorphic. By continuity $q$ avoids the half-line also on a neighbourhood of $C$, and there $\operatorname{Log} q$ is a holomorphic primitive of $q'/q$. The integral of a function with a primitive along a closed curve is zero. Finally, $q'/q=g'/g-f'/f$, so

$$
0=\frac{1}{2\pi i}\oint_C\frac{q'}{q}\,\dd z=\frac{1}{2\pi i}\oint_C\frac{g'}{g}\,\dd z-\frac{1}{2\pi i}\oint_C\frac{f'}{f}\,\dd z=N_g-N_f .\qquad\square
$$

In practice one often verifies the stronger condition $|f-g|<|f|$ on $C$. It has a well-known picture: $f(z)$ is a person walking around a tree at the origin, $g(z)$ is a dog on a lead shorter than the distance from person to tree. The dog must go around the tree as many times as the person.

## Worked example: locating the roots of a quartic

Let $p(z)=z^4-6z+3$. How many roots lie in the ring $1<|z|<2$?

**On $|z|=2$** compare with $f(z)=z^4$. Here $|f|=16$, while

$$
|p(z)-f(z)|=|-6z+3|\le 12+3=15<16 .
$$

So $p$ has as many zeros in $|z|<2$ as $z^4$, namely $4$.

**On $|z|=1$** the largest term is another one. Take $f(z)=-6z$, with $|f|=6$, and

$$
|p(z)-f(z)|=|z^4+3|\le 4<6 .
$$

So $p$ has exactly one zero in $|z|<1$, and none on the circle. The ring contains the remaining $4-1=3$ roots.

**Check.** The numerical roots are $0.5114$, $1.6044$ and $-1.0579\pm1.5928\,i$; the last two have modulus $1.9121$. One is inside the unit disc and three are in the ring. The integral $\frac{1}{2\pi i}\oint_{|z|=1}z\,p'(z)/p(z)\,\dd z$, computed numerically, gives $0.5114$, the small root itself. The figure shows the images of the two circles: the first winds around the origin once, the second four times.

![Images under $p(z)=z^4-6z+3$ of the circles $|z|=1$ (left, one turn about the origin) and $|z|=2$ (right, four turns); the dot is the origin](../../../figures/analysis/complex-analysis/argument-principle-winding.svg)

## Common mistakes

- **Weakening the strict inequality.** Take $f(z)=z$ and $g(z)=z-2$ on the unit circle. Then $|f-g|=2\le 1+|z-2|$, with equality at the single point $z=1$. Yet $f$ has one zero inside and $g$ has none.
- **Checking the inequality inside.** It is required on the curve; inside, it must fail at any point where $f$ or $g$ vanishes.
- **Ignoring multiplicity or poles.** The integral gives $N-P$. The value $0$ does not mean that there are no zeros: $(z-\tfrac12)/(z+\tfrac12)$ on the unit circle has one zero and one pole inside.
- **Expecting real roots.** The theorem counts complex zeros and says nothing about whether they are real.

## Where it leads

Comparing $a_nz^n+\dots+a_0$ with its leading term on a large circle gives another proof that a polynomial of degree $n$ has $n$ roots, a sharper form of the consequence of [Liouville's theorem](liouville-and-maximum-modulus-theorems.md). Applied to a sequence of holomorphic functions converging uniformly, on an open set containing $C$ and its interior, to a limit without zeros on $C$, Rouché's theorem shows that the number of zeros inside is eventually that of the limit (*Hurwitz's theorem*). In particular, simple roots of a polynomial move continuously with its coefficients.
