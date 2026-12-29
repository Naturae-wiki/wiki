---
id: optimisation/convex-optimisation/newton-and-quasi-newton-methods
title: "Newton and quasi-Newton methods"
summary: "Minimising with second derivatives or an estimate of them, their fast local convergence and line search."
prerequisites: [machine-learning/learning-foundations/gradient-descent, calculus/multivariable-calculus/extrema-of-functions-of-several-variables]
tags: [optimisation, numerical-methods, convexity]
aliases: [metodo di Newton per la minimizzazione, metodi quasi-Newton, metodo BFGS]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Quasi-Newton method"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Quasi-Newton_method"
    license: "CC-BY-SA-4.0"
    note: "Checked in words: quadratic model, secant equation, positive definiteness of BFGS, termination in n steps on quadratics. The formulas are derived or verified on the page."
---

Gradient descent knows the slope under its feet and nothing about how the slope changes. Newton's method also measures the curvature. It replaces the function near the present point by the quadratic that fits it best there, jumps to the lowest point of that quadratic, and starts again. Close to a minimum a smooth function looks very much like its quadratic model, so the jumps become extraordinarily accurate. Far away the model may be poor, and a safeguard is needed. Quasi-Newton methods keep most of the speed without computing second derivatives: they infer the curvature from the way the gradient changed during the previous steps.

## The Newton step

Let $f:\mathbb{R}^n\to\mathbb{R}$ be twice continuously differentiable, with gradient $\nabla f(x)$ and Hessian matrix $H(x)$. The [second-order approximation](../../calculus/multivariable-calculus/extrema-of-functions-of-several-variables.md) at $x$ is

$$
f(x + p) \approx q(p) = f(x) + \nabla f(x)^T p + \tfrac12\, p^T H(x)\, p .
$$

If $H(x)$ is positive definite, $q$ has a unique minimum, found by setting its gradient $\nabla f(x) + H(x)p$ to zero. The **Newton step** and the iteration are

$$
p = -H(x)^{-1}\nabla f(x), \qquad x_{k+1} = x_k - H(x_k)^{-1}\nabla f(x_k).
$$

