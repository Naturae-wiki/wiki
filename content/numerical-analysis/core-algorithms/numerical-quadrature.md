---
id: numerical-analysis/core-algorithms/numerical-quadrature
title: Numerical quadrature
summary: Approximating definite integrals by weighted sums, as in the trapezoid rule, Simpson's rule and Gaussian quadrature.
prerequisites: [numerical-analysis/core-algorithms/interpolation]
tags: [numerical-methods, integration, quadrature]
aliases: [quadratura numerica, integrazione numerica, formule di Newton-Cotes]
references:
  - title: "Gaussian quadrature"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gaussian_quadrature"
    license: "CC-BY-SA-4.0"
    note: "Gauss (1814) and Jacobi (1826), Legendre roots as nodes, three-point nodes and weights, degree 2n − 1 exactness."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Most integrals met in practice have no antiderivative in closed form, or are known only through a table of values. Quadrature replaces the integral by something a computer can always evaluate: a weighted sum of function values,

$$
\int_a^b f(x)\,\dd x \approx \sum_{i=0}^{n} w_i\,f(x_i)
$$

where $x_i$ are the nodes and $w_i$ the weights. The picture is the area under a curve cut into strips, with each strip replaced by a simple shape whose area is easy to compute. Newton–Cotes rules integrate the [interpolating polynomial](interpolation.md) through equally spaced nodes; Gaussian quadrature chooses the positions of the nodes too, and gains a great deal of accuracy by doing so. The whole subject turns on one question: how fast does the error fall as more function values are used?

## Trapezoid and Simpson rules

Divide $[a,b]$ into $N$ intervals of width $h = (b-a)/N$ with nodes $x_i = a + ih$ and values $f_i=f(x_i)$. The composite trapezoid rule integrates the straight line through each pair of neighbours:

$$
T = h\left[\tfrac12 f_0 + f_1 + \dots + f_{N-1} + \tfrac12 f_N\right], \qquad \int_a^b f\,\dd x - T = -\frac{(b-a)h^2}{12}f''(\xi)
$$

for some $\xi$ in $[a,b]$. Simpson's rule, for even $N$, integrates a parabola through each three consecutive nodes:

$$
S = \frac{h}{3}\left[f_0 + 4f_1 + 2f_2 + 4f_3 + \dots + 4f_{N-1} + f_N\right], \qquad \int_a^b f\,\dd x - S = -\frac{(b-a)h^4}{180}f^{(4)}(\xi) .
$$

Halving $h$ reduces the trapezoid error by $4$ and the Simpson error by $16$. Simpson's rule is exact for cubics, not just quadratics, because the cubic term of the error is odd about the middle node of each pair of intervals and integrates to zero.

## Where the rules come from

*Trapezoid error.* On one interval $[x_i,x_i+h]$ the [interpolation error formula](interpolation.md) for the straight line is $f(x)-p(x)=\tfrac12 f''(\eta)(x-x_i)(x-x_i-h)$. The product $(x-x_i)(x-x_i-h)$ does not change sign on the interval and integrates to $-h^3/6$, so by the mean value theorem for integrals the error of one strip is $-\tfrac{h^3}{12}f''(\eta_i)$. Adding $N$ strips and writing the average of the $f''(\eta_i)$ as $f''(\xi)$ gives $-\tfrac{Nh^3}{12}f''(\xi)=-\tfrac{(b-a)h^2}{12}f''(\xi)$.

*Simpson weights.* Put the middle node at $0$ and ask for weights $w_{-1}=w_1$ and $w_0$ on $-h,0,h$ that integrate $1$ and $x^2$ exactly over $[-h,h]$ (odd powers are automatic by symmetry). This gives $w_0+2w_1=2h$ and $2w_1h^2=\tfrac23h^3$, so $w_1=h/3$ and $w_0=4h/3$: the pattern $\tfrac h3(1,4,1)$. Laying such panels side by side produces the $1,4,2,4,\dots,4,1$ pattern above.

*Richardson extrapolation.* Since the trapezoid error is, for smooth $f$, a series in even powers $c_2h^2+c_4h^4+\dots$, the combination $(4T_{h/2}-T_h)/3$ cancels the $h^2$ term. Doing that algebra on the weights gives exactly Simpson's rule with step $h/2$. Repeating the cancellation for $h^4$, $h^6$, … is Romberg integration.

**Example.** For $\int_0^1 x^4\,\dd x = 0.2$ with $N = 2$ ($h = 0.5$): $T = 0.5\,[0/2 + 0.0625 + 1/2] = 0.28125$, while $S = \tfrac{0.5}{3}[0 + 4(0.0625) + 1] = 0.20833$. The errors are $0.081$ and $0.0083$. With $N = 4$ Simpson gives $0.20052$, an error reduced by a factor of about $16$.

## Gaussian quadrature

With $n$ nodes at free positions as well as free weights one has $2n$ parameters, enough to integrate all polynomials up to degree $2n - 1$ exactly. On $[-1, 1]$ the best nodes are the roots of the [Legendre polynomial](../../differential-equations/special-functions/legendre-polynomials.md) $P_n$; Gauss found the rule in 1814 and Jacobi gave the formulation through orthogonal polynomials in 1826. For $n=2$, nodes $\pm c$ and equal weights $w$ must integrate $1$ and $x^2$: $2w=2$ and $2wc^2=\tfrac23$, so $w=1$ and $c=1/\sqrt3$:

