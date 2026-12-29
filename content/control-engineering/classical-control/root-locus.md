---
id: control-engineering/classical-control/root-locus
title: "Root locus"
summary: "The paths of the closed-loop poles as the gain grows, with the rules to sketch them and read off a suitable gain."
prerequisites: [control-engineering/classical-control/transient-response, control-engineering/classical-control/routh-hurwitz-criterion, control-engineering/classical-control/block-diagrams]
tags: [control, root-locus, poles, gain-selection]
aliases: ["luogo delle radici", "metodo di Evans"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Root locus analysis"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Root_locus_analysis
    license: CC-BY-SA-4.0
    note: "Checked: definition, angle and magnitude conditions, real-axis rule, lines of constant damping, effect of nearby zeros, no pure delay. Asymptote and breakaway formulas not checked."
---

Turn up the gain of a position controller and the motor first moves faster, then overshoots, then oscillates, and at last may shake without stopping. Each kind of behaviour corresponds to a position of the closed-loop poles in the complex plane. As the gain increases, the poles move, and they move along continuous curves. The set of these curves is the **root locus**. It shows at a glance what a change of gain can do and what it cannot. If no branch passes through the region you want, no value of the gain will give the response you want, and the controller needs a different structure.

## Definition

Take a loop with negative feedback, as in [block diagrams](block-diagrams.md), and write its loop transfer function as

$$
L(s) = K\,\frac{N(s)}{D(s)}, \qquad N(s) = \prod_{i=1}^{m}(s - z_i), \quad D(s) = \prod_{k=1}^{n}(s - p_k), \qquad m < n .
$$

Here $s = \sigma + \mathrm{j}\omega$ is the Laplace variable, in $\mathrm{s^{-1}}$, and $\mathrm{j}$ is the imaginary unit. The numbers $z_i$ and $p_k$ are the zeros and poles of the open loop, real or in conjugate pairs. The gain $K \ge 0$ multiplies polynomials with leading coefficient 1. Since $L$ is dimensionless, $K$ has the unit $\mathrm{s}^{-(n-m)}$.

The closed-loop poles are the solutions of $1 + L(s) = 0$, that is

$$
D(s) + K N(s) = 0 .
$$

The root locus is the set of all solutions as $K$ goes from $0$ to $\infty$. The polynomial has degree $n$ for every $K$, so there are $n$ branches.

For $K > 0$ the equation says $N(s)/D(s) = -1/K$, a negative real number. It splits into two conditions:

$$
\sum_{i=1}^m \arg(s - z_i) - \sum_{k=1}^n \arg(s - p_k) = 180^\circ + q\cdot 360^\circ, \qquad
K = \frac{\prod_k |s - p_k|}{\prod_i |s - z_i|} ,
$$

with $q$ an integer. The **angle condition** does not contain $K$. It alone decides whether a point belongs to the locus. The **magnitude condition** then gives the gain that puts a pole there: multiply the distances from the open-loop poles and divide by the distances from the zeros.

## The sketching rules and their reasons

1. **Start and end.** At $K = 0$ the equation is $D(s) = 0$, so the branches start at the open-loop poles. Dividing by $K$ gives $D/K + N = 0$, so as $K \to \infty$ $m$ branches end at the zeros. The other $n - m$ go to infinity.
2. **Symmetry.** The coefficients are real, so complex roots come in conjugate pairs and the locus is symmetric about the real axis.
3. **Real axis.** At a real point, each real pole or zero to its right contributes $180^\circ$, each one to its left contributes $0$, and a conjugate pair contributes a multiple of $360^\circ$. The angle condition therefore holds where the number of real poles and zeros to the right is odd.
4. **Asymptotes.** Expand for large $|s|$:

$$
\frac{D(s)}{N(s)} = s^{n-m} - \Big(\sum_k p_k - \sum_i z_i\Big)s^{n-m-1} + \dots \approx (s - \sigma_a)^{n-m}, \qquad
\sigma_a = \frac{\sum_k p_k - \sum_i z_i}{n - m} .
$$

   The right-hand expression has the same first two terms. Setting it equal to $-K$ gives straight lines that leave the real point $\sigma_a$ at the angles $(180^\circ + q\cdot360^\circ)/(n-m)$.

5. **Breakaway points.** Where branches meet, the polynomial $p = D + KN$ has a double root, so $p = 0$ and $p' = 0$ together. On the real axis this is the same as $\dd K/\dd s = 0$ for the function $K(s) = -D(s)/N(s)$. A solution counts only if it gives $K > 0$.
6. **Imaginary axis.** The gain and the frequency at which a branch crosses into the right half-plane follow from $s = \mathrm{j}\omega$, or from the [Routh-Hurwitz criterion](routh-hurwitz-criterion.md).

## Worked example: a servo

The motor used for the Routh criterion has

$$
L(s) = \frac{K_v}{s(0.5s+1)(0.1s+1)} = \frac{K}{s(s+2)(s+10)}, \qquad K = 20K_v ,
$$

with $K_v$ in $\mathrm{s^{-1}}$ and $K$ in $\mathrm{s^{-3}}$. The open-loop poles are $0$, $-2$ and $-10$, and there are no zeros. The closed-loop equation is

$$
s^3 + 12s^2 + 20s + K = 0 .
$$

- **Real axis:** the locus covers the segment from $-2$ to $0$ and everything to the left of $-10$.
- **Asymptotes:** $\sigma_a = (0 - 2 - 10)/3 = -4\unit{s^{-1}}$, at $\pm60^\circ$ and $180^\circ$. Two of them point to the right, so a large enough gain must destabilise the loop.
- **Breakaway:** $K(s) = -(s^3 + 12s^2 + 20s)$, so $3s^2 + 24s + 20 = 0$, with roots $-0.945$ and $-7.055$. The first gives $K = 9.03$. The second gives $K = -105$ and is discarded.
- **Crossing:** at $s = \mathrm{j}\omega$ the imaginary part is $\omega(20 - \omega^2) = 0$ and the real part is $K - 12\omega^2 = 0$. Hence $\omega = \sqrt{20} = 4.47\unit{rad/s}$ and $K = 240$, or $K_v = 12\unit{s^{-1}}$, as the Routh array says.

![Root loci in the complex plane. Crosses are open-loop poles, the open circle is a zero, dashed lines are asymptotes and the shaded half-plane is unstable. Left: the servo, with the dotted line of damping ratio 0.5, the design point (dot) and the crossings (squares). Right: with a zero added at $-3$ the branches bend to the left and stay in the stable half.](../../../figures/control-engineering/classical-control/root-locus-servo.svg)

**Choosing the gain.** Suppose we want a damping ratio $\zeta = 0.5$. From [transient response](transient-response.md), a pair with natural frequency $\omega_n$ satisfies $s^2 + 2\zeta\omega_n s + \omega_n^2 = 0$, here $s^2 + \omega_n s + \omega_n^2 = 0$. The sum of the three roots is $-12$, so the third root is $-(12 - \omega_n)$. Multiply the factors:

$$
(s^2 + \omega_n s + \omega_n^2)(s + 12 - \omega_n) = s^3 + 12s^2 + 12\omega_n s + \omega_n^2(12 - \omega_n) .
$$

Comparing the coefficients of $s$ gives $\omega_n = 20/12 = 1.667\unit{rad/s}$. The constant term gives $K = 1.667^2 \times 10.33 = 28.7$, so $K_v = 1.44\unit{s^{-1}}$. The poles are $-0.833 \pm 1.443\,\mathrm{j}$ and $-10.33$.

The magnitude condition confirms it. The distances from the upper pole to $0$, $-2$ and $-10$ are $1.667$, $1.856$ and $9.280$, whose product is $28.7$.

The third pole is about twelve times farther from the imaginary axis than the pair, so the pair should dominate. The second-order formula predicts an overshoot of $16.3\%$. A numerical step response of the full system gives $16.1\%$, with a $2\%$ settling time of $4.9\unit{s}$.

## What gain alone cannot do

In this servo the complex branches start at $-0.945$ and drift to the right. No gain gives an oscillating pair that decays faster than $e^{-0.945t}$. To go faster, the locus itself must change.

Add a zero at $-3$, as a proportional-derivative controller does. Now $n - m = 2$, the asymptotes are vertical, and $\sigma_a = (-12 + 3)/2 = -4.5\unit{s^{-1}}$. The characteristic polynomial becomes $s^3 + 12s^2 + (20 + K)s + 3K$, and the Routh condition $12(20 + K) > 3K$ holds for every $K > 0$. The zero has pulled the branches to the left. At $K = 50$ the poles are $-4.05 \pm 4.69\,\mathrm{j}$ and $-3.91$. A real controller also adds a fast pole, to limit the noise, and that changes the locus at high gain. This is the idea behind the derivative term in [PID control](pid-control.md) and the [lead compensator](lead-and-lag-compensators.md).

## Checks, common mistakes and limits

- **Dimensions.** In the example $K$ is a product of three distances in $\mathrm{s^{-1}}$, which agrees with its unit $\mathrm{s^{-3}}$.
- **Sum of the poles.** When $n - m \ge 2$, the term $KN$ does not touch the coefficient of $s^{n-1}$, so the sum of the closed-loop poles stays constant. In the example it is $-12$ for every gain: when the pair moves right, the real pole moves left. This is a quick test of a sketch.
- **Confusing $K$ with the controller gain.** The magnitude condition gives the $K$ of the factored form. Here it is 20 times $K_v$.
- **Forgetting the closed-loop zeros.** The locus shows poles only. A zero near the dominant poles changes the overshoot, so poles on the line $\zeta = 0.5$ do not guarantee $16\%$. Simulate the final design.
- **Cancelling an unstable pole.** A controller zero placed on a right half-plane pole removes a branch from the drawing, not the unstable mode from the machine.
- **Sign of the feedback.** For positive feedback, or $K < 0$, the angle condition becomes a multiple of $360^\circ$ and the locus is different.

The method needs a rational model and follows one parameter at a time. It is not limited to gains: any parameter that enters the characteristic equation linearly can play the role of $K$ after rearranging it into $D + KN = 0$. A pure delay adds infinitely many branches, and frequency methods are more convenient there. The [Nyquist criterion](nyquist-stability-criterion.md) and [gain and phase margins](gain-and-phase-margins.md) answer the same stability question from the frequency response. With full state feedback, [pole placement](../state-space-control/pole-placement.md) chooses the poles directly, without being tied to the branches of one gain.
