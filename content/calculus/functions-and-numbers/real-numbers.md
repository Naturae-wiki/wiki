---
id: calculus/functions-and-numbers/real-numbers
title: "Real numbers"
summary: "The complete ordered field behind calculus: rationals, irrationals, suprema and why the number line has no gaps."
prerequisites: []
tags: [real-numbers, supremum, completeness]
aliases: ["Numeri reali", "Estremo superiore", "Assioma di completezza"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-real-nums.tex: least-upper-bound property, square root of 2, Archimedean property, density of the rationals, uncountability"
---

Fractions are enough for every measurement made with a ruler, and yet they are not enough for geometry or calculus. The diagonal of a unit square has a length, and no fraction equals it. If the number line consisted of fractions alone, it would be full of invisible pinholes: a curve could pass from below zero to above zero without ever being zero. The real numbers are the fractions with every pinhole filled. This page says precisely what "filled" means, and shows how that single property produces roots, limits and the picture of a continuous line.

## An ordered field

Start with what the reals share with the rationals. A **field** is a set with addition and multiplication that obey the usual rules: both are commutative and associative, multiplication distributes over addition, there are distinct elements $0$ and $1$, every $x$ has an opposite $-x$, and every $x\neq0$ has a reciprocal $1/x$. The field is **ordered** if it has a relation $<$ such that

- for any $x,y$ exactly one of $x<y$, $x=y$, $y<x$ holds, and $x<y$, $y<z$ imply $x<z$;
- $x<y$ implies $x+z<y+z$ for every $z$;
- $x>0$ and $y>0$ imply $xy>0$.

The rationals $\mathbb Q$, the quotients $m/n$ of integers with $n\neq0$, form an ordered field. So these axioms cannot be what distinguishes the reals. Something is missing from the list, and an old argument shows what.

**There is no rational number whose square is 2.** Suppose $(m/n)^2=2$ with $m/n$ in lowest terms. Then $m^2=2n^2$ is even, so $m$ is even, because the square of an odd number is odd. Write $m=2k$. Then $4k^2=2n^2$, so $n^2=2k^2$ is even and $n$ is even too. Both $m$ and $n$ are divisible by $2$, against the choice of lowest terms.

## Suprema and completeness

Let $A$ be a set of numbers. An **upper bound** of $A$ is a number $b$ with $a\le b$ for every $a\in A$. The **supremum** $\sup A$ is the least upper bound: it is an upper bound, and no smaller number is one. The **infimum** $\inf A$ is the greatest lower bound. If the supremum belongs to $A$, it is the **maximum** of $A$; the supremum need not belong to $A$.

A useful restatement: $s=\sup A$ exactly when $s$ is an upper bound and for every $\varepsilon>0$ there is an $a\in A$ with $a>s-\varepsilon$. The second condition just says that $s-\varepsilon$ is not an upper bound.

> **Completeness.** Every nonempty set of real numbers that is bounded above has a supremum in $\mathbb R$.

The real numbers $\mathbb R$ are an ordered field, containing $\mathbb Q$, that has this property. Such a field exists and is unique up to renaming its elements. We take that theorem as given here; building the reals out of the rationals is the subject of [Construction of the number systems](../../mathematical-logic/set-theory/construction-of-the-number-systems.md).

**Example.** Let $A=\{n/(n+1): n=1,2,3,\dots\}$, that is $\tfrac12,\tfrac23,\tfrac34,\dots$ Every element is below $1$, so $1$ is an upper bound. Given $\varepsilon>0$, the inequality $n/(n+1)>1-\varepsilon$ means $1/(n+1)<\varepsilon$, that is $n>1/\varepsilon-1$. For $\varepsilon=0.01$ we need $n>99$, and indeed $100/101\approx0.9901>0.99$. So $\sup A=1$, although $1$ is not in $A$, and $A$ has no maximum.

## Completeness fills the gap at the square root of 2

**Theorem.** There is exactly one positive real number $r$ with $r^2=2$.

**Proof.** Let $A=\{x\in\mathbb R: x>0,\ x^2<2\}$. It contains $1$, and $2$ is an upper bound, since $x\ge2$ gives $x^2\ge4$. By completeness $r=\sup A$ exists, and $r\ge1$. We rule out the two other possibilities.

*Suppose $r^2<2$.* Choose $h$ with $0<h<1$ and $h<\dfrac{2-r^2}{2r+1}$. Then

$$
(r+h)^2=r^2+h(2r+h)<r^2+h(2r+1)<r^2+(2-r^2)=2 .
$$

So $r+h$ belongs to $A$ and is larger than $r$, which contradicts that $r$ is an upper bound.

*Suppose $r^2>2$.* Put $h=\dfrac{r^2-2}{2r}>0$. Then $r-h=\dfrac r2+\dfrac1r>0$ and

$$
(r-h)^2=r^2-2rh+h^2>r^2-2rh=2 .
$$

If $x\ge r-h$, then $x^2\ge(r-h)^2>2$, so $x\notin A$. Hence $r-h$ is an upper bound of $A$ smaller than $r$, which contradicts that $r$ is the least one.

Therefore $r^2=2$. If $s>0$ also satisfies $s^2=2$, then $s<r$ would give $s^2<r^2$ and $s>r$ would give $s^2>r^2$; so $s=r$. $\blacksquare$

The proof also shows what goes wrong in $\mathbb Q$. The set of positive rationals with square below $2$ is nonempty and bounded above, but it has no rational supremum: both computations work with rational $r$ and rational $h$, so such a supremum would have square $2$. Without completeness the theorem can fail, as it does in $\mathbb Q$.

![Decimal truncations of $\sqrt2$ belong to $A$ and approach it from the left; the numbers one unit larger in the last digit are upper bounds and approach it from the right. The lower line enlarges the shaded part of the upper one.](../../../figures/calculus/functions-and-numbers/square-root-of-two-as-supremum.svg)

## Rationals are everywhere, and still not enough

Two consequences of completeness are used constantly.

**Archimedean property.** For every real $t$ there is a positive integer $n>t$. If not, the set of positive integers would be bounded above and would have a supremum $b$. Since $b-1$ is not an upper bound, some integer $m$ satisfies $m>b-1$. Then $m+1>b$ is also an integer, a contradiction. In particular, $1/n$ is smaller than any prescribed $\varepsilon>0$ once $n>1/\varepsilon$.

**Density of the rationals.** If $x<y$, there is a rational $q$ with $x<q<y$. First let $x\ge0$. Choose an integer $n>1/(y-x)$, and let $m$ be the least positive integer greater than $nx$. Then $m-1\le nx$, so $nx<m\le nx+1<ny$, and $q=m/n$ works. If $x<0<y$, take $q=0$. If $y\le0$, apply the first case to $-y<-x$ and change sign.

*With numbers:* take $x=\sqrt2\approx1.41421$ and $y=1.42$. Here $1/(y-x)\approx172.8$, so $n=173$; then $173\sqrt2\approx244.66$, so $m=245$, and $245/173\approx1.41618$ lies between the two.

Irrational numbers are dense as well: put a nonzero rational $q$ between $x/\sqrt2$ and $y/\sqrt2$, and $q\sqrt2$ is an irrational number between $x$ and $y$. Yet the two kinds are not equally numerous. The rationals can be listed in a sequence, whereas no sequence contains every real number; the comparison of infinite sizes is taken up in [Cardinal numbers](../../mathematical-logic/set-theory/cardinal-numbers.md).

## Common mistakes and where it leads

- **Confusing supremum and maximum.** The interval $(0,1)$ has supremum $1$ and no maximum.
- **Forgetting a hypothesis.** The empty set and sets unbounded above have no supremum in $\mathbb R$. The symbol $\infty$ is not a real number.
- **Thinking that dense means gapless.** The rationals are dense, and still miss $\sqrt2$.
- **Treating a decimal as different from its limit.** $0.999\dots$ is the supremum of $0.9,\ 0.99,\ 0.999,\dots$, and that supremum is $1$: the differences from $1$ are $10^{-n}$, smaller than any $\varepsilon>0$ for large $n$.
- **Assuming that irrationals are closed under arithmetic.** $\sqrt2\cdot\sqrt2=2$ is rational.

Estimates with the order relation are developed in [Inequalities](inequalities.md), and the real line is the stage for [Functions and graphs](functions-and-graphs.md). Completeness is what makes bounded increasing sequences converge in [Limits of sequences](../limits-and-continuity/limits-of-sequences.md), and it is the engine behind the [Intermediate and extreme value theorems](../limits-and-continuity/intermediate-and-extreme-value-theorems.md). The same idea, freed from order, becomes the theory of [Complete metric spaces](../../real-analysis/metric-spaces/complete-metric-spaces.md).
