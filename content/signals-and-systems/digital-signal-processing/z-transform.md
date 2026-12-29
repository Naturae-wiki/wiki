---
id: signals-and-systems/digital-signal-processing/z-transform
title: "The z-transform"
summary: "The discrete counterpart of the Laplace transform: region of convergence, difference equations, and stability inside the unit circle."
prerequisites: [signals-and-systems/linear-systems/linear-time-invariant-systems, analysis/complex-analysis/laurent-series]
tags: [signals, digital-filters, transforms, stability]
aliases: [trasformata zeta, trasformata z]
references:
  - title: "Z-transform"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Z-transform
    license: CC-BY-SA-4.0
    note: "Checked: the transform pairs of the right-sided and left-sided exponentials with their regions of convergence, the delay property, and the stability and causality conditions."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A digital filter computes each output number from the latest input and from a few numbers it has stored. Its rule is a recursion, and following a recursion step by step says little about what happens in the long run. The z-transform turns a whole sequence into one function of a complex variable $z$. A delay by one sample then becomes a multiplication by $z^{-1}$, the recursion becomes an algebraic equation, and the long-run behaviour can be read from the position of a few points in the complex plane. It does for sequences what the [Laplace transform](../../analysis/fourier-analysis-and-transforms/laplace-transform.md) does for functions of continuous time.

## Definition and region of convergence

Let $x[n]$ be a sequence, with $n$ an integer that counts samples. Its (two-sided) z-transform is

$$
X(z) = \sum_{n=-\infty}^{\infty} x[n]\,z^{-n} ,
$$

where $z$ is a dimensionless complex number. $X$ has the same units as $x$. This is a [Laurent series](../../analysis/complex-analysis/laurent-series.md) in $z$ centred at the origin, whose coefficients are the samples.

The **region of convergence** (ROC) is the set of $z$ for which the sum converges absolutely, $\sum |x[n]|\,|z|^{-n} < \infty$. The condition depends on $|z|$ alone, so the ROC is a ring centred at the origin. The ring may extend to infinity, reach the origin, or be empty.

The basic example is the causal exponential $x[n] = a^n u[n]$, where $a$ is a non-zero constant and $u[n]$ is the unit step, equal to 1 for $n \ge 0$ and 0 for $n<0$. The sum is a geometric series of ratio $az^{-1}$:

$$
X(z) = \sum_{n=0}^{\infty} \left(az^{-1}\right)^n = \frac{1}{1 - a z^{-1}} = \frac{z}{z-a}, \qquad |z| > |a| .
$$

Now take the sequence $-a^n u[-n-1]$, which is zero for $n \ge 0$. With $k=-n$,

$$
X(z) = -\sum_{k=1}^{\infty} \left(a^{-1}z\right)^{k} = -\frac{a^{-1}z}{1 - a^{-1}z} = \frac{z}{z-a}, \qquad |z| < |a| .
$$

The formula is the same, but the sequence is different. **The expression $X(z)$ alone does not determine the sequence: the ROC is part of the answer.** A sequence that is zero for $n<0$ has an ROC outside a circle, as in the first case.

## From a difference equation to a transfer function

Two properties are enough. The transform is linear, because it is a sum. For a delay by $k$ samples, put $l = n-k$:

$$
\sum_{n} x[n-k]\,z^{-n} = \sum_{l} x[l]\,z^{-(l+k)} = z^{-k}X(z) .
$$

Consider a [linear time-invariant system](../linear-systems/linear-time-invariant-systems.md) with input $x[n]$ and output $y[n]$, described by

$$
y[n] + a_1 y[n-1] + \dots + a_N y[n-N] = b_0 x[n] + b_1 x[n-1] + \dots + b_M x[n-M] ,
$$

with constant real coefficients $a_k$, $b_k$. Transform both sides, taking the system to be at rest before the input arrives:

$$
\left(1 + a_1 z^{-1} + \dots + a_N z^{-N}\right)Y(z) = \left(b_0 + b_1 z^{-1} + \dots + b_M z^{-M}\right)X(z) .
$$

The ratio $H(z) = Y(z)/X(z)$ is the **transfer function**:

$$
H(z) = \frac{b_0 + b_1 z^{-1} + \dots + b_M z^{-M}}{1 + a_1 z^{-1} + \dots + a_N z^{-N}} .
$$

For a unit impulse input, $X(z)=1$ and $Y(z) = H(z)$. So $H(z)$ is also the z-transform of the impulse response $h[n]$. To find its zeros and poles, multiply above and below by a power of $z$ so that both are polynomials in $z$, and cancel common factors. The roots of the numerator are then the zeros of $H$, and those of the denominator are its [poles](../linear-systems/poles-and-zeros.md).

## Stability and the unit circle

A system is stable, in the bounded-input bounded-output sense, exactly when $\sum_n |h[n]| < \infty$. On the unit circle $|z| = 1$, so $\sum |h[n]|\,|z|^{-n}$ is this same sum. Therefore a system is stable if and only if **the ROC of $H$ contains the unit circle**.

