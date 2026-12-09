---
id: numerical-analysis/differential-equations/finite-element-methods
title: Finite element methods
summary: Solving PDEs by expanding in piecewise polynomial functions on a mesh using a weak formulation.
prerequisites: [numerical-analysis/differential-equations/finite-difference-methods]
tags: [numerical-methods, pdes, weak-formulation]
aliases: [metodo degli elementi finiti, elementi finiti, FEM]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The finite element method (FEM) solves a differential equation by approximating the unknown as a combination of simple piecewise polynomial basis functions on a mesh. Unlike a finite-difference grid, the mesh can be unstructured, which suits complicated geometries.

## Weak formulation

Consider $-u''(x) = f(x)$ on $(0, 1)$ with $u(0) = u(1) = 0$. Multiply by a test function $v$ that also vanishes at the ends and integrate by parts; the boundary terms drop out and

$$
\int_0^1 u'(x)\,v'(x)\,\dd x = \int_0^1 f(x)\,v(x)\,\dd x \quad \text{for all admissible } v
$$

This weak form needs only first derivatives, so $u$ may be less smooth than the original equation demands. For this problem it is equivalent to minimising the energy $\tfrac12\int u'^2\,\dd x - \int f u\,\dd x$.

## Galerkin discretisation

Split $[0,1]$ into elements with nodes $x_0 < x_1 < \dots < x_{N+1}$. Use the hat functions $\varphi_j(x)$, piecewise linear, equal to $1$ at node $x_j$ and $0$ at all other nodes. Write $u \approx \sum_j u_j\varphi_j$ and choose $v = \varphi_i$. The weak form becomes a linear system

$$
\sum_j K_{ij}u_j = F_i, \qquad K_{ij} = \int \varphi_i'\varphi_j'\,\dd x, \qquad F_i = \int f\,\varphi_i\,\dd x
$$

The stiffness matrix $K$ is symmetric, positive definite and sparse, since $K_{ij} = 0$ unless the nodes are neighbours. On a uniform mesh of spacing $h$, the diagonal entries are $2/h$, the off-diagonals $-1/h$. The unknowns $u_j$ are the nodal values, found by the methods of [numerical linear algebra](../core-algorithms/numerical-linear-algebra.md).

**Example.** Take $f = 1$, whose exact solution is $u = x(1-x)/2$. With $h = 0.25$ there are three interior unknowns, $F_i = h\cdot 1 = 0.25$, and

$$
\frac{1}{0.25}\begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{pmatrix}\vec u = \begin{pmatrix} 0.25 \\ 0.25 \\ 0.25 \end{pmatrix} \;\Rightarrow\; \vec u = (0.09375,\ 0.125,\ 0.09375)
$$

These equal the exact values $u(0.25) = 0.09375$ and $u(0.5) = 0.125$ (a special property of one-dimensional linear elements). Between nodes the approximation is linear, so at $x = 0.375$ it gives $0.109375$ versus $0.117188$ exactly, an error of $0.0078 = \tfrac{h^2}{8}|u''|$.

## Error and refinement

For smooth solutions, the energy-norm error of degree-$p$ elements scales as $h^p$ and the error in the function values as $h^{p+1}$. The mesh can be refined locally (h-refinement) where the solution changes quickly, or the polynomial degree raised (p-refinement). In two and three dimensions the elements are triangles, tetrahedra or quadrilaterals, with local basis functions defined on a reference element and mapped to each one. Assembly of $K$ is done element by element, adding each local contribution to the global matrix.

Time-dependent problems are treated by discretising space with FEM and time with an ODE scheme (the method of lines), see [numerical integration of ODEs](numerical-integration-of-odes.md).

**Limiting case.** As $h \to 0$ the hat-function space becomes dense, and the FEM solution converges to the exact weak solution.

## Use in physics

FEM is the standard tool for structural mechanics, heat conduction, electromagnetic fields in complicated geometries and, with suitable basis functions, for solving the Schrödinger equation in molecules and nanostructures.
