---
id: optimisation/convex-optimisation/conjugate-gradient-method
title: "Conjugate gradient method"
summary: "Minimising a quadratic, or solving a linear system, in at most as many steps as unknowns."
prerequisites: [machine-learning/learning-foundations/gradient-descent, algebra/linear-algebra/gram-schmidt-process]
tags: [optimisation, linear-algebra, numerical-methods]
aliases: [metodo del gradiente coniugato, gradienti coniugati]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Conjugate gradient method"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Conjugate_gradient_method"
    license: "CC-BY-SA-4.0"
    note: "Checked in words: the problem, conjugacy, termination in at most n steps, role of the condition number, preconditioning, rounding. The formulas are derived on the page."
---

In a long narrow valley, steepest descent zigzags: each step partly undoes the work of the previous ones. It would be better to choose directions that do not interfere, so that once we have minimised along a direction we never need to correct along it again. For a quadratic function such directions exist, and they are orthogonal in a geometry adapted to the function. The conjugate gradient method builds them on the way, one per step, from the present gradient and the last direction. With $n$ unknowns there is room for only $n$ such directions, so in exact arithmetic the method finishes in at most $n$ steps.

## The problem and the right notion of orthogonality

Let $A$ be a real symmetric $n\times n$ matrix that is positive definite, meaning $v^TAv > 0$ for every $v \ne 0$, and let $b \in \mathbb{R}^n$. Consider the [quadratic function](../../algebra/linear-algebra/quadratic-forms.md)

$$
\varphi(x) = \tfrac12\,x^TAx - b^Tx, \qquad \nabla\varphi(x) = Ax - b .
$$

Let $x^*$ be the solution of $Ax = b$, which is unique because $A$ is invertible. Expanding the square and using $Ax^* = b$,

$$
\varphi(x) - \varphi(x^*) = \tfrac12\,(x - x^*)^TA\,(x - x^*) .
$$

So $x^*$ is also the unique minimum of $\varphi$: minimising the quadratic and solving the linear system are the same problem. The vector $r = b - Ax = -\nabla\varphi(x)$ is called the **residual**. It is the direction of steepest descent, and it vanishes exactly at the solution.

The expression $\langle u, v\rangle_A = u^TAv$ is an inner product, with norm $\|v\|_A = \sqrt{v^TAv}$. Two vectors with $u^TAv = 0$ are called **conjugate**, or $A$-orthogonal. By the formula above, the level surfaces of $\varphi$ are spheres around $x^*$ in this norm.

One could take any basis, make it $A$-orthogonal by the [Gram-Schmidt process](../../algebra/linear-algebra/gram-schmidt-process.md), and minimise along each vector in turn. That would work, but each new vector would have to be corrected against all the previous ones. The merit of the method is that, starting from the residuals, one correction is enough.

## The algorithm

Choose $x_0$ and set $r_0 = b - Ax_0$, $p_0 = r_0$. As long as $r_k \ne 0$, compute

$$
\begin{aligned}
\alpha_k &= \frac{r_k^Tr_k}{p_k^TAp_k}, & x_{k+1} &= x_k + \alpha_kp_k, & r_{k+1} &= r_k - \alpha_kAp_k,\\
\beta_k &= \frac{r_{k+1}^Tr_{k+1}}{r_k^Tr_k}, & p_{k+1} &= r_{k+1} + \beta_kp_k .
\end{aligned}
$$

Each step needs one product of $A$ with a vector, two inner products and a few vector additions. The matrix is not modified, and it need not even be stored, provided that we can compute $Ap$.

## Why it ends in at most $n$ steps

> **Theorem.** As long as the residuals $r_0, \dots, r_k$ are non-zero, they are mutually orthogonal, the directions $p_0, \dots, p_k$ are non-zero and mutually conjugate, and for each $i \le k$ the vectors $r_0,\dots,r_i$ and $p_0,\dots,p_i$ span the same subspace. Consequently $r_j = 0$ for some $j \le n$.

*Proof.* By induction on $k$. For $k = 0$ there is nothing to prove, since $p_0 = r_0$. Assume the statement for $k$, and let $r_{k+1}$ be the next residual.

