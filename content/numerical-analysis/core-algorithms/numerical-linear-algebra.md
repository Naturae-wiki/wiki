---
id: numerical-analysis/core-algorithms/numerical-linear-algebra
title: Numerical linear algebra
summary: Algorithms for linear systems and eigenvalue problems, such as LU, QR and iterative methods.
prerequisites: [numerical-analysis/core-algorithms/rounding-errors, algebra/linear-algebra/eigenvalues-and-eigenvectors]
tags: [numerical-methods, linear-algebra, matrices]
aliases: [algebra lineare numerica, calcolo numerico matriciale, metodi numerici per sistemi lineari]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Conjugate gradient method"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Conjugate_gradient_method"
    license: "CC-BY-SA-4.0"
    note: "Attribution to Hestenes and Stiefel (1952); termination in at most n steps in exact arithmetic; convergence speed set by the condition number."
---

Large problems in physics eventually reduce to matrices: solving $A\vec x = \vec b$ for the nodal values of a discretised field, fitting a model to many measurements, or finding the eigenvalues of a Hamiltonian matrix. Numerical linear algebra is the craft of doing this with a computer that rounds every operation. Two questions run through the whole subject. How much work does an algorithm need as the size $n$ grows? And how much do the unavoidable [rounding errors](rounding-errors.md) spoil the answer? The second question splits into a property of the *problem* (its condition number) and a property of the *algorithm* (its stability), and keeping the two apart is most of the art.

## LU decomposition and Gaussian elimination

Gaussian elimination subtracts multiples of one row from the rows below it until the matrix is upper triangular. Each step is multiplication on the left by a lower triangular matrix with ones on its diagonal, and the product of those matrices is again lower triangular. If no pivot is zero, recording the multipliers therefore factors a square matrix as $A = LU$, with $L$ lower triangular (ones on the diagonal, the multipliers $\ell_{ik}$ below it) and $U$ upper triangular. Then $A\vec x = \vec b$ is solved in two cheap steps: $L\vec y = \vec b$ by forward substitution, then $U\vec x = \vec y$ by back substitution.

**Cost.** At elimination step $k$ every entry of the remaining $(n-k)\times(n-k)$ block is updated with one multiplication and one subtraction, so the total is

$$
\sum_{k=1}^{n-1} 2(n-k)^2 \approx \frac23 n^3
$$

floating-point operations. Each triangular solve costs about $n^2$, so once $A$ is factored every further right-hand side is cheap. For $n = 1000$ the exact sum is $0.9985$ times $\tfrac23 n^3$, about $6.7\times10^8$ operations. If $A$ is symmetric positive definite the Cholesky factorisation $A = R^TR$ does the same job in about $\tfrac13 n^3$.

**Example.** For $A = \begin{pmatrix} 2 & 1 \\ 4 & 3 \end{pmatrix}$ subtract $2\times$ row 1 from row 2: $L = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$, $U = \begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix}$. For $\vec b = (3, 7)^T$, forward substitution gives $\vec y = (3, 1)$ and back substitution $x_2 = 1$, $x_1 = (3 - 1)/2 = 1$. Check: $2 + 1 = 3$ and $4 + 3 = 7$.

**Why pivoting is needed.** Take $A = \begin{pmatrix} \varepsilon & 1 \\ 1 & 1 \end{pmatrix}$ with $\varepsilon = 10^{-20}$ and $\vec b = (1, 2)^T$, whose solution is very close to $(1, 1)$. Eliminating without exchanging rows uses the multiplier $1/\varepsilon = 10^{20}$, so in double precision $u_{22} = 1 - 10^{20}$ rounds to $-10^{20}$ and the right-hand side $2 - 10^{20}$ also rounds to $-10^{20}$. Then $x_2 = 1$ and $x_1 = (1 - x_2)/\varepsilon = 0$: the first component is completely wrong, although the matrix is perfectly well conditioned. Exchanging the two rows first, so that the largest available entry in the column is the pivot, keeps every multiplier at most $1$ in size and gives $(1, 1)$. This is partial pivoting, written $PA = LU$ with $P$ a permutation matrix, and it is what the standard library routines for general dense systems do.

## Conditioning and stability

If $\vec b$ is perturbed by $\delta\vec b$, the solution changes by $\delta\vec x = A^{-1}\delta\vec b$. Using $\|\delta\vec x\| \le \|A^{-1}\|\,\|\delta\vec b\|$ and $\|\vec b\| \le \|A\|\,\|\vec x\|$ and dividing,