For a causal system with a rational $H(z)$, the ROC is everything outside the circle through the pole farthest from the origin. It contains the unit circle precisely when every pole $p$ satisfies $|p| < 1$. The reason is visible in the time domain: a simple pole at $p$ contributes a term proportional to $p^n$, which decays if $|p|<1$ and grows if $|p|>1$. A repeated pole adds powers of $n$, but $n^k p^n$ still tends to zero when $|p|<1$.

When the system is stable, setting $z = e^{\mathrm{j}\Omega}$ gives the frequency response. Here $\mathrm{j}$ is the imaginary unit and $\Omega$ is the angular frequency in radians per sample.

The link with continuous time explains the circle. Sample $x(t)$ every $T$ seconds and give each sample its Laplace factor $e^{-snT}$, with $s = \sigma + \mathrm{j}\omega$. The sum is a z-transform with $z = e^{sT}$, so $|z| = e^{\sigma T}$. The left half-plane $\sigma<0$ maps inside the unit circle, and the imaginary axis maps onto it.

## Worked example: a two-pole resonator

A filter obeys $y[n] = 1.2\,y[n-1] - 0.72\,y[n-2] + x[n]$. Moving the outputs to the left gives

$$
H(z) = \frac{1}{1 - 1.2z^{-1} + 0.72z^{-2}} = \frac{z^2}{z^2 - 1.2z + 0.72} .
$$

The poles are $p = 0.6 + 0.6\,\mathrm{j}$ and its conjugate $p^*$. Their modulus is $r = \sqrt{0.72} = 0.849 < 1$, so the causal filter is stable. Their angles are $\pm\theta$ with $\theta = \pi/4$. Partial fractions give

$$
H(z) = \frac{1}{p-p^*}\left(\frac{p}{1-pz^{-1}} - \frac{p^*}{1-p^*z^{-1}}\right) .
$$

Each term is a causal exponential, because the ROC is $|z|>r$. Hence, for $n\ge 0$,

$$
h[n] = \frac{p^{n+1} - (p^*)^{n+1}}{p - p^*} = r^n\,\frac{\sin\left((n+1)\theta\right)}{\sin\theta} .
$$

![Left: the z-plane of the resonator. The two crosses are the poles, the double circle is a double zero at the origin, the solid line is the unit circle. The shaded region of convergence lies outside the dashed circle of radius 0.849 and contains the unit circle. Right: the impulse response, which oscillates with a period of 8 samples between the dashed envelopes proportional to $0.849^n$.](../../../figures/signals-and-systems/digital-signal-processing/z-plane-and-impulse-response.svg)

**Check by recursion.** With an impulse input the filter gives $1$, then $1.2$, then $1.2\times1.2 - 0.72 = 0.72$, then $1.2\times0.72 - 0.72\times1.2 = 0$. The formula gives the same four values, and the zero at $n=3$ comes from $\sin\pi$.

**Reading the poles.** The modulus sets the decay: $r^n$ falls to 1% after about 28 samples. The angle sets the oscillation: $\pi/4$ per sample is one cycle every 8 samples, or $1000\unit{Hz}$ if the filter runs at $8000$ samples per second.

**Steady response to a constant.** At $z=1$, $H(1) = 1/(1-1.2+0.72) = 1/0.52 = 1.92$. A constant input of 1 therefore leads to an output that settles at 1.92. This value is meaningful because the filter is stable.

**Breaking the condition.** For complex poles the product $pp^*$ equals the last coefficient. Replace 0.72 by 1.06 and the modulus becomes $\sqrt{1.06} = 1.03$. The poles are now outside the circle, and the impulse response grows by about 3% per sample.

## Common mistakes and limits

- **Leaving out the ROC.** Poles inside the unit circle imply stability for a causal system. For the anticausal sequence with the same $H(z)$, they imply the opposite.
- **Losing a sign.** The coefficients of past outputs change sign when they move to the left-hand side. The recursion $y[n] = 0.5\,y[n-1] + x[n]$ has its pole at $+0.5$.
- **Using the left half-plane.** That test belongs to the $s$-plane. A pole at $z=-0.9$ is stable, and so is one at $z=+0.9$, while $z=-2$ is unstable for a causal system.
- **Forgetting initial conditions.** If the stored values are not zero at the start, use the one-sided transform, which sums from $n=0$. A delay then gives $z^{-1}X(z) + x[-1]$, and the extra terms carry the initial state.
- **Cancelling an unstable pole.** A zero placed on a pole outside the circle removes it from $H(z)$, but the internal state of the recursion can still grow.

The method applies to linear systems with constant coefficients. If the coefficients change with time, or the arithmetic saturates or rounds, the algebra holds only approximately or not at all.

The z-transform is the working language of the pages that follow. [FIR filters](fir-filters.md) have no feedback, so their poles can lie only at the origin. [IIR filters](iir-filters.md) place poles inside the circle to obtain sharp responses, and [digital control](../../control-engineering/digital-and-nonlinear-control/digital-control.md) uses the same circle to judge a sampled feedback loop.
