---
id: calculus/functions-and-numbers/functions-and-graphs
title: "Functions and graphs"
summary: "Rules that assign one output to each input, their domain, range, composition, inverse, and how graphs shift and stretch."
prerequisites: [calculus/functions-and-numbers/real-numbers]
tags: [functions, graphs, inverse-function]
aliases: ["Funzioni e grafici", "Funzione inversa", "Dominio e immagine"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Active Prelude to Calculus"
    author: "Matthew Boelkins"
    url: "https://github.com/active-calculus/prep"
    license: "CC-BY-SA-4.0"
    note: "sec-changing-functions-models, sec-changing-transformations, sec-changing-inverse: definition, shifts and stretches, inverse"
---

A function is a dependable machine: feed it an input and it returns one output, and the same input always gives the same output. The area of a square depends on its side in this way, and the temperature at a weather station depends on the time. The graph turns the machine into a picture, with inputs along the horizontal axis and the output read off as a height. Much of calculus consists of reading that picture: where it rises, how steeply, what area lies beneath it. This page fixes the vocabulary, and explains how to combine functions, undo them and move their graphs around.

## Domain, codomain, range and graph

Let $A$ and $B$ be sets. A **function** $f:A\to B$ assigns to each $x\in A$ exactly one element $f(x)\in B$. The set $A$ is the **domain**, and $B$ is the **codomain**. The **range** (or image) is the set of values actually taken,

$$
f(A)=\{f(x):x\in A\}\subseteq B .
$$

In calculus $A$ and $B$ are usually sets of [real numbers](real-numbers.md). The **graph** of $f$ is then the set of points $(x,f(x))$ with $x\in A$ in the plane. Since each input has a single output, a vertical line meets a graph in at most one point. This is the *vertical line test*: the circle $x^2+y^2=1$ is not the graph of a function of $x$, because the line $x=0$ meets it at both $(0,1)$ and $(0,-1)$. Its upper half is the graph of $f(x)=\sqrt{1-x^2}$ on $[-1,1]$.

The domain is part of the function. When only a formula is given, the convention is to take the **natural domain**, all real $x$ for which the formula makes sense. For $f(x)=\sqrt{x-1}/(x-3)$ the root needs $x\ge1$ and the quotient needs $x\neq3$, so the natural domain is $[1,3)\cup(3,\infty)$.

A function need not be given by one formula. The absolute value, equal to $x$ for $x\ge0$ and to $-x$ for $x<0$, is a perfectly good function defined in two pieces.

## Composition

If $f:A\to B$ and $g:B\to C$, the **composition** $g\circ f:A\to C$ applies $f$ first and then $g$:

$$
(g\circ f)(x)=g(f(x)).
$$

Order matters. With $f(x)=x+1$ and $g(x)=x^2$,

$$
(g\circ f)(x)=(x+1)^2,\qquad (f\circ g)(x)=x^2+1 ,
$$

and at $x=2$ these give $9$ and $5$. Composition is associative, however: both $h\circ(g\circ f)$ and $(h\circ g)\circ f$ send $x$ to $h(g(f(x)))$.

If the outputs of $f$ do not all lie in the domain of $g$, restrict $f$ to the inputs for which they do. For $f(x)=1-x^2$ and $g(u)=\sqrt u$, the composition $\sqrt{1-x^2}$ is defined only where $1-x^2\ge0$, that is for $-1\le x\le1$.

## Inverse functions

To undo $f$ we need to recover the input from the output. An **inverse** of $f:A\to B$ is a function $g:B\to A$ with

$$
g(f(x))=x\ \text{ for all }x\in A,\qquad f(g(y))=y\ \text{ for all }y\in B .
$$

Call $f$ **injective** if $f(x_1)=f(x_2)$ implies $x_1=x_2$; **surjective** if its range is all of $B$; **bijective** if it is both.

**Theorem.** A function $f:A\to B$ has an inverse if and only if it is bijective. The inverse is then unique, and is written $f^{-1}$.

**Proof.** Suppose $g$ is an inverse. If $f(x_1)=f(x_2)$, apply $g$ to both sides to get $x_1=x_2$, so $f$ is injective. If $y\in B$, then $y=f(g(y))$ is a value of $f$, so $f$ is surjective.

Conversely, let $f$ be bijective. For each $y\in B$ there is some $x\in A$ with $f(x)=y$, by surjectivity, and there is no other, by injectivity. Define $g(y)$ to be that $x$. Then $f(g(y))=y$ by definition. Moreover $g(f(x))$ is the unique element that $f$ sends to $f(x)$, which is $x$ itself.

For uniqueness, let $g$ and $h$ both be inverses. For every $y\in B$, $g(y)=g(f(h(y)))=h(y)$, using $f(h(y))=y$ first and then $g(f(x))=x$ with $x=h(y)$. $\blacksquare$

For real functions there is a convenient sufficient condition. If $f$ is strictly increasing, meaning that $x_1<x_2$ implies $f(x_1)<f(x_2)$, then different inputs have different outputs, so $f$ is a bijection from its domain onto its range. The same holds for strictly decreasing functions.

The equation $y=f(x)$ says the same as $x=f^{-1}(y)$. So $(a,b)$ lies on the graph of $f$ exactly when $(b,a)$ lies on the graph of $f^{-1}$, and the two graphs are mirror images in the line $y=x$.

**Example.** Let $f(x)=x^2-4x+1$. On all of $\mathbb R$ it is not injective, as $f(0)=f(4)=1$. Completing the square gives $f(x)=(x-2)^2-3$. Restricted to $[2,\infty)$, $f$ is strictly increasing with range $[-3,\infty)$. Solve $y=(x-2)^2-3$ with $x\ge2$: we have $x-2=\sqrt{y+3}$, the nonnegative root, so

$$
f^{-1}(y)=2+\sqrt{y+3},\qquad y\ge-3 .
$$

*Check:* $f(5)=25-20+1=6$ and $f^{-1}(6)=2+\sqrt9=5$. If we drop the restriction, the formula fails: $f(0)=1$, but $2+\sqrt{1+3}=4\neq0$.

## Shifting and stretching graphs

Many graphs are copies of a simpler one. Given $f$ and constants $a\neq0$, $b$, $c$, let

$$
g(x)=a\,f(x-b)+c .
$$

If $(x_0,y_0)$ is on the graph of $f$, then $g(x_0+b)=a\,f(x_0)+c=ay_0+c$. So each point moves according to

$$
(x_0,y_0)\ \longmapsto\ (x_0+b,\ ay_0+c).
$$

The graph is stretched vertically by the factor $|a|$, reflected in the horizontal axis if $a<0$, moved right by $b$ (left if $b<0$) and up by $c$ (down if $c<0$). The vertical stretch comes before the vertical shift.

![Left: the parabola $y=x^2$ and its copy $y=(x-2)^2-3$, moved 2 to the right and 3 down. Right: the increasing half of that copy and its inverse $2+\sqrt{x+3}$ are mirror images in the dashed line $y=x$.](../../../figures/calculus/functions-and-numbers/shifted-parabola-and-inverse.svg)

For instance $g(x)=-2\sqrt{x-1}+3$ comes from $f(x)=\sqrt x$. The points $(0,0)$ and $(4,2)$ go to $(1,3)$ and $(5,-1)$; directly, $g(5)=-2\cdot2+3=-1$.

Factors inside the function act horizontally and in the opposite sense to what one might guess: for $k>0$ the graph of $f(kx)$ is that of $f$ with horizontal distances divided by $k$, because $f(kx)$ reaches the value $f(x_0)$ already at $x=x_0/k$.

Reflections also describe symmetry. A function on a domain symmetric about $0$ is **even** if $f(-x)=f(x)$, so that its graph is symmetric in the vertical axis, and **odd** if $f(-x)=-f(x)$, so that its graph is symmetric about the origin. Thus $x^2$ is even, $x^3$ is odd, and $x^2+x$ is neither.

## Common mistakes and where it leads

- **Reading $f^{-1}(x)$ as $1/f(x)$.** For $f(x)=2x+1$, the inverse is $(x-1)/2$, while the reciprocal is $1/(2x+1)$.
- **Shifting the wrong way.** The graph of $f(x-2)$ lies to the *right* of that of $f$.
- **Misreading a combined change.** Since $f(2x-6)=f(2(x-3))$, the shift after compression is $3$, not $6$.
- **Simplifying away part of the domain.** $x^2/x$ and $x$ agree for $x\neq0$, but they are different functions, since the first is undefined at $0$.
- **Expecting $f(a+b)=f(a)+f(b)$.** For $f(x)=x^2$, $f(1+2)=9$, while $f(1)+f(2)=5$.

The basic families of calculus come next: [Polynomials and rational functions](polynomials-and-rational-functions.md), [Exponential and logarithmic functions](exponential-and-logarithmic-functions.md), which are inverses of each other, and [Trigonometric functions](trigonometric-functions.md), whose inverses need a restricted domain just as the parabola did. How values behave near a point is the subject of [Limits of functions](../limits-and-continuity/limits-of-functions.md). For functions between arbitrary sets, see [Sets, relations and functions](../../discrete-mathematics/logic-and-proof/sets-relations-and-functions.md).
