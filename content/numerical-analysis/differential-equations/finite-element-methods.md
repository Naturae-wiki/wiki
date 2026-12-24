---
id: numerical-analysis/differential-equations/finite-element-methods
title: Finite element methods
summary: Solving PDEs by expanding in piecewise polynomial functions on a mesh using a weak formulation.
prerequisites: [numerical-analysis/differential-equations/finite-difference-methods]
tags: [numerical-methods, pdes, weak-formulation]
aliases: [metodo degli elementi finiti, elementi finiti, FEM]
references:
  - title: "Finite element method"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Finite_element_method"
    license: "CC-BY-SA-4.0"
    note: "Weak formulation, hat functions, sparse symmetric positive definite stiffness matrix, comparison with finite differences."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

How does a bracket bend, or heat spread through an engine block? The equations are known, but the shape is awkward, and a regular grid does not fit it. The finite element method cuts the body into many small, simple pieces, the *elements*, and assumes that inside each piece the unknown field is something very plain, such as a straight line or a flat facet. The picture to keep in mind is a dome built from flat triangular panels: no panel is curved, but with enough of them the whole is as close to the dome as you like. The mathematics then answers one question: at what height should each corner be placed? This page works in one dimension, where everything can be written out; the same steps carry over to real shapes.

## From the equation to the weak form

Consider the model problem

$$
-u''(x) = f(x) \quad\text{for } 0 < x < 1, \qquad u(0) = u(1) = 0,
$$

where $f$ is a given source and all quantities have been made dimensionless. A field made of straight pieces cannot satisfy this equation directly: its second derivative is zero inside each piece and undefined at the joints. The way out is to ask for less. Multiply by any **test function** $v(x)$ that vanishes at both ends, integrate, and then integrate by parts:

$$
\int_0^1 f\,v\,\dd x = -\int_0^1 u''v\,\dd x = -\big[u'v\big]_0^1 + \int_0^1 u'v'\,\dd x .
$$

The boundary term is zero because $v(0) = v(1) = 0$. What remains is the **weak form**: find $u$, zero at both ends, such that

$$
\int_0^1 u'v'\,\dd x = \int_0^1 f\,v\,\dd x \qquad\text{for every test function } v .
$$

Only first derivatives appear, so functions with corners are allowed. If $u$ is smooth, the steps can be reversed and the original equation returns.

## Galerkin's method with hat functions

Choose nodes $0 = x_0 < x_1 < \dots < x_{N+1} = 1$. The **hat function** $\varphi_j(x)$ is $1$ at node $x_j$, $0$ at every other node, and linear in between. Any continuous function made of straight pieces and vanishing at the ends is a sum

$$
u_h(x) = \sum_{j=1}^N u_j\,\varphi_j(x),
$$

and the coefficient $u_j$ is simply its value at node $j$. *Galerkin's method* demands the weak form not for every $v$, which $N$ numbers cannot satisfy, but for the $N$ hats. Putting $v = \varphi_i$ gives

$$
\sum_{j=1}^N K_{ij}\,u_j = F_i, \qquad K_{ij} = \int_0^1\varphi_i'\varphi_j'\,\dd x, \qquad F_i = \int_0^1 f\,\varphi_i\,\dd x .
$$

The differential equation has become a linear system. $K$ is called the **stiffness matrix** and $F$ the *load vector*, names inherited from structural engineering.

On a uniform mesh of spacing $h$, the slope of a hat is $+1/h$ on its left element and $-1/h$ on its right one. Hence

$$
K_{ii} = \frac{1}{h^2}\,h + \frac{1}{h^2}\,h = \frac2h, \qquad K_{i,i\pm1} = -\frac{1}{h^2}\,h = -\frac1h,
$$

and all other entries vanish because the hats do not overlap. $K$ is symmetric and *sparse*. It is also positive definite: $\sum_{ij}u_iK_{ij}u_j = \int u_h'^2\,\dd x$ is positive unless $u_h$ is constant, and the constant can only be zero. So the system always has exactly one solution, found with the tools of [numerical linear algebra](../core-algorithms/numerical-linear-algebra.md).

**Assembly.** Programs do not compute $K$ entry by entry. They visit each element in turn and add its own small matrix to the rows and columns of its two nodes. For an element of length $h_e$ this is

$$
k^{(e)} = \frac{1}{h_e}\begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}.
$$

The elements may all have different lengths, which is why the mesh can be refined just where it is needed. In two dimensions the elements are often triangles, but the loop is the same.

## Worked example: a wall heated from within

A steel wall of thickness $\ell = 0.10\unit{m}$ and conductivity $k = 50\unit{W/(m\,K)}$ produces heat uniformly at a rate $q = 1.0\times10^6\unit{W/m^3}$, with both faces held at the same temperature. The excess temperature $T$ obeys $-k\,T'' = q$. With $x$ measured in units of $\ell$ and $T = (q\ell^2/k)\,u$, this is the model problem with $f = 1$, and the scale is $q\ell^2/k = 10^6\times10^{-2}/50 = 200\unit{K}$.

