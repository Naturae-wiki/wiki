---
id: control-engineering/classical-control/routh-hurwitz-criterion
title: "Routh-Hurwitz criterion"
summary: "Deciding from the coefficients of a polynomial, without finding its roots, whether all of them lie in the left half-plane."
prerequisites: [signals-and-systems/linear-systems/poles-and-zeros, control-engineering/classical-control/block-diagrams]
tags: [control, stability, polynomials, routh-array]
aliases: [criterio di Routh-Hurwitz, criterio di Routh, tabella di Routh]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Routh-Hurwitz stability criterion"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Routh%E2%80%93Hurwitz_stability_criterion
    license: CC-BY-SA-4.0
    note: "Checked: sign changes in the first column count the unstable roots; a row of zeros is treated with the derivative of the auxiliary polynomial above it."
---

A feedback loop is useful only if it is stable, and it is stable when every [pole](../../signals-and-systems/linear-systems/poles-and-zeros.md) of the closed loop has a negative real part. The poles are the roots of a polynomial, and a computer finds them at once when the coefficients are numbers. A designer often has a different question: for *which values* of a gain are all the roots in the left half-plane? The **Routh-Hurwitz criterion** answers it. It turns the coefficients into a small table by simple arithmetic, and the signs in the first column of that table tell how many roots are on the wrong side. The roots themselves are never computed.

## What is being tested

For a loop with unity feedback and open-loop transfer function $L(s) = N(s)/D(s)$, the rules of [block diagrams](block-diagrams.md) give the closed-loop transfer function $L/(1+L) = N/(D+N)$. Its poles are the roots of the **characteristic polynomial** $D(s) + N(s)$, provided $N$ and $D$ share no factor. Write it as

$$
p(s) = a_n s^n + a_{n-1}s^{n-1} + \dots + a_1 s + a_0 , \qquad a_n > 0 ,
$$

with real coefficients. The variable $s = \sigma + \mathrm{j}\omega$ is in $\mathrm{s^{-1}}$, and $\mathrm{j}$ is the imaginary unit. A root with real part $\sigma$ gives a response term that varies as $e^{\sigma t}$, so $\sigma < 0$ means decay.

A quick test comes first. If all roots have negative real parts, $p$ is $a_n$ times factors of the form $s + \alpha$ and $s^2 + 2\alpha s + \alpha^2 + \beta^2$ with $\alpha > 0$. All their coefficients are positive, so all the $a_k$ are positive too. A missing or negative coefficient therefore proves that some root is not in the left half-plane. For $n \le 2$ positive coefficients are also sufficient. For $n \ge 3$ they are not, and the table is needed.

## The Routh array

Write the coefficients alternately in two rows, then build each new row from the two above it:

$$
\begin{array}{c|cccc}
s^n & a_n & a_{n-2} & a_{n-4} & \cdots \\
s^{n-1} & a_{n-1} & a_{n-3} & a_{n-5} & \cdots \\
s^{n-2} & b_1 & b_2 & b_3 & \cdots \\
\vdots & \vdots & \vdots & & \\
s^0 & a_0 & & &
\end{array}
\qquad
b_1 = \frac{a_{n-1}a_{n-2} - a_n a_{n-3}}{a_{n-1}} , \quad
b_2 = \frac{a_{n-1}a_{n-4} - a_n a_{n-5}}{a_{n-1}} .
$$

Missing entries count as zero. The same rule, applied to rows $s^{n-1}$ and $s^{n-2}$, gives row $s^{n-3}$, and so on down to $s^0$. The divisor is always the first element of the row just above the new one, called the *pivot*.

**Criterion.** If no element of the first column is zero, the number of roots with positive real part equals the number of sign changes down the first column, and no root lies on the imaginary axis. With $a_n > 0$, all roots are in the left half-plane exactly when the whole first column is positive.

For a cubic the first column is $a_3,\ a_2,\ (a_2a_1 - a_3a_0)/a_2,\ a_0$. The conditions become

$$
a_3, a_2, a_0 > 0 \quad\text{and}\quad a_2a_1 > a_3a_0 .
$$

## Why it works

One step of the table replaces $p$, of degree $n$, by a polynomial $q$ of degree $n-1$ whose coefficients are the second and third rows. We show that this step removes exactly one root, and that we know on which side it was.

1. Split $p = p_0 + p_1$, where $p_0 = a_ns^n + a_{n-2}s^{n-2} + \dots$ comes from the first row and $p_1 = a_{n-1}s^{n-1} + a_{n-3}s^{n-3} + \dots$ from the second.
2. Let $c = a_n/a_{n-1}$. Then $p_0 - c\,s\,p_1$ has no $s^n$ term, and its next coefficient is $a_{n-2} - a_na_{n-3}/a_{n-1} = b_1$. It is the third row, so $q = p_1 + (p_0 - c\,s\,p_1)$.
3. Join $p$ to $q$ continuously: $q_\lambda = p - \lambda c\,s\,p_1$, with $\lambda$ going from $0$ to $1$.
4. Look at the imaginary axis. One of $p_0$ and $p_1$ is even in $s$ and the other is odd, so at $s = \mathrm{j}\omega$ one is real and the other imaginary. The product $s\,p_1$ has the parity of $p_0$. Hence $q_\lambda(\mathrm{j}\omega) = 0$ requires $p_1 = 0$ and $p_0 - \lambda c\,s\,p_1 = 0$ separately, that is $p_1 = p_0 = 0$, which means $p(\mathrm{j}\omega) = 0$.
5. If $p$ has no root on the axis, then no $q_\lambda$ has one. Roots move continuously with $\lambda$, so none can cross from one half-plane to the other.
6. The leading coefficient of $q_\lambda$ is $(1-\lambda)a_n$, which vanishes at $\lambda = 1$. One root therefore escapes to infinity. For large $|s|$ the two leading terms dominate, $(1-\lambda)a_ns^n + a_{n-1}s^{n-1} \approx 0$, so this root is $s \approx -a_{n-1}/[(1-\lambda)a_n]$. It leaves through the left if $a_{n-1}$ and $a_n$ have the same sign, and through the right if their signs differ.

