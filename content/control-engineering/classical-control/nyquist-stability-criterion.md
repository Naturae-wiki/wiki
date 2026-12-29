---
id: control-engineering/classical-control/nyquist-stability-criterion
title: "Nyquist stability criterion"
summary: "Counting encirclements of the point -1 by the open-loop frequency response to know the stability of the closed loop."
prerequisites: [signals-and-systems/linear-systems/bode-plots, analysis/complex-analysis/residue-theorem, control-engineering/classical-control/block-diagrams]
tags: [control, stability, feedback, frequency-response]
aliases: ["criterio di Nyquist", "diagramma di Nyquist"]
references:
  - title: "Nyquist stability criterion"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Nyquist_stability_criterion
    license: CC-BY-SA-4.0
    note: "Checked: clockwise encirclements counted positive, N + P gives the unstable closed-loop poles, contour indented around poles on the imaginary axis."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A feedback loop sends a signal round a circle: through the controller, through the plant, and back with its sign changed. Suppose that at some frequency the blocks on the way, before the sign change, multiply a sine wave by exactly $-1$. The sign change at the comparison point turns this into $+1$, so the wave returns identical to itself and can circulate with no input at all. The loop is then on the border of instability. The **Nyquist stability criterion** turns this observation into a complete test. Plot the open-loop frequency response as a curve in the complex plane, count how many times it goes round the point $-1$, and you know how many unstable poles the closed loop has. The open-loop response can be measured, so the test works even without a formula for the plant.

## Statement

Let $L(s)$ be the **loop transfer function**, the product of all blocks met in one trip round a loop with negative feedback (see [block diagrams](block-diagrams.md)). It is a dimensionless function of the Laplace variable $s = \sigma + \mathrm{j}\omega$, where $\mathrm{j}$ is the imaginary unit, and $\sigma$ and the angular frequency $\omega$ are in $\mathrm{rad/s}$. The closed-loop transfer functions have the denominator $1 + L(s)$, so the closed-loop poles are the solutions of

$$
1 + L(s) = 0 .
$$

The loop is stable when all of them have a negative real part. Assume that $L$ is rational, that $L(s) \to 0$ as $|s| \to \infty$, that $L$ has no poles on the imaginary axis, and that no unstable pole was cancelled when the blocks were multiplied. Define

- $P$: the number of poles of $L$ with positive real part;
- $Z$: the number of closed-loop poles with positive real part;
- $N$: the number of **clockwise** encirclements of $-1$ by the curve $L(\mathrm{j}\omega)$ as $\omega$ goes from $-\infty$ to $+\infty$. A counterclockwise turn counts as $-1$.

If the curve does not pass through $-1$, then

$$
Z = N + P .
$$

The closed loop is stable if and only if $Z = 0$, that is, $N = -P$. When the open loop is stable, $P = 0$ and the curve must have no net encirclement of $-1$. Some books count counterclockwise turns as positive and write $Z = P - N$; the content is the same.

## Why encirclements count poles

Set $F(s) = 1 + L(s)$. Its zeros are the closed-loop poles, and its poles are the poles of $L$. We want the number of zeros in the right half-plane.

**Step 1: count with an integral.** Near a zero $s_0$ of order $m$, $F(s) = (s-s_0)^m g(s)$ with $g(s_0) \neq 0$, so

$$
\frac{F'(s)}{F(s)} = \frac{m}{s-s_0} + \frac{g'(s)}{g(s)} .
$$

The last term is regular at $s_0$, so the residue is $m$. Near a pole of order $m$ the same calculation with exponent $-m$ gives the residue $-m$. Let $C$ be a closed contour, travelled counterclockwise, that passes through no zero or pole of $F$. By the [residue theorem](../../analysis/complex-analysis/residue-theorem.md),