Take four elements, $h = 0.25$. The area under a hat is $h$, so $F_i = 0.25$ and

$$
4\begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{pmatrix}
\begin{pmatrix} u_1 \\ u_2 \\ u_3 \end{pmatrix} = \begin{pmatrix} 0.25 \\ 0.25 \\ 0.25 \end{pmatrix}.
$$

By symmetry $u_3 = u_1$. The first row gives $2u_1 - u_2 = 0.0625$ and the second $2u_2 - 2u_1 = 0.0625$. Adding them, $u_2 = 0.125$, and then $u_1 = 0.09375$. The temperatures are $18.75$, $25.0$ and $18.75\unit{K}$ above the faces.

![Left: the three hat functions scaled by their nodal values (dashed and dotted), their sum, the finite element solution (thick line with circles), and the exact parabola (thin curve). Right: the error of the finite element solution; it is zero at the nodes, largest in the middle of each element, and four times smaller when the elements are halved.](../../../figures/numerical-analysis/differential-equations/hat-functions-and-error.svg)

The exact solution is $u = x(1-x)/2$, which gives the same values at the nodes. Between them the straight line falls short: at $x = 0.375$ it gives $0.1094$ instead of $0.1172$, or $21.9\unit{K}$ instead of $23.4\unit{K}$. The gap, $0.0078$, equals $h^2|u''|/8$, the largest distance between a parabola and its chord.

## How good is the answer?

Subtract the Galerkin equations from the weak form with $v = \varphi_i$. The error $e = u - u_h$ satisfies

$$
\int_0^1 e'\varphi_i'\,\dd x = 0 \quad\text{for every } i .
$$

This is **Galerkin orthogonality**, and two results follow.

*Best approximation.* Let $w$ be any other combination of hats. Then $u - w = e + (u_h - w)$, and the cross term $\int e'(u_h - w)'\,\dd x$ is zero because $u_h - w$ is itself a sum of hats. So

$$
\int_0^1(u - w)'^2\,\dd x = \int_0^1 e'^2\,\dd x + \int_0^1(u_h - w)'^2\,\dd x \ \ge\ \int_0^1 e'^2\,\dd x .
$$

Measured by the slope, no function made of straight pieces on this mesh does better than $u_h$.

*Exact nodes.* Because $\varphi_i'$ is constant on each element, the orthogonality condition reads $(e_i - e_{i-1})/h - (e_{i+1} - e_i)/h = 0$ on the nodal errors. They must lie on a straight line, and since they vanish at both ends they are all zero. This happens for this one-dimensional problem when the $F_i$ are computed exactly; it is not a general property.

For smooth solutions, elements of polynomial degree $p$ give an error of order $h^p$ in the slope and, typically, $h^{p+1}$ in the value. In the example the root-mean-square slope error is $h/\sqrt{12} = 0.072$, first order, and the largest value error is $h^2/8$, second order.

## Common mistakes and limits

- **Expecting exact nodal values everywhere.** In two or three dimensions, or with a varying coefficient, the nodes carry errors too.
- **Trusting the slope as much as the value.** Heat flux and mechanical stress come from derivatives, which are one order less accurate and jump from element to element.
- **Forgetting the boundary term.** Where $u$ is not prescribed, $v$ need not vanish and $[u'v]$ stays. A given flux enters the load vector there; writing nothing means imposing zero flux.
- **Bad meshes.** Very flat triangles spoil accuracy and make the system hard to solve. Refinement belongs where the solution changes fast, such as near re-entrant corners.
- **One mesh, one answer.** Repeat the computation on a finer mesh; a number that still changes is not converged.
- **Every problem is not Poisson's.** When convection dominates over diffusion, the plain Galerkin method oscillates and needs modification.

**Limiting check.** As $h \to 0$ the chords close on the curve and both errors vanish, as the figure begins to show.

## Connections

The page builds on [finite difference methods](finite-difference-methods.md): on a uniform mesh, $K/h$ is exactly the centred second difference with its sign reversed. The two methods part company on irregular meshes and curved bodies. The symmetric weak form is also the condition that an energy, $\tfrac12\int u'^2\,\dd x - \int fu\,\dd x$, be least, which links the method to the [calculus of variations](../../analysis/variational-and-asymptotic-methods/calculus-of-variations.md). For problems that change in time, finite elements handle space and the schemes of [numerical integration of ODEs](numerical-integration-of-odes.md) handle time. In several dimensions the model problem becomes the [Poisson equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md), and the method is a standard tool for elasticity, heat conduction and electromagnetic fields; [numerical solution of PDEs](../../computational-physics/computational-methods/numerical-solution-of-pdes.md) compares it with its rivals.