$$
\int_{-1}^{1} f(x)\,\dd x \approx f\!\left(-\tfrac{1}{\sqrt3}\right) + f\!\left(\tfrac{1}{\sqrt3}\right) .
$$

For $n=3$ the nodes are $0$ and $\pm\sqrt{3/5}\approx\pm0.7746$ with weights $\tfrac89$ and $\tfrac59$. On another interval the substitution $x=\tfrac{b-a}2t+\tfrac{a+b}2$ maps $[-1,1]$ to $[a,b]$, and every weight is multiplied by $\tfrac{b-a}2$.

**Check.** For $f = x^2$ the two-point rule gives $2 \cdot \tfrac13 = \tfrac23$, which equals $\int_{-1}^{1} x^2\,\dd x$; for $f = x^3$ both sides are $0$. It fails for $x^4$ (exact $0.4$, rule $2/9 = 0.222$), consistent with exactness up to degree $3$. Weight functions such as $e^{-x^2}$ ([Hermite](../../differential-equations/special-functions/hermite-polynomials.md)) or $e^{-x}$ ([Laguerre](../../differential-equations/special-functions/laguerre-polynomials.md)) give rules for infinite ranges, with the zeros of those polynomials as nodes.

## A worked comparison

Take $\int_0^\pi\sin x\,\dd x=2$. With $N=4$ ($h=\pi/4$, five function values) the trapezoid rule gives $1.89612$, too low by $0.104$, and Simpson gives $2.00456$, too high by $0.0046$. The trapezoid estimate is low because $\sin$ is concave, $f''<0$, exactly as the sign of the error term predicts; the leading term of $T-\int f\,\dd x$ for smooth $f$, $\tfrac{h^2}{12}\big(f'(b)-f'(a)\big)=-0.103$, matches the actual $-0.104$ closely. With $N=8$ the two errors become $0.0258$ and $0.00027$, smaller by factors $4.03$ and $16.9$. Richardson's combination $(4T_8-T_4)/3=2.00027$ reproduces Simpson with $N=8$, as it should.

Gaussian quadrature with the mapped nodes needs far fewer values: $3$ points give $2.00139$ and $5$ points give $2.00000011$, an error of $1.1\times10^{-7}$, while Simpson with $5$ points was off by $4.6\times10^{-3}$.

![Error against number of function evaluations for the integral of eˣ from 0 to 1, on logarithmic axes: the trapezoid rule falls with slope −2, Simpson's rule with slope −4, and Gauss–Legendre quadrature drops almost vertically, reaching 10⁻¹² with five points](../../../figures/numerical-analysis/core-algorithms/quadrature-convergence.svg)

The figure shows the same comparison for $\int_0^1e^x\,\dd x=e-1$. On logarithmic axes a power law $h^p$ is a straight line of slope $-p$, so the trapezoid and Simpson errors form lines of slope $-2$ and $-4$. The Gaussian error does not follow any power: for this analytic integrand it falls faster than any power of the number of points.

**Dimensional check.** $w_i$ has the dimension of $x$, so $\sum w_i f_i$ has the dimension of $x\,f$, as $\int f\,\dd x$ does. The error terms agree: $(b-a)h^2f''$ also has the dimension of $x\,f$.

## Practical points and common mistakes

- **Odd $N$ in Simpson's rule.** The $1,4,2,\dots,4,1$ pattern needs an even number of intervals; with an odd one the weights are simply wrong.
- **Forgetting the interval factor.** Gauss–Legendre weights sum to $2$, the length of $[-1,1]$. On $[a,b]$ they must be scaled by $\tfrac{b-a}{2}$, or the result is off by that factor.
- **Trusting the error formula for rough integrands.** The $h^2$ and $h^4$ laws assume continuous derivatives. Integrals with singularities or endpoint cusps, such as $\int_0^1\sqrt x\,\dd x$, converge much more slowly; a change of variable removing the singularity usually helps.
- **Underrating the trapezoid rule for periodic functions.** Over a full period of a smooth periodic function the end corrections cancel and the trapezoid rule converges faster than any power of $h$. For $\int_0^{2\pi}e^{\cos x}\,\dd x=2\pi I_0(1)\approx7.954927$ it is already within $1.3\times10^{-6}$ with $8$ intervals and correct to machine precision with $16$. The discrete Fourier transform, computed by the [fast Fourier transform](fast-fourier-transform.md), is this trapezoid rule applied to Fourier coefficients, which is why it is so accurate for smooth periodic signals.

Adaptive methods subdivide where the error estimate, the difference between two rules on the same piece, is largest. [Rounding errors](rounding-errors.md) are negligible for moderate $N$ since the sum is stable. For high-dimensional integrals the cost of grids grows exponentially with the dimension, and [Monte Carlo methods](monte-carlo-methods.md) take over.

## Use in physics

Quadrature evaluates partition functions, scattering amplitudes and moments of distributions, and the action or period integrals of classical mechanics when no antiderivative exists, such as the period of a pendulum at large amplitude, an [elliptic integral](../../differential-equations/special-functions/elliptic-integrals-and-functions.md). The same ideas, applied step by step in time, give the methods of [numerical integration of ODEs](../differential-equations/numerical-integration-of-odes.md): the trapezoid rule becomes the implicit trapezoid method, and the classical fourth-order Runge–Kutta scheme reduces to Simpson's rule when the right-hand side depends on time only.
