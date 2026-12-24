---
id: calculus/multivariable-calculus/total-derivative-and-jacobian
title: "Total derivative and Jacobian matrix"
summary: "The best linear approximation of a map between spaces, and the chain rule as a product of matrices."
prerequisites: [calculus/multivariable-calculus/partial-derivatives, algebra/linear-algebra/matrices]
tags: [multivariable-calculus, differentiability, jacobian, chain-rule]
aliases: [differenziale totale, matrice jacobiana, differenziabilità]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-several-vars-ders.tex: definition of the derivative as a linear map, matrix of partial derivatives, chain rule, continuous partials and differentiability."
---

A smooth curve looks straight under a microscope. In the same way, a smooth map from the plane to the plane, however much it bends large figures, acts on a very small square almost as a linear map: it turns it into something very close to a parallelogram. The total derivative at a point is that linear map, and the Jacobian matrix is the table of numbers that represents it. Seen in this way, the chain rule says something simple: the linear approximation of a composition is the composition of the linear approximations, so the matrices are multiplied.

## Definition

Let $U\subset\mathbb{R}^n$ be open, $f:U\to\mathbb{R}^m$ and $p\in U$. We write points and increments as columns, and $|\cdot|$ for the length of a vector. The map $f$ is **differentiable** at $p$ if there is an $m\times n$ matrix $A$ such that

$$
f(p+h)=f(p)+Ah+r(h),\qquad \lim_{h\to0}\frac{|r(h)|}{|h|}=0 .
$$

The error $r(h)$ must be small not just in itself but in comparison with $|h|$, for increments $h$ in every direction. The linear map $h\mapsto Ah$ is the **total derivative**, or differential, of $f$ at $p$.

**The matrix is unique, and its entries are the partial derivatives.** Take $h=te_j$, where $e_j$ is the $j$-th vector of the standard basis and $t\neq0$ is a number. Then $Ah=tAe_j$ and

$$
\frac{f(p+te_j)-f(p)}{t}=Ae_j+\frac{r(te_j)}{t}\longrightarrow Ae_j\qquad(t\to0),
$$

because $|r(te_j)/t|=|r(te_j)|/|te_j|\to0$. The left side, component by component, is the quotient that defines the [partial derivatives](partial-derivatives.md) with respect to $x_j$. So these exist, and the $j$-th column of $A$ contains them:

$$
A=J_f(p)=\begin{pmatrix}
\dfrac{\partial f_1}{\partial x_1}(p)&\cdots&\dfrac{\partial f_1}{\partial x_n}(p)\\
\vdots&&\vdots\\
\dfrac{\partial f_m}{\partial x_1}(p)&\cdots&\dfrac{\partial f_m}{\partial x_n}(p)
\end{pmatrix}.
$$

This is the **Jacobian matrix**: one row for each component of $f$, one column for each variable. For $m=1$ it is a single row, the components of the [gradient](../../geometry/vector-and-tensor-calculus/gradient.md).

Differentiability implies continuity: as $h\to0$ both $Ah$ and $r(h)$ tend to $0$, so $f(p+h)\to f(p)$.

For a real function of two variables, differentiability at $(a,b)$ means that the graph has a tangent plane, of equation

$$
z=f(a,b)+f_x(a,b)(x-a)+f_y(a,b)(y-b).
$$

For $f(x,y)=x^3y^2-4xy+y$ at $(2,1)$, where $f=1$, $f_x=8$ and $f_y=9$, the plane is $z=1+8(x-2)+9(y-1)$. At $(2.01,1.01)$ it gives $1.17$, while the function is about $1.1734$. The two partial derivatives, each measured along one axis, are enough to predict the change in an oblique direction. This is precisely what differentiability guarantees, and what can fail without it.

## An example with numbers

Let $f(x,y)=(x^2-y^2,\;2xy)$ and $p=(1,\tfrac12)$. Then $f(p)=(0.75,\,1)$ and

$$
J_f(x,y)=\begin{pmatrix}2x&-2y\\2y&2x\end{pmatrix},\qquad
J_f(p)=\begin{pmatrix}2&-1\\1&2\end{pmatrix}.
$$

With $h=(0.1,\,0.2)$ the linear approximation gives $(0.75+0.2-0.2,\;1+0.1+0.4)=(0.75,\,1.5)$. The exact value is $f(1.1,\,0.7)=(0.72,\,1.54)$. The error is $(-0.03,\,0.04)$, of length $0.05$.

Here the error can be computed exactly. Expanding the squares and the product, $r(h)=(h_1^2-h_2^2,\;2h_1h_2)$, whose length is

$$
|r(h)|=\sqrt{(h_1^2-h_2^2)^2+4h_1^2h_2^2}=h_1^2+h_2^2=|h|^2 .
$$

This agrees with $0.01+0.04=0.05$. Therefore $|r(h)|/|h|=|h|\to0$, which proves directly that $f$ is differentiable. Halving the increment divides the error by four.

![A square of side 0.5 with corner at $p=(1,1/2)$ and its image under $f(x,y)=(x^2-y^2,2xy)$, with curved sides, compared with the dashed square given by the linear approximation $f(p)+J_f(p)h$.](../../../figures/calculus/multivariable-calculus/square-and-its-linear-image.svg)

## A practical criterion

Checking the definition each time would be slow. In most cases the following theorem is enough.

**Theorem.** If the partial derivatives of $f$ exist in a neighbourhood of $p$ and are continuous at $p$, then $f$ is differentiable at $p$.

