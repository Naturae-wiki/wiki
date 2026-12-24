---
id: differential-equations/special-functions/elliptic-integrals-and-functions
title: Elliptic integrals and functions
summary: Integrals involving square roots of cubic or quartic polynomials and their inverses, as in the pendulum.
prerequisites: [differential-equations/special-functions/gamma-and-beta-functions]
tags: [elliptic-integrals, pendulum, jacobi-functions]
aliases: [integrali ellittici e funzioni ellittiche, integrali ellittici, funzioni ellittiche]
references:
  - title: "Elliptic integral"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Elliptic_integral"
    license: "CC-BY-SA-4.0"
    note: "Reduction to the three Legendre forms and computation of the complete integrals with the arithmetic–geometric mean."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
How long is an ellipse? The area is simply $\pi ab$, but no formula with roots, sines and logarithms gives the perimeter. The same obstacle appears in the period of a wide-swinging pendulum, the motion of a spinning top and the shape of a bent rod. All lead to integrals of the square root of a cubic or quartic polynomial. Instead of giving up, one names the results, learns their properties and computes them quickly. These are the **elliptic integrals**. Their inverses, the **elliptic functions**, are to them what the sine is to the integral $\int\dd x/\sqrt{1 - x^2}$: periodic functions, with an adjustable shape.

## The integrals

Let $k$ be a number with $0 \le k < 1$, the **modulus**, and $\phi$ an angle in radians. The incomplete elliptic integrals of the first and second kind are

$$
F(\phi, k) = \int_0^\phi\frac{\dd\theta}{\sqrt{1 - k^2\sin^2\theta}}, \qquad E(\phi, k) = \int_0^\phi\sqrt{1 - k^2\sin^2\theta}\;\dd\theta .
$$

At $\phi = \pi/2$ they are called **complete** and written $K(k)$ and $E(k)$. All are pure numbers. With $x = \sin\theta$ the first kind becomes $\int\dd x/\sqrt{(1 - x^2)(1 - k^2x^2)}$, which shows the quartic polynomial. A third kind carries an extra factor $1/(1 - n\sin^2\theta)$. Legendre showed that every integral of a rational function of $x$ and the square root of a cubic or quartic reduces to these three kinds and elementary functions.

**The name.** Describe an ellipse with semi-axes $a \ge b$ by $x = a\sin\theta$, $y = b\cos\theta$. An element of arc is

$$
\dd s = \sqrt{a^2\cos^2\theta + b^2\sin^2\theta}\;\dd\theta = a\sqrt{1 - e^2\sin^2\theta}\;\dd\theta, \qquad e^2 = 1 - \frac{b^2}{a^2},
$$

so the perimeter is $4a\,E(e)$, with the eccentricity $e$ as modulus.

**Limits.** For small $k$, expand the square roots and use the averages $\tfrac12$ of $\sin^2\theta$ and $\tfrac38$ of $\sin^4\theta$ over a quarter turn:

$$
K = \frac\pi2\left(1 + \frac{k^2}4 + \frac{9k^4}{64} + \dots\right), \qquad E = \frac\pi2\left(1 - \frac{k^2}4 - \frac{3k^4}{64} - \dots\right).
$$