In practice one solves the linear system $H(x_k)p = -\nabla f(x_k)$ and does not form the inverse. The iteration is [Newton's method for equations](../../numerical-analysis/core-algorithms/root-finding.md) applied to $\nabla f(x) = 0$. That is also its weakness: it looks for critical points of any kind, and where $H$ is not positive definite it may head for a saddle or a maximum.

On a quadratic function with positive definite Hessian the model is exact, and one step reaches the minimum from anywhere. No choice of scale is involved, whereas the speed of [gradient descent](../../machine-learning/learning-foundations/gradient-descent.md) depends on how elongated the bowl is.

## Quadratic convergence near a minimum

Below, $\|\cdot\|$ is the Euclidean norm for vectors and the corresponding operator norm for matrices.

> **Theorem.** Let $\nabla f(x^*) = 0$. Suppose there are constants $m, L, \rho > 0$ such that $v^T H(x^*)v \ge m\|v\|^2$ for all $v$, and $\|H(x) - H(y)\| \le L\|x-y\|$ for all $x, y$ in the ball of radius $\rho$ around $x^*$. If $\|x_0 - x^*\| \le \min\{\rho,\, m/(2L)\}$, then all Newton iterates are defined and
> $$
> \|x_{k+1} - x^*\| \le \frac{L}{m}\,\|x_k - x^*\|^2 \le \frac12\,\|x_k - x^*\| .
> $$

*Proof.* Let $x$ be a point with $e = x - x^*$ and $\|e\| \le \min\{\rho, m/(2L)\}$. For every $v$,

$$
v^T H(x) v = v^T H(x^*)v + v^T\big(H(x) - H(x^*)\big)v \ge (m - L\|e\|)\|v\|^2 \ge \tfrac m2\|v\|^2 .
$$

So $H(x)$ is invertible. Since it is symmetric with eigenvalues at least $m/2$, we have $\|H(x)^{-1}\| \le 2/m$. Next, because $\nabla f(x^*) = 0$, integrating along the segment from $x^*$ to $x$ gives $\nabla f(x) = \int_0^1 H(x^* + \tau e)\,e\,\dd\tau$. The new error is

$$
e_+ = e - H(x)^{-1}\nabla f(x) = H(x)^{-1}\int_0^1 \big(H(x) - H(x^* + \tau e)\big)e\,\dd\tau .
$$

The points $x$ and $x^* + \tau e$ are at distance $(1-\tau)\|e\|$, hence

$$
\|e_+\| \le \frac2m\int_0^1 L(1-\tau)\|e\|^2\,\dd\tau = \frac{L}{m}\|e\|^2 .
$$

Since $\|e\| \le m/(2L)$, this is at most $\tfrac12\|e\|$. The new point is again in the ball, and the argument repeats. $\blacksquare$

An error bounded by a multiple of the previous error squared is called **quadratic convergence**. Once the error is small, the number of correct digits roughly doubles at each step.

## A worked example, and a failure

Take $f(x) = x - \ln x$ for $x > 0$. The theorem and its proof hold unchanged for a function defined on an open set that contains the ball. Here $f'(x) = 1 - 1/x$ and $f''(x) = 1/x^2 > 0$, so $f$ is strictly convex with minimum at $x^* = 1$. The Newton step is $p = -x^2(1 - 1/x) = x - x^2$, and

$$
x_{k+1} = 2x_k - x_k^2, \qquad 1 - x_{k+1} = (1 - x_k)^2 .
$$

The error is squared exactly. From $x_0 = 0.5$ the iterates are $0.75$, $0.9375$, $0.99609\ldots$, $0.999985\ldots$, with errors $2^{-2}, 2^{-4}, 2^{-8}, 2^{-16}$.

Now start at $x_0 = 3$. The formula gives $x_1 = 6 - 9 = -3$, where $f$ is not even defined. The function is convex and smooth, and still the pure method fails. The theorem is **local**: it promises nothing for a distant start.

## Line search

The remedy is to keep the direction $p$ and choose the length: $x_{k+1} = x_k + \alpha p$ with $0 < \alpha \le 1$. If $B$ is positive definite and $p = -B^{-1}\nabla f(x)$, with $\nabla f(x) \ne 0$, then

$$
\nabla f(x)^T p = -\nabla f(x)^T B^{-1}\nabla f(x) < 0,
$$

so $f$ decreases at first along $p$. **Backtracking** starts from $\alpha = 1$ and halves it until

$$
f(x + \alpha p) \le f(x) + c_1\,\alpha\,\nabla f(x)^T p ,
$$

where $0 < c_1 < 1$ is fixed; a usual value is $10^{-4}$. The loop ends, because $f(x+\alpha p) = f(x) + \alpha\nabla f(x)^Tp + o(\alpha)$ and $c_1 < 1$, so the inequality holds for all sufficiently small $\alpha$.

In the example from $x_0 = 3$ we have $p = -6$. The lengths $1$ and $\tfrac12$ lead to $-3$ and $0$, outside the domain, and are rejected. With $\alpha = \tfrac14$ the point is $1.5$, where $f \approx 1.095$, against $f(3) \approx 1.901$. It is accepted, and full steps then give $0.75$, $0.9375$ and so on. Trying $\alpha = 1$ first matters: near the minimum full steps are what produces the quadratic rate.

## Estimating the curvature: BFGS

For large $n$ the Hessian is expensive: it has $n(n+1)/2$ distinct entries, and solving a dense system costs on the order of $n^3$ operations. Suppose a step $s = x_{k+1} - x_k$ changed the gradient by $y = \nabla f(x_{k+1}) - \nabla f(x_k)$. For a quadratic function $y = Hs$ exactly. So we ask the next estimate $B$ of the Hessian to satisfy the **secant equation** $Bs = y$ or, for the estimate $G = B^{-1}$ of the inverse, $Gy = s$. For $n > 1$ this leaves much freedom. The BFGS choice is

$$
G_{+} = \Big(I - \frac{s y^T}{y^T s}\Big)\,G\,\Big(I - \frac{y s^T}{y^T s}\Big) + \frac{s s^T}{y^T s},
$$

and the next direction is $-G_+\nabla f$. It uses gradients alone and costs on the order of $n^2$ operations per step.

> **Proposition.** If $G$ is symmetric positive definite and $y^T s > 0$, then $G_+$ is symmetric positive definite and $G_+y = s$.

*Proof.* Symmetry is visible. Since $\big(I - \frac{y s^T}{y^T s}\big)y = y - y = 0$, only the last term acts on $y$, and it gives $s$. For any $v$ put $w = v - \frac{s^T v}{y^T s}\,y$. Then

$$
v^T G_+ v = w^T G w + \frac{(s^T v)^2}{y^T s} \ge 0 .
$$

If the sum is zero, both terms are zero. The second gives $s^T v = 0$, hence $w = v$, and the first gives $v = 0$. $\blacksquare$

The condition $y^Ts > 0$ must be secured. It holds for strictly convex $f$ and $s \ne 0$. In general it follows from a second requirement on the line search, $\nabla f(x+\alpha p)^Tp \ge c_2\nabla f(x)^Tp$ with $c_1 < c_2 < 1$. In fact this gives $y^Ts \ge \alpha(c_2-1)\nabla f(x)^Tp > 0$. The two requirements together are the **Wolfe conditions**.

**A step by hand.** Let $f(a,b) = \tfrac12(a^2 + 10b^2)$, start at $(10, 1)$ with $G = I$, and choose each $\alpha$ to minimise $f$ along the line. The gradient is $(10,10)$, $\alpha = \tfrac2{11}$, and the new point is $\big(\tfrac{90}{11}, -\tfrac9{11}\big)$. So $s = -\tfrac{20}{11}(1, 1)$ and $y = -\tfrac{20}{11}(1, 10)$, and the update gives

$$
G_+ = \frac1{121}\begin{pmatrix}211 & -9\\ -9 & 13\end{pmatrix}, \qquad G_+\begin{pmatrix}1\\10\end{pmatrix} = \frac1{121}\begin{pmatrix}121\\121\end{pmatrix} = \begin{pmatrix}1\\1\end{pmatrix},
$$

as the secant equation demands. The next direction is $-\tfrac{180}{121}(10, -1)$, which points straight at the minimum, and the second step lands on the origin. After it, the matrix is exactly the inverse Hessian, with diagonal $1, \tfrac1{10}$. More generally, on a quadratic in $n$ variables with positive definite Hessian, BFGS with exact line searches, from any symmetric positive definite $G$, ends in at most $n$ steps. We quote this without proof; the same bound is proved for the [conjugate gradient method](conjugate-gradient-method.md) on its page.

![Height above the minimum, on a logarithmic scale, for a smooth convex function of two variables, the sum of the exponentials of a+3b-0.1, a-3b-0.1 and -a-0.1, from the point (-1, 0.7). All three methods use backtracking. Gradient descent follows a line, BFGS bends downwards, and Newton's method drops fastest.](../../../figures/optimisation/convex-optimisation/newton-bfgs-gradient-convergence.svg)

## Common mistakes and where it leads

- Expecting convergence from any start because $f$ is convex. The example $x - \ln x$ shows that the step length must be controlled.
- Applying the pure step where the Hessian is indefinite. For $f(x) = x^4 - 2x^2$ near $0$ the second derivative is negative, and the iteration is drawn to the local maximum at $0$. Usual cures add a multiple of the identity to $H$.
- Expecting the quadratic rate when $H(x^*)$ is singular. For $f(x) = x^4$ the step gives $x_{k+1} = \tfrac23x_k$, and the error shrinks only by a constant factor.
- Updating with $y^Ts \le 0$, which can destroy positive definiteness and with it the guarantee of descent.

Newton's method is the engine inside [interior-point methods](interior-point-methods.md). When even an $n \times n$ matrix is too large to store, limited-memory variants keep a few recent pairs $(s, y)$ in its place.
