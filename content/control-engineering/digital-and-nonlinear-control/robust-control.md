---
id: control-engineering/digital-and-nonlinear-control/robust-control
title: "Robust control"
summary: "Keeping stability and performance when the model is uncertain: sensitivity functions, the small-gain theorem and the waterbed effect."
prerequisites: [control-engineering/state-space-control/state-space-models, control-engineering/classical-control/gain-and-phase-margins]
tags: [control, robustness, sensitivity, uncertainty]
aliases: ["controllo robusto", "funzione di sensitività", "teorema del piccolo guadagno"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Bode's sensitivity integral"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Bode%27s_sensitivity_integral
    license: CC-BY-SA-4.0
    note: "Checked in words: role of unstable loop poles, simpler identity for a stable loop with at least two more poles than zeros, waterbed effect. Formulas not visible."
---

A model is a compromise. It leaves out small delays, vibrations and ageing, and its numbers come from measurements with errors. A controller must therefore work not for one plant but for a whole family of plants around the model. **Robust control** makes this demand precise. It describes the family by saying how large the error of the model may be at each frequency, and then asks for conditions under which *every* member of the family gives a stable loop with acceptable performance. Two ideas come out of it. The loop must have little gain where the model is poor. And feedback cannot reduce disturbances everywhere: pushed down at some frequencies, they rise at others, like the water in a waterbed.

## Sensitivity functions

Let $L(s) = P(s)C(s)$ be the loop transfer function of a plant $P$ and a controller $C$ with negative feedback. Define

$$
S(s) = \frac{1}{1 + L(s)}, \qquad T(s) = \frac{L(s)}{1 + L(s)} .
$$

$S$ is the **sensitivity**, $T$ the **complementary sensitivity**. Both are dimensionless functions of $s$, in $\mathrm{rad/s}$.

- A disturbance $d$ added to the output appears there as $Sd$. Feedback helps where $|S| < 1$ and does harm where $|S| > 1$.
- The measured output follows the reference as $Tr$, and it follows the sensor noise $n$ as $-Tn$.
- If the plant changes by a small relative amount $\dd P/P$, then $T$ changes by $\dd T/T = S\,\dd P/P$. To see it, take the logarithm of $T = PC/(1 + PC)$ and differentiate: $\dd T/T = \dd P/P - C\,\dd P/(1 + PC) = (1 - T)\,\dd P/P$.

Adding the two definitions gives

$$
S(s) + T(s) = 1 .
$$

At one frequency both cannot be small. The usual compromise is $|S|$ small at low frequencies, where references and loads act, and $|T|$ small at high frequencies, where noise and model errors dominate. The largest value of $|S(\mathrm{j}\omega)|$ is the peak sensitivity $M_s$ of the [gain and phase margins](../classical-control/gain-and-phase-margins.md) page, the inverse of the shortest distance from the Nyquist curve to $-1$.

## Robust stability

Describe the true plant by a **multiplicative uncertainty**:

$$
P_\text{true}(s) = P(s)\,\bigl[1 + W(s)\,\Delta(s)\bigr], \qquad |\Delta(\mathrm{j}\omega)| \le 1 .
$$

Here $\Delta$ is any stable transfer function within the bound. The known stable weight $W$ gives the size of the relative error: $|W(\mathrm{j}\omega)| = 0.2$ means that the response may be wrong by $20\%$, with any phase. $W$ usually grows with frequency.

Suppose the nominal loop is stable. The true loop has $L_\text{true} = L(1 + W\Delta)$, so

$$
1 + L_\text{true} = 1 + L + LW\Delta = (1 + L)\,(1 + TW\Delta) .
$$

By the [Nyquist criterion](../classical-control/nyquist-stability-criterion.md), and because $W\Delta$ adds no unstable poles, the true loop is stable if $1 + L_\text{true}$ turns about the origin as many times as $1 + L$. This is certain if the second factor makes no turn. It makes none if $|TW\Delta| < 1$ at every frequency, since $1 + TW\Delta$ then stays inside a circle of radius less than $1$ around $1$. For all admissible $\Delta$ this requires

$$
|T(\mathrm{j}\omega)| < \frac{1}{|W(\mathrm{j}\omega)|} \qquad \text{at every } \omega .
$$

The condition is also necessary for the whole family: if it fails at some frequency, a $\Delta$ with the right phase there puts the true curve on $-1$.

**Small-gain theorem.** The argument is a case of a general one. Write $\lVert M\rVert_\infty$ for the largest value of $|M(\mathrm{j}\omega)|$ over all frequencies. If $M$ and $\Delta$ are stable and

$$
\lVert M\rVert_\infty\,\lVert\Delta\rVert_\infty < 1 ,
$$

the feedback loop formed by $M$ and $\Delta$ is stable. A signal that gets weaker at each trip round the loop cannot sustain itself. The phase does not matter, and neither does the sign of the feedback. Here $M = TW$. For systems with several inputs and outputs the modulus is replaced by the largest [singular value](../../algebra/linear-algebra/singular-value-decomposition.md).

## Worked example: a neglected delay

Take the servo with $K_v = 4\unit{s^{-1}}$,

$$
L(s) = \frac{4}{s(0.5s+1)(0.1s+1)} ,
$$

and suppose the model ignored a delay $\tau$. The true loop contains $e^{-\mathrm{j}\omega\tau} = 1 + (e^{-\mathrm{j}\omega\tau} - 1)$, so the relative error is

$$
|e^{-\mathrm{j}\omega\tau} - 1| = 2\left|\sin\frac{\omega\tau}{2}\right| .
$$

It is about $\omega\tau$ at low frequencies and reaches $2$, an error of $200\%$, at $\omega = \pi/\tau$. Stability is guaranteed while $|T|$ stays below the inverse of this quantity. Computing $|T|$ numerically, its peak is $2.32$ at $2.58\unit{rad/s}$. The two curves first touch, near $2.7\unit{rad/s}$, for $\tau = 0.164\unit{s}$. The exact limit, from the delay margin, is $0.181\unit{s}$. The robust test is on the safe side by $9\%$, because it allows for errors of the same size with any phase.

A constant gain error shows a stronger case of this caution. With $|W|$ constant the test allows $|W| < 1/2.32 = 0.43$. Yet the gain can really be tripled, an error of $+200\%$, before the loop reaches the limit of stability. A family that contains only real gains is much smaller than one that contains every phase. A good description of the uncertainty matters as much as a good controller.

![Left: logarithm of the sensitivity against frequency on a linear axis, for the servo with gains of 4 and 2 per second. For gain 4 the shaded areas below and above zero are equal. Right: complementary sensitivity $|T|$ for gain 4 (solid) and the robust stability bounds for two neglected delays. The bound for 0.164 s touches the peak of $|T|$; the bound for 0.08 s leaves room.](../../../figures/control-engineering/digital-and-nonlinear-control/waterbed-and-robust-bound.svg)

## The waterbed effect

Suppose the closed loop is stable, $L$ has no poles in the open right half-plane, and it has at least two more poles than zeros. **Bode's sensitivity integral** then states that

$$
\int_0^\infty \ln|S(\mathrm{j}\omega)|\,\dd\omega = 0 .
$$

*Derivation.* $S$ has no poles on the right because the loop is stable. It has no zeros there, because these are the poles of $L$. So $\ln S$ is analytic in the right half-plane, and by [Cauchy's theorem](../../analysis/complex-analysis/cauchy-integral-theorem-and-formula.md) its integral vanishes on a contour made of the imaginary axis and a large semicircle of radius $R$. On the semicircle $L$ is small and falls at least as $1/R^2$, so $\ln S = -\ln(1 + L) \approx -L$. The length of the arc is $\pi R$, and its contribution goes to zero as $1/R$. A pole of $L$ at $s = 0$ gives $S$ a zero there; a small semicircle of radius $\varepsilon$ around it contributes a term of order $\varepsilon\ln\varepsilon$, which also vanishes. The integral along the axis from $-\infty$ to $+\infty$ is therefore zero. At $-\omega$ the value of $\ln S$ is the complex conjugate of that at $+\omega$: the arguments cancel, and twice the integral of $\ln|S|$ remains.

In the figure the area below zero must equal the area above. A higher gain makes both larger:

| $K_v$ ($\mathrm{s^{-1}}$) | $\lvert S\rvert$ at $0.5\unit{rad/s}$ | each area (rad/s) | $M_s$ |
|---|---|---|---|
| 2 | 0.27 | 1.65 | 1.77 |
| 4 | 0.13 | 2.77 | 2.72 |
| 8 | 0.066 | 4.51 | 7.11 |

From $2$ to $8\unit{s^{-1}}$ slow disturbances are reduced four times more, but the peak grows by the same factor, and a disturbance near $3.7\unit{rad/s}$ is amplified seven times. If $L$ has unstable poles $p_i$, the right-hand side becomes $\pi\sum\mathrm{Re}\,p_i > 0$: stabilising an unstable plant costs additional amplification.

In principle the positive area could be spread thinly over an endless range. In practice $L$ must be negligible beyond the frequency where the model is no longer valid. The area has to fit in a limited band, and this forces a peak.

## Checks, mistakes and connections

- **Limiting case.** For $W \to 0$ the robust condition always holds, and nominal stability is enough.
- **Good margins are not enough.** Gain and phase margins test two particular errors. The condition on $|T|$ covers combined errors at every frequency.
- **Drawing the areas on a logarithmic axis.** The integral uses $\dd\omega$, so the two areas look equal only on a linear frequency axis.
- **Applying the integral outside its conditions.** For $L = K/(s+1)$, with one more pole than zeros, $|S| < 1$ at every frequency and the integral is negative. Real loops have further lags at high frequencies, and the trade returns.
- **Forgetting performance.** Robust stability does not limit the size of $S$ for the perturbed loop. If the specification is $|W_1S| < 1$ for every member of the family, the condition becomes $|W_1S| + |WT| < 1$ at every frequency.

The [state-space model](../state-space-control/state-space-models.md) makes these ideas computable. The peak $\lVert G\rVert_\infty$ of a stable $G(s) = C(sI - A)^{-1}B$ is below $\gamma$ exactly when the matrix

$$
\begin{pmatrix} A & BB^\mathsf{T}/\gamma^2 \\ -C^\mathsf{T}C & -A^\mathsf{T} \end{pmatrix}
$$

has no eigenvalues on the imaginary axis, a test that needs no frequency grid. Design methods called $H_\infty$ search for the controller that minimises such a peak. In simpler cases [lead and lag compensators](../classical-control/lead-and-lag-compensators.md) are enough to shape $L$ until $|S|$ and $|T|$ lie within their bounds.
