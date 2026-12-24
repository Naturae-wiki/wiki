---
id: real-analysis/metric-spaces/picard-lindelof-theorem
title: "Picard-Lindelöf theorem"
summary: "When a differential equation with an initial value has exactly one solution, and what goes wrong without the Lipschitz condition."
prerequisites: [real-analysis/metric-spaces/contraction-mapping-theorem, differential-equations/ordinary-differential-equations/first-order-odes]
tags: [differential-equations, existence-and-uniqueness, fixed-point]
aliases: [Teorema di Cauchy-Lipschitz, Teorema di Picard-Lindelöf, Teorema di esistenza e unicità locale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Picard's theorem in ch-metric.tex and ch-seq-funcs.tex: statement, integral equation, contraction proof, blow-up example; Peano's theorem in ch-approximate.tex"
---

A first-order differential equation tells a curve which slope to have at each point it passes through. If we also fix the starting point, it seems that the curve has no freedom left: follow the slope, and the path is determined. This intuition is right when the slope does not change too abruptly from one height to the next, and it can fail otherwise. The Picard-Lindelöf theorem makes the condition precise. Its proof turns the equation into a fixed-point problem, so it also gives a sequence of approximations that converge to the solution.

## Statement

Let $x_0,y_0$ be real numbers, let $a,b>0$, and consider the rectangle

$$
R=\{(x,y): |x-x_0|\le a,\ |y-y_0|\le b\}.
$$

Let $F:R\to\mathbb R$ satisfy two hypotheses:

1. $F$ is continuous on $R$;
2. $F$ is **Lipschitz in the second variable**, uniformly in the first: there is a constant $L\geq 0$ such that $|F(x,y)-F(x,z)|\le L|y-z|$ whenever $(x,y)$ and $(x,z)$ lie in $R$.

Let $M>0$ be a number with $|F|\le M$ on $R$; one exists because a continuous function on a closed bounded rectangle is bounded. Put

$$
h=\min\left\{a,\frac bM\right\}.
$$

**Theorem.** On $I=[x_0-h,x_0+h]$ there is exactly one differentiable function $y$ with values in $[y_0-b,y_0+b]$ such that

$$
y'(x)=F(x,y(x)),\qquad y(x_0)=y_0 .
$$

The choice of $h$ has a simple meaning. A curve whose slope is at most $M$ in size moves vertically by at most $Mh\le b$ while $x$ moves by $h$, so it cannot leave the rectangle through the top or the bottom.

In practice the Lipschitz condition is often checked with a derivative. If $\partial F/\partial y$ exists and $|\partial F/\partial y|\le L$ on $R$, the [mean value theorem](../../calculus/derivatives/mean-value-theorem.md) in the variable $y$ gives hypothesis 2.

## From the equation to a fixed point

A continuous function $y:I\to[y_0-b,y_0+b]$ solves the problem if and only if

$$
y(x)=y_0+\int_{x_0}^x F(t,y(t))\,\dd t\qquad\text{for all }x\in I. \tag{1}
$$

Indeed, if $y$ solves the differential problem, it is continuous, so $y'=F(x,y(x))$ is continuous too, and integrating from $x_0$ to $x$ gives (1). Conversely, if a continuous $y$ satisfies (1), the integrand is continuous, and the [fundamental theorem of calculus](../../calculus/integrals/fundamental-theorem-of-calculus.md) says that the right-hand side is differentiable with derivative $F(x,y(x))$. Setting $x=x_0$ gives $y(x_0)=y_0$.

Equation (1) asks for a function that is left unchanged by the map

$$
(Ty)(x)=y_0+\int_{x_0}^x F(t,y(t))\,\dd t .
$$

This is the setting of the [contraction mapping theorem](./contraction-mapping-theorem.md): on a non-empty complete metric space, a map that shrinks distances by a fixed factor $q<1$ has exactly one fixed point.

## Proof

**The space.** Let $Y$ be the set of continuous functions $I\to[y_0-b,y_0+b]$. It is not empty, since it contains the constant $y_0$. On $Y$ use the weighted distance

$$
d(f,g)=\max_{x\in I}e^{-2L|x-x_0|}\,|f(x)-g(x)| .
$$

The weight lies between $e^{-2Lh}$ and $1$, hence

$$
e^{-2Lh}\max_I|f-g|\le d(f,g)\le\max_I|f-g| .
$$

So convergence, and the Cauchy property, for $d$ mean the same as for the maximum distance, that is, [uniform convergence](./uniform-convergence.md). A uniformly Cauchy sequence of continuous functions has a continuous uniform limit, and the limit still takes values in the closed interval $[y_0-b,y_0+b]$. Therefore $(Y,d)$ is [complete](./complete-metric-spaces.md).

**The map stays in the space.** If $f\in Y$, then $Tf$ is continuous and

$$
|(Tf)(x)-y_0|\le\left|\int_{x_0}^x|F(t,f(t))|\,\dd t\right|\le M|x-x_0|\le Mh\le b ,
$$

so $Tf\in Y$.

**The map is a contraction.** If $L=0$, then $F$ does not depend on $y$, and $Tf$ is the same function for every $f$: it is the unique fixed point. Let $L>0$, let $f,g\in Y$, and take $x\ge x_0$. By the Lipschitz condition and the definition of $d$,

$$
\begin{aligned}
|(Tf)(x)-(Tg)(x)|&\le\int_{x_0}^x L\,|f(t)-g(t)|\,\dd t\\
&\le L\,d(f,g)\int_{x_0}^x e^{2L(t-x_0)}\,\dd t\\
&=\frac{d(f,g)}2\left(e^{2L(x-x_0)}-1\right)\le\frac{d(f,g)}2\,e^{2L(x-x_0)} .
\end{aligned}
$$

For $x<x_0$ the same computation with the limits exchanged gives the same bound with $|x-x_0|$. Multiplying by $e^{-2L|x-x_0|}$ and taking the maximum, $d(Tf,Tg)\le\tfrac12 d(f,g)$.

The contraction theorem gives exactly one fixed point in $Y$. A solution with values in $[y_0-b,y_0+b]$ is an element of $Y$ and a fixed point of $T$, so the solution exists and is unique. $\blacksquare$

## Worked example: Picard iterates

The contraction theorem also says that the iterates $y_{n+1}=Ty_n$ converge to the solution. Take

$$
y'=y^2,\qquad y(0)=1 .
$$

Choose $b=1$, so that $0\le y\le2$ and $|F|\le M=4$. Any $a\ge\tfrac14$ gives $h=\tfrac14$. This is the best interval the theorem can offer here, because $b/(1+b)^2$ is largest at $b=1$. Also $|y^2-z^2|=|y+z||y-z|\le4|y-z|$, so $L=4$.

Starting from the constant $y_0(x)=1$,

$$
y_1=1+x,\qquad y_2=1+\int_0^x(1+t)^2\,\dd t=1+x+x^2+\frac{x^3}3 .
$$

The exact solution is $y=1/(1-x)=1+x+x^2+x^3+\cdots$, as substitution confirms. At $x=\tfrac14$ it equals $1.33333$, while $y_1=1.25000$, $y_2=1.31771$ and the next iterate gives $y_3=1.33108$. The errors are about $0.083$, $0.016$ and $0.0023$.

![Picard iterates for $y'=y^2$, $y(0)=1$, and the exact solution. The shaded band is the interval $|x|\le 1/4$ guaranteed by the theorem; the solution lives longer, but blows up at $x=1$.](../../../figures/real-analysis/metric-spaces/picard-iterates.svg)

The example shows why the theorem is local. The function $y^2$ is defined for all $x$ and $y$, yet the solution cannot be continued to $x=1$. The theorem guarantees $|x|\le\tfrac14$, which is a safe interval and not the largest possible one.

## Without the Lipschitz condition

Consider

$$
y'=3\,y^{2/3},\qquad y(0)=0,
$$

where $y^{2/3}=(\sqrt[3]{y})^2$. The right-hand side is continuous everywhere. But for $y>0$

$$
\frac{|F(y)-F(0)|}{|y-0|}=\frac{3y^{2/3}}{y}=\frac3{y^{1/3}},
$$

which grows without bound as $y\to0$: no constant $L$ works near the starting point. Uniqueness does fail. The function $y=0$ is a solution, and so is $y=x^3$, since $3(x^3)^{2/3}=3x^2$. More generally, for any $c\ge0$ the function equal to $0$ for $x\le c$ and to $(x-c)^3$ for $x>c$ is a solution: it rests at zero for as long as it likes and then leaves.

Existence survives, though. *Peano's theorem* says that continuity of $F$ alone is enough for a local solution; the usual proof extracts a limit from approximate solutions by the [Arzelà-Ascoli theorem](./arzela-ascoli-theorem.md).

## Common mistakes and where it leads

- **Reading the condition as necessary.** It is sufficient. The equation $y'=1+\sqrt{|y|}$ with $y(0)=0$ is not Lipschitz at $0$, but its right-hand side is positive, so separating variables determines the solution uniquely.
- **Asking for a Lipschitz condition in $x$.** Continuity in $x$ is enough.
- **Forgetting the word "local".** If $F$ is continuous on $[\alpha,\beta]\times\mathbb R$ and Lipschitz in $y$ with one constant $L$ there, the same proof works on all of $[\alpha,\beta]$, with no rectangle to stay in. This covers the linear [first-order equations](../../differential-equations/ordinary-differential-equations/first-order-odes.md) $y'=p(x)y+q(x)$ with continuous coefficients. The equation $y'=y^2$ has no such global constant.

The proof carries over to vector-valued $y$ if absolute values are replaced by norms. In that form it covers [systems of equations](../../differential-equations/ordinary-differential-equations/linear-systems-of-odes.md), and also equations of higher order, rewritten as systems whose unknowns are the function and its derivatives.