So $p$ has as many right half-plane roots as $q$, plus one if the sign changes between the first two rows. Repeat until only a constant is left, and the sign changes have counted all the right half-plane roots. The assumption in step 5 is safe: by step 4 a root on the axis would be shared by every later polynomial, including the final nonzero constant, which has none.

## Worked example: the largest gain of a servo

A motor turns a shaft to a commanded angle. The open loop is

$$
L(s) = \frac{K_v}{s\,(0.5s+1)(0.1s+1)} ,
$$

with a mechanical time constant of $0.5\unit{s}$, an electrical one of $0.1\unit{s}$ and a gain $K_v$ in $\mathrm{s^{-1}}$. The characteristic equation is $s(0.5s+1)(0.1s+1) + K_v = 0$. Multiplied by $20$, it reads

$$
s^3 + 12s^2 + 20s + 20K_v = 0 .
$$

$$
\begin{array}{c|cc}
s^3 & 1 & 20 \\
s^2 & 12 & 20K_v \\
s^1 & (240 - 20K_v)/12 & 0 \\
s^0 & 20K_v &
\end{array}
$$

The first column is positive for $0 < K_v < 12\unit{s^{-1}}$. At $K_v = 15\unit{s^{-1}}$ the third element is $-5$: the signs are $+,+,-,+$, two changes, so two poles are in the right half-plane. The numerical roots agree: $-12.35$ and $0.174 \pm 4.93\,\mathrm{j}$.

![Closed-loop poles and step responses of the servo for three gains. Shaded: the unstable half-plane. At 4 per second the oscillation decays, at the Routh limit of 12 per second it persists, and at 15 per second it grows.](../../../figures/control-engineering/classical-control/routh-hurwitz-gain-limit.svg)

**At the limit**, $K_v = 12\unit{s^{-1}}$, the whole $s^1$ row is zero. A row of zeros means that the row above, read as an *auxiliary polynomial*, divides $p$. Here it is $12s^2 + 240$, with roots $s = \pm\mathrm{j}\sqrt{20} = \pm 4.47\,\mathrm{j}\unit{rad/s}$. The loop oscillates with period $2\pi/4.47 = 1.40\unit{s}$, as in the figure. The table thus gives both the critical gain and the frequency of oscillation there. To finish the table, replace the zero row by the derivative of the auxiliary polynomial, $24s$. The first column becomes $1, 12, 24, 240$, with no sign change, so no root is strictly on the right.

**A margin** can be tested too. To require that every pole has real part below $-0.5\unit{s^{-1}}$, substitute $s = z - 0.5$ and apply the table to the polynomial in $z$:

$$
z^3 + 10.5z^2 + 8.75z + (20K_v - 7.125) = 0 .
$$

The cubic conditions give $0 < 20K_v - 7.125 < 10.5 \times 8.75 = 91.875$, so $0.356 < K_v < 4.95\unit{s^{-1}}$. The demand for faster decay has cut the upper limit to less than half.

## Checks, special cases and common mistakes

- **Dimensions.** The coefficient $a_k$ carries $\mathrm{s}^k$ relative to $a_0$, so $a_2a_1$ and $a_3a_0$ have the same dimensions and can be compared.
- **Limiting case.** If the electrical lag is neglected, the polynomial is $0.5s^2 + s + K_v$, stable for every positive gain. The limit of $12\unit{s^{-1}}$ exists because of the small lag, so a neglected time constant can hide an instability.
- **"All coefficients are positive, so it is stable."** Take $s^4 + 2s^3 + 3s^2 + 4s + 5$. The first column is $1, 2, 1, -6, 5$: two sign changes, and indeed two roots are $0.288 \pm 1.416\,\mathrm{j}$.
- **A zero pivot in a row that is not all zero.** Replace the zero by a small $\varepsilon > 0$, continue, and take signs as $\varepsilon \to 0$. For $s^4 + s^3 + 2s^2 + 2s + 3$ the first column is $1, 1, \varepsilon, 2 - 3/\varepsilon, 3$. The fourth element is negative, so there are two right half-plane roots. This is a different case from a full row of zeros, and it already rules out stability.
- **Testing the wrong polynomial.** The table must be applied to $D + N$, the closed loop, not to the open-loop denominator $D$.

The test needs a polynomial with real coefficients. A pure delay adds a factor $e^{-s\tau}$, which must first be approximated by a ratio of polynomials, or handled by the [Nyquist criterion](nyquist-stability-criterion.md). The criterion also gives a yes or no, not a quality: at $K_v = 4\unit{s^{-1}}$ the servo is stable, but the figure shows a strongly oscillating [transient response](transient-response.md).

The [root locus](root-locus.md) shows how the poles travel to the limit found here, and [gain and phase margins](gain-and-phase-margins.md) measure the distance from it. The same servo returns in [steady-state error](steady-state-error.md), where accuracy asks for a high gain and this criterion sets the ceiling.