*Proof.* A vector tends to zero exactly when each component does, so we can treat the components one by one and assume $m=1$. We write the proof for $n=2$, with $p=(a,b)$ and $h=(h_1,h_2)$ small. Move first along $x$ and then along $y$:

$$
f(a+h_1,b+h_2)-f(a,b)=\bigl[f(a+h_1,b)-f(a,b)\bigr]+\bigl[f(a+h_1,b+h_2)-f(a+h_1,b)\bigr].
$$

By the one-variable mean value theorem the first bracket is $f_x(\xi,b)\,h_1$ with $\xi$ between $a$ and $a+h_1$, and the second is $f_y(a+h_1,\eta)\,h_2$ with $\eta$ between $b$ and $b+h_2$. Hence

$$
r(h)=\bigl[f_x(\xi,b)-f_x(a,b)\bigr]h_1+\bigl[f_y(a+h_1,\eta)-f_y(a,b)\bigr]h_2 .
$$

Since $|h_1|\le|h|$ and $|h_2|\le|h|$, the quotient $|r(h)|/|h|$ is at most the sum of the absolute values of the two brackets. As $h\to0$ the points $(\xi,b)$ and $(a+h_1,\eta)$ tend to $(a,b)$, and by continuity both brackets tend to $0$. For $n$ variables one moves along the axes in $n$ steps, and the sum has $n$ terms of the same kind. $\blacksquare$

The condition is sufficient, not necessary: the function equal to $x^2\sin(1/x)$ for $x\neq0$ and to $0$ for $x=0$ is differentiable at $0$, although its derivative is not continuous there.

Without continuity, the partial derivatives can mislead. Let $q(x,y)=x^2y/(x^2+y^2)$, with $q(0,0)=0$. It is continuous, and it vanishes on both axes, so both partial derivatives at the origin are $0$ and the only candidate is $A=0$. But for $h=(t,t)$ with $t>0$ we get $q=t/2$ and $|h|=t\sqrt2$, so $|r(h)|/|h|=1/(2\sqrt2)\approx0.354$, which does not tend to $0$. This function is not differentiable at the origin.

## The chain rule

**Theorem.** Let $U\subset\mathbb{R}^n$ and $V\subset\mathbb{R}^m$ be open, let $f:U\to V$ be differentiable at $p$, and let $g:V\to\mathbb{R}^k$ be differentiable at $q=f(p)$. Then $g\circ f$ is differentiable at $p$ and

$$
J_{g\circ f}(p)=J_g\bigl(f(p)\bigr)\,J_f(p),
$$

a [product of matrices](../../algebra/linear-algebra/matrices.md) of sizes $k\times m$ and $m\times n$.

*Proof.* Let $A=J_f(p)$ and $B=J_g(q)$. Write $f(p+h)=q+w$ with $w=Ah+r(h)$, and $g(q+w)=g(q)+Bw+s(w)$, where $|r(h)|/|h|\to0$, $|s(w)|/|w|\to0$ and $s(0)=0$. Substituting,

$$
g(f(p+h))=g(q)+BAh+Br(h)+s(w).
$$

We must show that $Br(h)+s(w)$ is small compared with $|h|$. For any matrix $M$ there is a constant $\|M\|$ with $|Mv|\le\|M\||v|$ for every $v$; the square root of the sum of the squares of the entries works, by the Cauchy–Schwarz inequality applied to each row. So $|Br(h)|/|h|\le\|B\|\,|r(h)|/|h|\to0$. For the other term, take $h$ so small that $|r(h)|\le|h|$. Then $|w|\le(\|A\|+1)|h|$, and in particular $w\to0$ as $h\to0$. Given $\varepsilon>0$, for $h$ small enough we have $|s(w)|\le\varepsilon|w|\le\varepsilon(\|A\|+1)|h|$, also when $w=0$. Since $\varepsilon$ is arbitrary, $|s(w)|/|h|\to0$. $\blacksquare$

**Check.** With $f$ and $p$ as above and $g(u,v)=u^2+v^2$, we have $J_g=(2u\;\;2v)=(1.5\;\;2)$ at $f(p)$, so

$$
(1.5\;\;2)\begin{pmatrix}2&-1\\1&2\end{pmatrix}=(5\;\;2.5).
$$

Directly, $g(f(x,y))=(x^2-y^2)^2+4x^2y^2=(x^2+y^2)^2$, with derivatives $4x(x^2+y^2)$ and $4y(x^2+y^2)$. At $p$ they are $4\cdot1.25=5$ and $2\cdot1.25=2.5$, as expected.

## Common mistakes and where it leads

- *Writing the Jacobian and assuming differentiability.* The matrix may exist where the linear approximation fails, as $q$ shows.
- *Multiplying in the wrong order.* The outer map goes on the left, and its matrix is evaluated at $f(p)$, not at $p$.
- *Confusing the matrix with its determinant.* Some books call both of them "Jacobian". The determinant makes sense for $m=n$ only.

When the Jacobian matrix is square and invertible, a continuously differentiable map can be inverted near the point: this is the subject of the [implicit and inverse function theorems](implicit-and-inverse-function-theorems.md). The absolute value of its determinant is the local area factor (volume factor, for $n\ge3$) in the [change of variables in multiple integrals](change-of-variables-in-multiple-integrals.md). [Backpropagation](../../machine-learning/neural-networks/backpropagation.md), which trains neural networks, is an efficient way to organise the products of the chain rule.