$$
\frac{\|\delta\vec x\|}{\|\vec x\|} \le \kappa(A)\,\frac{\|\delta\vec b\|}{\|\vec b\|}, \qquad \kappa(A) = \|A\|\,\|A^{-1}\| \ge 1 .
$$

The condition number $\kappa$ is dimensionless and does not change if $A$ is multiplied by a constant. In the 2-norm it is the ratio of the largest to the smallest singular value; for a symmetric matrix that is the ratio of the largest to the smallest absolute eigenvalue. A singular matrix has $\kappa = \infty$. A rule of thumb follows: with double precision ($u \approx 1.1\times10^{-16}$), a system with $\kappa \sim 10^k$ can lose about $k$ of the roughly $16$ significant digits, whatever algorithm is used.

Stability is the algorithm's side. Gaussian elimination with partial pivoting is *backward stable* in practice: the computed $\hat{\vec x}$ solves exactly a system $(A + \delta A)\hat{\vec x} = \vec b$ with $\|\delta A\|/\|A\|$ a modest multiple of $u$. The forward error is then at most about $\kappa u$, and nothing better can be expected from data stored in floating point.

**Example (Hilbert matrix).** The matrix $H_{ij} = 1/(i + j - 1)$ is notoriously ill conditioned: $\kappa_2 \approx 4.8\times10^5$ for $n = 5$ and $1.6\times10^{13}$ for $n = 10$. Choosing $\vec x = (1, \dots, 1)$ for $n = 10$, computing $\vec b = H\vec x$ and solving back with LU gives a relative error of $1.2\times10^{-5}$ in $\vec x$, while the relative residual $\|H\hat{\vec x} - \vec b\|/\|\vec b\|$ is $1.6\times10^{-16}$. The residual is at the level of rounding (backward stability); the error is large because $\kappa u \approx 2\times10^{-3}$ allows it to be.

## QR, least squares and eigenvalues

Every matrix factors as $A = QR$ with $Q$ orthogonal ($Q^TQ = 1$, see *[Hermitian, unitary and orthogonal matrices](../../algebra/linear-algebra/hermitian-unitary-orthogonal-matrices.md)*) and $R$ upper triangular, built by Householder reflections, Givens rotations or Gram-Schmidt. Orthogonal matrices preserve the 2-norm, so they never amplify errors; this is why QR is the stable tool for the overdetermined least-squares problem $\min_{\vec x} \|A\vec x - \vec b\|$, where $A$ is $m\times n$ with $m > n$. Writing $A = QR$ reduces it to the triangular system $R\vec x = Q^T\vec b$.

The textbook alternative is the normal equations $A^TA\vec x = A^T\vec b$, which express that the residual is orthogonal to the columns of $A$. **Example.** Fitting $y = c_0 + c_1 t$ to the points $(0, 1)$, $(1, 3)$, $(2, 4)$, $(3, 6)$ gives $A^TA = \begin{pmatrix} 4 & 6 \\ 6 & 14 \end{pmatrix}$ and $A^T\vec y = (14, 29)^T$, so $c_0 = 1.1$, $c_1 = 1.6$. The residuals are $(-0.1, 0.3, -0.3, 0.1)$; each column of $A$ is orthogonal to them, as a check confirms ($-0.1 + 0.3 - 0.3 + 0.1 = 0$ and $0.3 - 0.6 + 0.3 = 0$). For such a small, well-conditioned problem either route works. But $\kappa(A^TA) = \kappa(A)^2$, so forming $A^TA$ squares the condition number. Fitting a degree-7 polynomial to 20 equally spaced points in $[0, 1]$ in the monomial basis gives $\kappa(A) \approx 1.1\times10^5$ and $\kappa(A^TA) \approx 1.1\times10^{10}$; with exact coefficients all equal to $1$, the normal equations recover them with an error of $2.6\times10^{-7}$ and QR with $2.3\times10^{-12}$.