*The step is defined.* The direction $p_k$ is $r_k$ plus, if $k \ge 1$, a multiple of $p_{k-1}$, which lies in the span of $r_0,\dots,r_{k-1}$ and is orthogonal to $r_k$. So $p_k^Tr_k = r_k^Tr_k > 0$. Then $p_k \ne 0$ and $p_k^TAp_k > 0$.

*Orthogonality of residuals.* If $i < k$, then $r_i$ is a combination of $p_0, \dots, p_i$, all conjugate to $p_k$, so $r_i^Tr_{k+1} = r_i^Tr_k - \alpha_kr_i^TAp_k = 0 - 0$. If $i = k$, conjugacy gives $r_k^TAp_k = (p_k - \beta_{k-1}p_{k-1})^TAp_k = p_k^TAp_k$ (with no $\beta$ term when $k = 0$). Hence $r_k^Tr_{k+1} = r_k^Tr_k - \alpha_kp_k^TAp_k = 0$ by the choice of $\alpha_k$.

*Conjugacy of directions.* From the update of the residual, $Ap_i = (r_i - r_{i+1})/\alpha_i$. For $i \le k$,

$$
p_i^TAp_{k+1} = \frac{(r_i - r_{i+1})^Tr_{k+1}}{\alpha_i} + \beta_k\,p_i^TAp_k .
$$

If $i < k$, both terms vanish. If $i = k$, the first is $-r_{k+1}^Tr_{k+1}/\alpha_k$. The second is $\beta_kp_k^TAp_k = \beta_kr_k^Tr_k/\alpha_k = r_{k+1}^Tr_{k+1}/\alpha_k$. They cancel.

*Spans.* The relation $p_{k+1} = r_{k+1} + \beta_kp_k$ expresses each of $p_{k+1}$, $r_{k+1}$ through the other and $p_k$, so the spans still agree. If $r_{k+1} \neq 0$, the statement holds for $k+1$.

Finally, non-zero orthogonal vectors are linearly independent, and $\mathbb{R}^n$ has no more than $n$ of them. So $r_0,\dots,r_n$ cannot all be non-zero. $\blacksquare$

The iterates are also the best possible of their kind. Let $K_k$ be the span of $p_0,\dots,p_{k-1}$. The residual $r_k = A(x^* - x_k)$ is orthogonal to $K_k$, which says that $x^* - x_k$ is $A$-orthogonal to $K_k$. By Pythagoras' theorem in the inner product $\langle\cdot,\cdot\rangle_A$, for every $w \in K_k$,

$$
\|x^* - (x_k + w)\|_A^2 = \|x^* - x_k\|_A^2 + \|w\|_A^2 .
$$

So $x_k$ minimises $\varphi$ over the whole set $x_0 + K_k$, and not only along the last line.

## A worked example

Take

$$
A = \begin{pmatrix}4 & 1\\ 1 & 3\end{pmatrix}, \qquad b = \begin{pmatrix}1\\2\end{pmatrix}, \qquad x_0 = 0 .
$$

Then $r_0 = p_0 = (1, 2)$, $Ap_0 = (6, 7)$, $p_0^TAp_0 = 20$ and $\alpha_0 = \tfrac5{20} = \tfrac14$. So $x_1 = \big(\tfrac14, \tfrac12\big)$ and $r_1 = (1,2) - \tfrac14(6,7) = \big(-\tfrac12, \tfrac14\big)$, orthogonal to $r_0$ as promised.

Next, $\beta_0 = \tfrac{5/16}{5} = \tfrac1{16}$ and $p_1 = \big(-\tfrac7{16}, \tfrac38\big)$. Conjugacy holds: $(6, 7)\cdot\big(-\tfrac7{16}, \tfrac6{16}\big) = \tfrac{-42+42}{16} = 0$. With $\alpha_1 = \tfrac4{11}$ we get $x_2 = \big(\tfrac1{11}, \tfrac7{11}\big)$.

*Check.* $4\cdot\tfrac1{11} + \tfrac7{11} = 1$ and $\tfrac1{11} + 3\cdot\tfrac7{11} = 2$. Two unknowns, two steps.

![Level curves of the quadratic with coefficients 1 and 10, from the point (10, 1). Steepest descent with the best step each time (blue) zigzags towards the origin. The conjugate gradient method (red) shares its first step and reaches the origin with the second. The vertical axis is stretched.](../../../figures/optimisation/convex-optimisation/conjugate-gradient-against-steepest-descent.svg)

