---
id: numerical-analysis/core-algorithms/numerical-linear-algebra
title: Numerical linear algebra
summary: Algorithms for linear systems and eigenvalue problems, such as LU, QR and iterative methods.
prerequisites: [numerical-analysis/core-algorithms/rounding-errors, algebra/linear-algebra/eigenvalues-and-eigenvectors]
tags: [numerical-methods, linear-algebra, matrices]
aliases: [algebra lineare numerica]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Large problems in physics eventually reduce to matrices: solving $A\vec x = \vec b$, or finding the eigenvalues of a Hamiltonian matrix. The algorithms below are the standard answers, and their accuracy is controlled by [rounding errors](rounding-errors.md) through the condition number.

## LU decomposition

Gaussian elimination, if it meets no zero pivot, factors a square matrix as $A = LU$, with $L$ lower triangular (ones on the diagonal) and $U$ upper triangular. Then $A\vec x = \vec b$ is solved in two cheap triangular steps: $L\vec y = \vec b$ by forward substitution, then $U\vec x = \vec y$ by back substitution. The factorisation costs about $\tfrac23 n^3$ operations for an $n\times n$ matrix, each later right-hand side only $O(n^2)$. In practice rows are exchanged so that the largest available pivot is used (partial pivoting), giving $PA = LU$ and avoiding division by small numbers.

**Example.** For $A = \begin{pmatrix} 2 & 1 \\ 4 & 3 \end{pmatrix}$ subtract $2\times$ row 1 from row 2: $L = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$, $U = \begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix}$. For $\vec b = (3, 7)^T$, forward substitution gives $\vec y = (3, 1)$ and back substitution $x_2 = 1$, $x_1 = (3 - 1)/2 = 1$. Check: $2 + 1 = 3$ and $4 + 3 = 7$.

## Conditioning

If $\vec b$ is perturbed by $\delta\vec b$, the relative change in the solution obeys

$$
\frac{\|\delta\vec x\|}{\|\vec x\|} \le \kappa(A)\,\frac{\|\delta\vec b\|}{\|\vec b\|}, \qquad \kappa(A) = \|A\|\,\|A^{-1}\|
$$

For a symmetric matrix, in the 2-norm $\kappa$ is the ratio of the largest to the smallest absolute eigenvalue. With double precision, a system with $\kappa \sim 10^{k}$ loses about $k$ of the $\sim 16$ digits. A singular matrix has $\kappa = \infty$.

## QR and eigenvalue problems

Every matrix factors as $A = QR$ with $Q$ orthogonal ($Q^TQ = 1$) and $R$ upper triangular, built by Householder reflections or Gram-Schmidt. QR is the stable way to solve least-squares problems $\min \|A\vec x - \vec b\|$. Iterating $A_k = Q_kR_k$, $A_{k+1} = R_kQ_k$ (the QR algorithm) converges, when the eigenvalues have distinct absolute values, to a triangular matrix whose diagonal holds the eigenvalues. A real matrix with complex eigenvalues cannot reach that form in real arithmetic, and practical versions add shifts to converge faster and in more cases.

The simplest eigenvalue method is the power iteration: repeated multiplication $\vec v \to A\vec v$, normalised, converges to the eigenvector of the largest-magnitude eigenvalue, provided no other eigenvalue has the same magnitude and the start vector has a component along it, with error shrinking as $|\lambda_2/\lambda_1|^k$.

**Example.** $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ has eigenvalues $3$ and $1$. Starting from $(1,0)$: $(2,1) \to (5,4) \to (14,13)$. The Rayleigh quotient $\vec v^TA\vec v/\vec v^T\vec v$ at $\vec v = (5,4)$ is $122/41 = 2.976$, close to $3$. The error of the vector shrinks by a factor of about $3$ per step, that of the quotient by about $9$.

## Iterative methods

For huge sparse matrices (from [finite-difference methods](../differential-equations/finite-difference-methods.md), say) direct factorisation costs too much memory. Iterations such as Jacobi, Gauss-Seidel and especially the conjugate gradient method for symmetric positive definite $A$ need only matrix-vector products. Conjugate gradients converges in at most $n$ steps in exact arithmetic and in practice in $O(\sqrt\kappa)$ steps to a fixed accuracy. Lanczos and Arnoldi iterations extract extreme eigenvalues of large Hamiltonians the same way.

**Limiting case.** For $A = $ the identity, $\kappa = 1$ and every method is exact in one step.

## Use in physics

Numerical linear algebra diagonalises Hamiltonian matrices in quantum chemistry and condensed matter, fits models by least squares, and solves the large systems from discretised PDEs.