$$
\frac{1}{2\pi\mathrm{j}}\oint_C \frac{F'(s)}{F(s)}\,\dd s = Z_C - P_C ,
$$

where $Z_C$ and $P_C$ are the numbers of zeros and poles inside $C$, counted with their order.

**Step 2: read the integral as a rotation.** The integrand is the derivative of $\ln F = \ln|F| + \mathrm{j}\arg F$. After one trip round $C$, $\ln|F|$ returns to its initial value, while $\arg F$ changes by $2\pi$ for each turn of $F$ about the origin. The integral divided by $2\pi\mathrm{j}$ is therefore the number of counterclockwise turns of $F(s)$ about $0$. If $C$ is travelled clockwise, both sides change sign, and the number of *clockwise* turns is $Z_C - P_C$.

**Step 3: choose the contour.** Go up the imaginary axis from $-\mathrm{j}R$ to $+\mathrm{j}R$ and return along a semicircle of radius $R$ in the right half-plane. This **Nyquist contour** is clockwise. For $R$ large enough it encloses every zero and pole of $F$ with positive real part, so $Z_C = Z$ and $P_C = P$.

**Step 4: shift the origin.** Since $F = 1 + L$, a turn of $F$ about $0$ is a turn of $L$ about $-1$. On the large semicircle $L \to 0$, so that part of the image shrinks to the origin and adds no rotation about $-1$. What remains is $L(\mathrm{j}\omega)$, and $N = Z - P$. $\blacksquare$

For real coefficients $L(-\mathrm{j}\omega)$ is the complex conjugate of $L(\mathrm{j}\omega)$. It is enough to compute or measure $\omega \ge 0$, the same data as in a [Bode plot](../../signals-and-systems/linear-systems/bode-plots.md), and reflect the curve in the real axis.

## Worked example: three equal lags

Take three first-order lags with a time constant of $1\unit{s}$ and a gain $K > 0$. With $s$ in $\mathrm{rad/s}$,

$$
L(s) = \frac{K}{(s+1)^3} .
$$

The three open-loop poles are at $s = -1$, so $P = 0$. The curve starts at $L(0) = K$. Its phase is $-3\arctan\omega$, which reaches $-180^\circ$ when $\arctan\omega = 60^\circ$, at $\omega = \sqrt3 = 1.73\unit{rad/s}$. There $|1 + \mathrm{j}\omega|^3 = 2^3 = 8$, so the curve crosses the negative real axis at

$$
L(\mathrm{j}\sqrt3) = -\frac K8 .
$$

- **$K = 4$.** The crossing is at $-0.5$. The point $-1$ is outside the curve: $N = 0$, $Z = 0$, stable.
- **$K = 12$.** The crossing is at $-1.5$. The curve goes round $-1$ twice clockwise: $N = 2$, $Z = 2$, unstable.

The limit is $K = 8$, where the curve passes through $-1$. The closed-loop equation $(s+1)^3 + K = 0$ confirms it. Its roots are $-2.59$ and $-0.21 \pm 1.37\mathrm{j}$ for $K = 4$, and $-3.29$ and $+0.14 \pm 1.98\mathrm{j}$ for $K = 12$: two poles on the right, as counted. For $K = 8$ two roots are $\pm\mathrm{j}\sqrt3$, the frequency of the crossing.

![Nyquist plots, with the point $-1$ marked by a cross. Thick lines are positive frequencies, thin lines negative ones, and arrows show increasing $\omega$. Left: $K/(s+1)^3$ for $K=12$ (solid) and $K=4$ (dashed). Centre: the same curves near $-1$, crossing the axis at $-1.5$ and $-0.5$. Right: $2/(s-1)$, which goes round $-1$ once counterclockwise.](../../../figures/control-engineering/classical-control/nyquist-plot-three-lags.svg)

## An unstable plant and two extensions

**Open-loop unstable plant.** Let $L(s) = K/(s-1)$ with $K > 0$. It has one pole at $s = +1$, so $P = 1$ and stability needs $N = -1$. The curve is a circle whose diameter runs from $-K$ to $0$ on the real axis, travelled counterclockwise. For $K = 2$ it encloses $-1$, so $Z = -1 + 1 = 0$. For $K < 1$ it does not, and $Z = 1$. The direct check is $s - 1 + K = 0$, which gives $s = 1 - K$, negative exactly when $K > 1$. Here *too little* gain is dangerous, and an encirclement is what we want.

**Poles on the imaginary axis.** An integrator puts a pole at $s = 0$, on the contour. Go round it with a small semicircle $s = \varepsilon e^{\mathrm{j}\theta}$ on the right, with $\theta$ from $-90^\circ$ to $+90^\circ$, so that the pole is not counted in $P$. Near it $L \approx k/s = (k/\varepsilon)e^{-\mathrm{j}\theta}$. For $k > 0$ the image is a very large clockwise half-circle through the positive real axis, which closes the plot and must be included in the count.

**Dead time.** A delay $\tau$ multiplies $L$ by $e^{-s\tau}$. The function is no longer rational, but on the right half-plane $|e^{-s\tau}| \le 1$, so the large semicircle still maps to the origin and the count still holds. On the curve, the delay turns each point clockwise by $\omega\tau$ without changing its modulus. In the example with $K = 4$, $|L| = 1$ at $\omega = 1.23\unit{rad/s}$, where the phase is $-152.9^\circ$. Only $27.1^\circ$, or $0.474\unit{rad}$, are left before $-180^\circ$, so the loop becomes unstable when $\tau$ exceeds $0.474/1.233 = 0.38\unit{s}$. The [Routh-Hurwitz criterion](routh-hurwitz-criterion.md), which needs a polynomial, cannot treat this case exactly.

## Checks and common mistakes

- **Dimensions.** $L$ must be dimensionless to be compared with $-1$. If it has units, a block such as the sensor has been left out.
- **Zero gain.** For $K \to 0$ the curve shrinks to the origin, $N = 0$ and $Z = P$: without feedback the poles are those of the open loop.
- **Forgetting $P$.** "No encirclement means stable" holds for $P = 0$ only.
- **Counting half the curve.** With $\omega \ge 0$ alone, the count comes out as half of $N$. Reflect the curve first.
- **Plotting the wrong function.** The curve is the open loop $L$, not the closed loop $L/(1+L)$.
- **Hidden cancellations.** If a controller zero cancels an unstable plant pole, that pole disappears from $L$ but stays in the system. The criterion applied to the simplified $L$ does not see it.

The criterion applies to linear time-invariant loops. It gives a yes or no and a number of poles. How *close* the curve comes to $-1$ is the subject of [gain and phase margins](gain-and-phase-margins.md). [Describing functions](../digital-and-nonlinear-control/describing-functions.md) extend the idea, approximately, to relays and saturation, and [robust control](../digital-and-nonlinear-control/robust-control.md) uses the distance from $-1$ to allow for an uncertain model.
