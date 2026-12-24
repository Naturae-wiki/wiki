---
id: calculus/functions-and-numbers/inequalities
title: "Inequalities"
summary: "Triangle, Cauchy-Schwarz and mean inequalities, and how estimates replace exact values in proofs."
prerequisites: [calculus/functions-and-numbers/real-numbers]
tags: [inequalities, cauchy-schwarz, estimates]
aliases: ["Disuguaglianze", "Disuguaglianza triangolare", "Disuguaglianza di Cauchy-Schwarz"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-real-nums.tex: absolute value, triangle inequality, exercises on Bernoulli and AM-GM (two numbers); ch-metric.tex: Cauchy-Schwarz"
---

In analysis one often cannot, and need not, know a number exactly. It is enough to know that an error is smaller than a tolerance, or that a sum stays below a bound. An inequality is the tool for saying so: it replaces a complicated quantity by a simpler one that is certainly larger, or certainly smaller. Most estimates in a first course rest on very few facts. A square is never negative; a detour is never shorter than the direct way; and a product of positive numbers with a fixed sum is largest when its factors are equal. This page proves the inequalities that make these ideas usable.

## Rules, absolute value and the triangle inequality

The order axioms of the [real numbers](real-numbers.md) give the working rules. Inequalities in the same direction may be added. Multiplying by a positive number preserves an inequality, and multiplying by a negative number reverses it. If $0\le a\le b$ then $a^2\le b^2$, and conversely, for nonnegative $a$ and $b$, $a^2\le b^2$ implies $a\le b$. Finally $x^2\ge0$ for every real $x$, with equality only for $x=0$.

The **absolute value** $|x|$ is $x$ for $x\ge0$ and $-x$ for $x<0$; it is the distance from $x$ to $0$, and $|x-y|$ is the distance between $x$ and $y$. For $c\ge0$,

$$
|x|\le c\quad\Longleftrightarrow\quad -c\le x\le c .
$$

**Triangle inequality.** For all real $x,y$: $|x+y|\le|x|+|y|$.

**Proof.** Add $-|x|\le x\le|x|$ and $-|y|\le y\le|y|$ to get $-(|x|+|y|)\le x+y\le|x|+|y|$, and apply the equivalence above with $c=|x|+|y|$. $\blacksquare$

**Reverse triangle inequality.** For all real $x,y$: $\bigl||x|-|y|\bigr|\le|x-y|$.

**Proof.** From $|x|=|(x-y)+y|\le|x-y|+|y|$ we get $|x|-|y|\le|x-y|$. Exchanging $x$ and $y$ gives $|y|-|x|\le|x-y|$. Together these are the claim. $\blacksquare$

The first inequality bounds a sum from above; the second bounds a difference from below, which is what one needs to keep a denominator away from zero.

## The Cauchy-Schwarz inequality

**Theorem.** For real numbers $x_1,\dots,x_n$ and $y_1,\dots,y_n$,

$$
\left(\sum_{k=1}^nx_ky_k\right)^2\le\left(\sum_{k=1}^nx_k^2\right)\left(\sum_{k=1}^ny_k^2\right).
$$

Equality holds exactly when the two lists are proportional, that is, when $x_ky_l=x_ly_k$ for all $k,l$.

**Proof.** A sum of squares is nonnegative. Expanding, we find

$$
\begin{aligned}
0&\le\sum_{k=1}^n\sum_{l=1}^n(x_ky_l-x_ly_k)^2\\
&=\sum_{k,l}x_k^2y_l^2+\sum_{k,l}x_l^2y_k^2-2\sum_{k,l}x_ky_k\,x_ly_l\\
&=2\left(\sum_kx_k^2\right)\left(\sum_ly_l^2\right)-2\left(\sum_kx_ky_k\right)^2 .
\end{aligned}
$$

The first two double sums are equal, since they differ only in the names of the indices. Dividing by $2$ gives the inequality. Equality means that the sum of squares is zero, so each square is zero. $\blacksquare$

*Numbers:* for $(1,2,3)$ and $(4,5,6)$ the left side is $32^2=1024$ and the right side is $14\cdot77=1078$. The gap, $54$, is the sum of $(x_ky_l-x_ly_k)^2$ over the three pairs $k<l$: $9+36+9$.

Geometrically, write $\lVert x\rVert=\sqrt{x_1^2+\dots+x_n^2}$ for the length of a vector. The theorem says that the scalar product is at most the product of the lengths in absolute value. It yields the triangle inequality in $n$ dimensions:

$$
\lVert x+y\rVert^2=\lVert x\rVert^2+2\sum_kx_ky_k+\lVert y\rVert^2\le\lVert x\rVert^2+2\lVert x\rVert\lVert y\rVert+\lVert y\rVert^2=\bigl(\lVert x\rVert+\lVert y\rVert\bigr)^2 ,
$$

so $\lVert x+y\rVert\le\lVert x\rVert+\lVert y\rVert$: one side of a triangle is at most the sum of the other two.

## Bernoulli and the inequality of the means

**Bernoulli's inequality.** If $x\ge-1$ and $n$ is a positive integer, then $(1+x)^n\ge1+nx$.

**Proof.** By induction. For $n=1$ there is equality. If the claim holds for $n$, multiply it by $1+x\ge0$:

$$
(1+x)^{n+1}\ge(1+nx)(1+x)=1+(n+1)x+nx^2\ge1+(n+1)x .\qquad\blacksquare
$$

For $n\ge2$ the last step is strict unless $x=0$, so equality then holds only for $x=0$. The hypothesis on $x$ cannot simply be dropped: for $x=-4$ and $n=3$ the left side is $-27$ and the right side is $-11$.

For positive numbers $a_1,\dots,a_n$, the **arithmetic mean** is $A_n=(a_1+\dots+a_n)/n$ and the **geometric mean** is $G_n=(a_1a_2\cdots a_n)^{1/n}$.

**Theorem (AM-GM).** $G_n\le A_n$, with equality exactly when all the $a_k$ are equal.

**Proof.** By induction we show $a_1a_2\cdots a_n\le A_n^n$. For $n=1$ both sides are $a_1$. Let $n\ge2$ and apply Bernoulli with $1+x=A_n/A_{n-1}>0$:

$$
\left(\frac{A_n}{A_{n-1}}\right)^n\ge1+n\left(\frac{A_n}{A_{n-1}}-1\right)=\frac{nA_n-(n-1)A_{n-1}}{A_{n-1}}=\frac{a_n}{A_{n-1}},
$$

because $nA_n$ is the sum of all $n$ numbers and $(n-1)A_{n-1}$ is the sum of the first $n-1$. Multiply by $A_{n-1}^n$ and use the induction hypothesis:

$$
A_n^n\ge a_n\,A_{n-1}^{n-1}\ge a_n\,(a_1\cdots a_{n-1}).
$$

If equality holds, it holds in both steps. The first gives $A_n=A_{n-1}$, hence $a_n=A_{n-1}$; the second gives, by induction, $a_1=\dots=a_{n-1}$. So all the numbers are equal, and in that case equality clearly holds. $\blacksquare$

For two numbers the statement is $\sqrt{ab}\le(a+b)/2$, which is also the inequality $(\sqrt a-\sqrt b)^2\ge0$ rearranged. The figure shows it in a semicircle.

![A semicircle on a diameter split into $a=4$ and $b=1$. The height at the point of division is $\sqrt{ab}=2$, and it cannot exceed the radius $(a+b)/2=2.5$.](../../../figures/calculus/functions-and-numbers/means-in-a-semicircle.svg)

**Example.** Among rectangles with perimeter $20$, which has the largest area? The sides satisfy $a+b=10$, so $\sqrt{ab}\le5$ and the area is at most $25$, attained only by the square $a=b=5$. A $7\times3$ rectangle has area $21$. No derivative was needed, and the equality case tells us that the bound is reached.

## Estimates at work

**Controlling an error.** Suppose $x$ is known to be $2$ within $0.01$. How far can $x^2$ be from $4$? Write

$$
|x^2-4|=|x-2|\,|x+2|\le|x-2|\bigl(|x-2|+4\bigr)\le0.01\cdot4.01=0.0401 .
$$

The triangle inequality was used in $|x+2|=|(x-2)+4|\le|x-2|+4$. At $x=2.01$ the error is $4.0401-4=0.0401$, so the bound is sharp. The same pattern, with an arbitrary tolerance, proves that $x^2$ is continuous.

**Replacing an awkward expression.** For $n\ge1$,

$$
\sqrt{n+1}-\sqrt n=\frac{(n+1)-n}{\sqrt{n+1}+\sqrt n}<\frac1{2\sqrt n} .
$$

For $n=100$ the exact value is $0.049876$ to six decimals, and the bound is $0.05$. The estimate shows at once that the difference tends to $0$, though both roots grow without bound. Notice the order of the work: first rewrite, so that the cancellation between two nearly equal numbers has been carried out exactly, and only then estimate. Bounding the two roots separately would have thrown the cancellation away and given nothing useful.

To prove $x=0$, it is often easiest to prove $|x|\le\varepsilon$ for every $\varepsilon>0$. If $|x|$ were positive, the choice $\varepsilon=|x|/2$ would give a contradiction.

## Common mistakes and where it leads

- **Multiplying by an unknown sign.** From $1/x<1$ it does not follow that $1<x$: the value $x=-1$ satisfies the first and not the second.
- **Squaring without checking signs.** $-3<2$, but $9>4$.
- **Subtracting inequalities.** From $5<6$ and $1<4$ one cannot conclude $5-1<6-4$.
- **Applying AM-GM to negative numbers.** For $-1$ and $-4$, $\sqrt{ab}=2$, while the mean is $-2.5$.
- **Arguing from the conclusion.** Reducing a claim to something true proves it only if each step can be reversed.
- **Asking too much of a bound.** An estimate that is far from sharp may still be enough. Before refining it, check whether the proof needs a better constant.

These tools carry the definitions in [Limits of sequences](../limits-and-continuity/limits-of-sequences.md) and [Continuity](../limits-and-continuity/continuity.md), and the comparisons in [Convergence tests](../series/convergence-tests.md). The triangle inequality becomes an axiom in [Metric spaces](../../real-analysis/metric-spaces/metric-spaces.md), and Cauchy-Schwarz holds for any [Inner product](../../algebra/linear-algebra/inner-product.md). Inductive proofs like the ones above are explained in [Mathematical induction](../../discrete-mathematics/logic-and-proof/mathematical-induction.md).