## How fast it is before the end

If $n$ is a million, $n$ steps are far too many, and one hopes to stop much earlier. From the recurrences, $K_k$ is spanned by $r_0, Ar_0, \dots, A^{k-1}r_0$, a so-called Krylov space. Since $r_0 = A(x^* - x_0)$, the errors $x^* - x$ with $x \in x_0 + K_k$ are the vectors $q(A)(x^* - x_0)$, where $q$ is a polynomial of degree at most $k$ with $q(0) = 1$. The matrix $A$ has an orthonormal basis of [eigenvectors](../../algebra/linear-algebra/spectral-theorem.md), with eigenvalues $\lambda_i > 0$. Expanding in it and using the optimality of $x_k$,

$$
\|x^* - x_k\|_A \le \max_i|q(\lambda_i)|\;\|x^* - x_0\|_A \qquad\text{for every such } q .
$$

*Few distinct eigenvalues.* If $A$ has $d$ distinct eigenvalues $\mu_1,\dots,\mu_d$, the polynomial $q(\lambda) = \prod_j(1 - \lambda/\mu_j)$ vanishes at all of them, and the method ends in at most $d$ steps.

*Condition number.* Let $\kappa = \lambda_{\max}/\lambda_{\min} > 1$, and let $T_k$ be the Chebyshev polynomial with $T_k(\cos\theta) = \cos k\theta$. Take

$$
q(\lambda) = \frac{T_k\big(\ell(\lambda)\big)}{T_k(t)}, \qquad \ell(\lambda) = \frac{\lambda_{\max} + \lambda_{\min} - 2\lambda}{\lambda_{\max} - \lambda_{\min}}, \qquad t = \ell(0) = \frac{\kappa+1}{\kappa-1} .
$$

On the eigenvalues $|\ell| \le 1$, so the numerator is at most $1$ in size. For $t > 1$ one has $T_k(t) = \tfrac12\big[(t + \sqrt{t^2-1})^k + (t - \sqrt{t^2-1})^k\big]$, and here $t + \sqrt{t^2-1} = \frac{(\sqrt\kappa+1)^2}{\kappa - 1} = \frac{\sqrt\kappa+1}{\sqrt\kappa-1}$. Therefore

$$
\|x^* - x_k\|_A \le 2\left(\frac{\sqrt\kappa-1}{\sqrt\kappa+1}\right)^k\|x^* - x_0\|_A .
$$

For [gradient descent](../../machine-learning/learning-foundations/gradient-descent.md) with the best fixed step the factor is $(\kappa-1)/(\kappa+1)$. With $\kappa = 100$, reducing the error a thousandfold takes at most 38 steps by the bound above, against 346 by the bound for gradient descent.

## Rounding, preconditioning and common mistakes

Computers do not keep the residuals exactly orthogonal. For the $12\times12$ Hilbert matrix, with entries $1/(i+j-1)$ and an extremely large condition number, a double-precision run with solution $(1,\dots,1)$ still has a root-mean-square error of about $10^{-4}$ after 12 steps. So the method is used as an iterative one, stopped when the residual is small enough, and not as an exact one.

Since $\kappa$ governs the bound, one often replaces the system by an equivalent one with a better spectrum. **Preconditioning** uses a symmetric positive definite matrix $M$ that resembles $A$ and for which $Mz = r$ is cheap to solve.

- *Using it on a matrix that is not symmetric or not positive definite.* For $A$ with rows $(0,1)$ and $(1,0)$ and $b = (1, 0)$, from $x_0 = 0$, we get $p_0^TAp_0 = 0$ and the first step divides by zero.
- *Confusing conjugate with orthogonal.* The residuals are orthogonal, the directions are conjugate. In the example $p_0^Tp_1 = \tfrac5{16} \ne 0$.
- *Judging the error by the residual alone.* When $\kappa$ is large, a small residual can hide a large error.

The method belongs with the other iterative solvers of [numerical linear algebra](../../numerical-analysis/core-algorithms/numerical-linear-algebra.md). Versions for functions that are not quadratic replace $Ap$ by new gradients and a line search, as [quasi-Newton methods](newton-and-quasi-newton-methods.md) do.