For eigenvalues the simplest method is the power iteration: repeated multiplication $\vec v \to A\vec v$, normalised, converges to the eigenvector of the largest-magnitude eigenvalue, with error shrinking as $|\lambda_2/\lambda_1|^k$, provided no other eigenvalue has the same magnitude and the start vector has a component along that eigenvector. **Example.** $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ has eigenvalues $3$ and $1$. Starting from $(1,0)$: $(2,1) \to (5,4) \to (14,13)$. The Rayleigh quotient $\vec v^TA\vec v/\vec v^T\vec v$ at $\vec v = (5,4)$ is $122/41 = 2.976$, close to $3$, and the ratio $1/3$ fixes the convergence rate. The workhorse for all eigenvalues of a dense matrix is the QR algorithm: factor $A_k = Q_kR_k$ and set $A_{k+1} = R_kQ_k = Q_k^TA_kQ_k$. Each step is a similarity transformation, so the eigenvalues are unchanged, while the matrix converges, when the eigenvalues have distinct absolute values, to triangular form with the eigenvalues on the diagonal. Library versions first reduce $A$ to Hessenberg (or, for symmetric matrices, tridiagonal) form and add shifts, for a total cost of order $n^3$.

## Iterative methods for large sparse systems

For the huge sparse matrices from [finite-difference methods](../differential-equations/finite-difference-methods.md) or [finite-element methods](../differential-equations/finite-element-methods.md), factorisation fills in zeros and costs too much memory. Iterative methods need only matrix-vector products. Jacobi and Gauss-Seidel split $A$ into its diagonal and off-diagonal parts and iterate; they converge when the iteration matrix has spectral radius below one, but for discretised PDEs that radius is close to one. The conjugate gradient method (Hestenes and Stiefel, 1952) for symmetric positive definite $A$ instead builds the best approximation, in the energy norm $\|\vec e\|_A = \sqrt{\vec e^TA\vec e}$, from the Krylov space spanned by $\vec b, A\vec b, A^2\vec b, \dots$. In exact arithmetic it terminates in at most $n$ steps, and its error obeys

$$
\|\vec x_k - \vec x\|_A \le 2\left(\frac{\sqrt\kappa - 1}{\sqrt\kappa + 1}\right)^{k}\|\vec x_0 - \vec x\|_A ,
$$

so the number of steps to a fixed accuracy grows like $\sqrt\kappa$. Lanczos and Arnoldi iterations extract extreme eigenvalues of large Hamiltonians from the same Krylov spaces.

![Relative error against iteration number for Jacobi, Gauss-Seidel and conjugate gradients on the 60 by 60 one-dimensional Poisson matrix, with the conjugate-gradient error bound](../../../figures/numerical-analysis/core-algorithms/iterative-solvers-convergence.svg)

The figure solves the $60\times60$ tridiagonal matrix with $2$ on the diagonal and $-1$ beside it (the discrete second derivative with its sign reversed, $\kappa \approx 1.5\times10^3$) with a random right-hand side. After 60 iterations Jacobi and Gauss-Seidel have reduced the error only to $0.71$ and $0.66$ of its initial size, while conjugate gradients stays below the bound $2q^k$ with $q = 0.950$ and then, at $k = n = 60$, drops to the rounding level $9\times10^{-15}$.

**Limiting cases.** For $A$ the identity, $\kappa = 1$, the bound is zero after one step and every method is exact at once. For a singular $A$, $\kappa = \infty$, the bound gives no decrease at all.

## Common mistakes

- **Computing $A^{-1}$ to solve a system.** Forming the inverse costs about three times as much as LU and is less accurate; solve with the factorisation instead.
- **Judging near-singularity by the determinant.** $\det(0.1\cdot 1_{100}) = 10^{-100}$, yet that matrix has $\kappa = 1$. The condition number, not the determinant, measures closeness to singularity.
- **Confusing a small residual with a small error.** The Hilbert example has a residual at rounding level and an error eleven orders of magnitude larger.
- **Using the normal equations or classical Gram-Schmidt for ill-conditioned fits.** Both lose accuracy that Householder QR keeps.
- **Expecting monotone residuals from conjugate gradients.** CG minimises the energy-norm error; the residual itself can rise for a few steps.

## Use in physics

Numerical linear algebra diagonalises Hamiltonian matrices in quantum chemistry and condensed matter (the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md) guarantees real eigenvalues and orthogonal eigenvectors that the symmetric algorithms exploit), finds the [normal modes](../../mechanics/oscillations/normal-modes.md) of coupled oscillators, fits models by least squares, and solves the large systems from discretised PDEs such as the [Laplace and Poisson equations](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md). The *[Fast Fourier transform](fast-fourier-transform.md)* is itself a factorisation of one special dense matrix into sparse ones, *[Interpolation](interpolation.md)* by cubic splines leads to a tridiagonal system solved in $O(n)$ operations, and the nodes of Gaussian *[Numerical quadrature](numerical-quadrature.md)* can be computed as the eigenvalues of a symmetric tridiagonal matrix.