At $k = 1$ the second integrand is $\cos\theta$, so $E = 1$: a completely flattened ellipse has perimeter $4a$, twice its long axis. The first is $1/\cos\theta$, and $K$ diverges, though only slowly, as $\ln(4/k')$ with $k' = \sqrt{1 - k^2}$. At $k = 0.99$ this gives $3.345$, and the exact value is $3.357$.

![(a) The complete integrals against the modulus. Both start at $\pi/2$; $K$ (solid) diverges at $k=1$ while $E$ (dashed) falls to 1. The dots mark $k^2=1/2$. (b) The function $\mathrm{sn}(u,k)$: a sine for $k=0$ (dotted), and a wave with longer period and flatter tops as $k$ approaches 1.](../../../figures/differential-equations/special-functions/elliptic-integrals-and-sn.svg)

## Computing them: the arithmetic–geometric mean

Start from two positive numbers $a_0, b_0$ and repeat

$$
a_{j+1} = \tfrac12(a_j + b_j), \qquad b_{j+1} = \sqrt{a_jb_j} .
$$

Both sequences rush to a common limit, the **arithmetic–geometric mean** $M(a_0, b_0)$. Gauss found that

$$
K(k) = \frac{\pi}{2\,M(1, k')} .
$$

**Proof.** Let $I(a, b) = \int_0^{\pi/2}\dd\theta/\sqrt{a^2\cos^2\theta + b^2\sin^2\theta}$. Since $1 - k^2\sin^2\theta = \cos^2\theta + k'^2\sin^2\theta$, we have $K(k) = I(1, k')$. Substituting $t = b\tan\theta$ gives

$$
I(a, b) = \int_0^\infty\frac{\dd t}{\sqrt{(t^2 + a^2)(t^2 + b^2)}} .
$$

Now put $s = \tfrac12(t - ab/t)$, which runs from $-\infty$ to $\infty$, and let $a_1, b_1$ be the two means of $a, b$. Then

$$
\begin{aligned}
\dd s &= \frac{t^2 + ab}{2t^2}\,\dd t, \qquad s^2 + b_1^2 = \frac{(t^2 + ab)^2}{4t^2},\\
s^2 + a_1^2 &= \frac{(t^2 + a^2)(t^2 + b^2)}{4t^2} .
\end{aligned}
$$

The factors $t^2 + ab$ cancel, and $\dd s/\sqrt{(s^2 + a_1^2)(s^2 + b_1^2)} = 2\,\dd t/\sqrt{(t^2 + a^2)(t^2 + b^2)}$. Integrating, the left side over all $s$ is $2I(a_1, b_1)$ by symmetry and the right side is $2I(a, b)$. So $I$ does not change when $a, b$ are replaced by their means. Repeat until both equal $M$; there $I(M, M) = \pi/2M$. $\blacksquare$

For $k^2 = \tfrac12$ the pairs are $(1, 0.70711)$, $(0.85355, 0.84090)$, $(0.84722, 0.84720)$, so $M = 0.84721$ and $K = 1.8541$. This value is also $\Gamma(\tfrac14)^2/(4\sqrt\pi)$, in terms of the [gamma function](gamma-and-beta-functions.md).

**Why it is so fast.** Measure the disagreement of a pair by $c_j = \sqrt{a_j^2 - b_j^2}$, which starts at $c_0 = k$. Since $a_j^2 - b_j^2 = (a_j - b_j)(a_j + b_j)$ and $a_{j+1}^2 - b_{j+1}^2 = \tfrac14(a_j - b_j)^2$, one finds $c_{j+1} = \tfrac12(a_j - b_j) = c_j^2/(4a_{j+1})$. Each step squares the error, so the number of correct digits roughly doubles every time. A series in powers of $k$ gains only a fixed number of digits per term.

The second kind comes almost free. With the same $c_j$, quoted here without proof,

$$
E(k) = K(k)\left(1 - \tfrac12\sum_{j=0}^\infty2^{\,j}c_j^2\right).
$$

## Worked example: the perimeter of an ellipse

Take $a = 3\unit{m}$ and $b = 2\unit{m}$. Then $e^2 = 5/9$, $e = 0.7454$ and $k' = b/a = \tfrac23$.

| $j$ | $a_j$ | $b_j$ | $c_j$ |
|---|---|---|---|
| $0$ | $1$ | $0.666667$ | $0.745356$ |
| $1$ | $0.833333$ | $0.816497$ | $0.166667$ |
| $2$ | $0.824915$ | $0.824872$ | $0.008418$ |
| $3$ | $0.824893$ | $0.824893$ | $0.000021$ |

Three steps give six digits: $K = \pi/(2\times0.824893) = 1.90424$. The sum is $\tfrac12(0.555556 + 0.055556 + 0.000283) = 0.305697$, so $E = 1.90424\times0.694303 = 1.32212$. The perimeter is $4\times3\unit{m}\times1.32212 = 15.865\unit{m}$.

**Check.** The circle of the same area has radius $\sqrt6\unit{m}$ and circumference $15.39\unit{m}$. That is less, as it must be, because the circle has the shortest outline for a given area. For $b = a$ the formula gives $4a\cdot\pi/2 = 2\pi a$.

## Jacobi's elliptic functions

An elliptic integral usually answers the question "how long until a given position?" In physics one wants the reverse: where is the system at a given time? Compare $t = \arcsin x$ with $x = \sin t$. The inverse is defined for all times, repeats itself and is much easier to handle, and the same happens here.

Fix $k$ and let $u = F(\phi, k)$. Regard the upper limit as a function of $u$ and define

$$
\mathrm{sn}(u, k) = \sin\phi, \qquad \mathrm{cn}(u, k) = \cos\phi, \qquad \mathrm{dn}(u, k) = \sqrt{1 - k^2\,\mathrm{sn}^2(u, k)} .
$$

From the definition $\dd u/\dd\phi = 1/\mathrm{dn}$, so $\dd\phi/\dd u = \mathrm{dn}$ and

$$
\frac{\dd}{\dd u}\mathrm{sn} = \mathrm{cn}\,\mathrm{dn}, \qquad \frac{\dd}{\dd u}\mathrm{cn} = -\mathrm{sn}\,\mathrm{dn} .
$$

The functions $\mathrm{sn}$ and $\mathrm{cn}$ have period $4K(k)$ in $u$, because $\phi$ grows by $\pi/2$ each time $u$ grows by $K$. For $k \to 0$ they become $\sin u$ and $\cos u$. For $k \to 1$ the period grows without limit and $\mathrm{sn}\,u \to \tanh u$, a single step instead of a wave. For complex $u$ they have a second period, which is not real, a property no trigonometric function has.

## Which oscillators they solve

Square the derivative of $\mathrm{cn}$ and use $\mathrm{sn}^2 = 1 - \mathrm{cn}^2$, $\mathrm{dn}^2 = k'^2 + k^2\mathrm{cn}^2$. Differentiating once more gives

$$
\frac{\dd^2}{\dd u^2}\mathrm{cn} = -(1 - 2k^2)\,\mathrm{cn} - 2k^2\,\mathrm{cn}^3 .
$$

So $\mathrm{cn}$ solves an oscillator with a linear and a cubic force. At $k^2 = \tfrac12$ the linear term disappears.

**Example.** A bead of mass $m = 0.10\unit{kg}$ sits between two springs of stiffness $\kappa = 100\unit{N/m}$, each just at its natural length $\ell = 0.50\unit{m}$. It is moved sideways by $x \ll \ell$. Each spring stretches by about $x^2/2\ell$, and the sideways share of its pull is a fraction $x/\ell$. The total force is $-\kappa x^3/\ell^2$, and $\ddot x = -\gamma x^3$ with $\gamma = \kappa/m\ell^2 = 4000\unit{m^{-2}\,s^{-2}}$. Released from rest at $A$, the bead follows $x = A\,\mathrm{cn}(\sqrt\gamma\,At, 1/\sqrt2)$, with period

$$
T = \frac{4K(1/\sqrt2)}{\sqrt\gamma\,A} = \frac{7.416}{\sqrt\gamma\,A} .
$$

For $A = 5.0\unit{cm}$, $T = 2.35\unit{s}$. Half the amplitude doubles the period: this system has no small-amplitude limit in which it is harmonic. Integrating the motion numerically with the exact spring forces also gives $2.35\unit{s}$.

The pendulum works in the same way. Its period is $4\sqrt{L/g}\,K(\sin\frac{\theta_0}2)$ for length $L$, gravity $g$ and amplitude $\theta_0$, and $\sin(\theta/2) = k\,\mathrm{sn}$ describes the swing; see the [large-amplitude pendulum](../../mechanics/oscillations/large-amplitude-pendulum.md).

## Common mistakes and connections

- **Modulus or parameter.** Many programs take $m = k^2$ as argument. For the ellipse above, $K$ needs $m = 0.5556$ in such a program, not $0.7454$.
- **The letter $E$.** With one argument it is the complete integral, with two the incomplete one.
- **Confusing the arguments of $\mathrm{sn}$.** The variable $u$ is not the angle $\phi$; they agree only for $k = 0$.
- **Calling an ellipse's own functions elliptic.** An ellipse is described by plain sines and cosines. Only its arc length needs an elliptic integral.
- **Trusting the power series near $k = 1$.** It converges very slowly there; the mean needs only a step or two more.

Both complete integrals are [hypergeometric functions](hypergeometric-functions.md) of $k^2$. For general integrals without a closed form, [numerical quadrature](../../numerical-analysis/core-algorithms/numerical-quadrature.md) does the job. The limit $k \to 1$, where a wave train becomes a single step, is the profile of the kink on the page about [solitons](../../quantum-field-theory/non-perturbative-solutions/solitons.md). A [torque-free rigid body](../../mechanics/rigid-body/torque-free-rigid-body.md) with three different moments of inertia also tumbles according to these functions.
