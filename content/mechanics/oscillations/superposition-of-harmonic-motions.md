---
id: mechanics/oscillations/superposition-of-harmonic-motions
title: "Superposition of harmonic motions"
summary: "Adding oscillations along the same line (beats) and along perpendicular lines (Lissajous figures)."
prerequisites: [mechanics/oscillations/harmonic-oscillator]
tags: [oscillations, superposition]
aliases: [sovrapposizione di moti armonici, composizione di moti armonici]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Two tuning forks sound together, and your eardrum has to follow both at once. A boat bobs on two swells arriving from different storms. In each case one object carries out several oscillations at the same time, and its displacement is simply their sum. The result can be another plain oscillation, a throbbing one, or a curve drawn in the plane. The picture that explains most of it is a set of **rotating arrows**: each oscillation is the shadow of an arrow turning at a steady rate, and adding oscillations means adding arrows.

## Why oscillations add

The [harmonic oscillator](harmonic-oscillator.md) obeys $\ddot x + \omega_0^2x = 0$, where the unknown appears only to the first power. If $x_1$ and $x_2$ are solutions, then

$$
\frac{\dd^2}{\dd t^2}(x_1 + x_2) + \omega_0^2(x_1 + x_2) = (\ddot x_1 + \omega_0^2x_1) + (\ddot x_2 + \omega_0^2x_2) = 0 ,
$$

so the sum is a solution too. With two driving forces $F_1$ and $F_2$, the same step shows that the response to $F_1 + F_2$ is the sum of the separate responses. This is the **superposition principle**. It belongs to *linear* equations. An [anharmonic](anharmonic-oscillations.md) term such as $x^3$ breaks it, since $(x_1 + x_2)^3 \neq x_1^3 + x_2^3$ in general.

## Same line, same frequency: phasors

Let two motions along $x$ have the same angular frequency $\omega$ (in $\mathrm{rad/s}$), amplitudes $A_1$ and $A_2$ (in metres) and phases $\varphi_1$ and $\varphi_2$ (in radians):

$$
x = A_1\cos(\omega t + \varphi_1) + A_2\cos(\omega t + \varphi_2) .
$$

Draw each term as an arrow of length $A_i$ at the angle $\omega t + \varphi_i$ from the horizontal axis. Its horizontal component is the displacement. Such an arrow is called a **phasor**. Both turn at the same rate, so the angle between them stays fixed and the parallelogram they span turns rigidly. Its diagonal is an arrow of constant length $A$ turning at the same $\omega$, so

$$
x = A\cos(\omega t + \varphi) .
$$

The components of the diagonal at $t = 0$ are $C = A_1\cos\varphi_1 + A_2\cos\varphi_2$ and $S = A_1\sin\varphi_1 + A_2\sin\varphi_2$. Hence $\varphi$ is the angle with $\cos\varphi = C/A$ and $\sin\varphi = S/A$. Squaring and adding, with $\cos\varphi_1\cos\varphi_2 + \sin\varphi_1\sin\varphi_2 = \cos(\varphi_2 - \varphi_1)$,

$$
A^2 = C^2 + S^2 = A_1^2 + A_2^2 + 2A_1A_2\cos(\varphi_2 - \varphi_1) .
$$

In phase the amplitudes add, $A = A_1 + A_2$. In antiphase they subtract, $A = |A_1 - A_2|$. A quarter of a cycle apart they combine like the sides of a right triangle.

**Worked example.** Take $A_1 = 3.0\unit{cm}$ with $\varphi_1 = 0$ and $A_2 = 4.0\unit{cm}$ with $\varphi_2 = 60^\circ$. Then $A^2 = 9 + 16 + 24\cos60^\circ = 37\unit{cm^2}$ and $A = 6.08\unit{cm}$, less than the $7\unit{cm}$ of motions in phase. The components are $C = 3 + 4\cos60^\circ = 5.0\unit{cm}$ and $S = 4\sin60^\circ = 3.46\unit{cm}$, so $\varphi = 34.7^\circ$, between the two phases and closer to that of the larger motion.

![Left: the phasors of 3 cm and 4 cm, 60 degrees apart, and their sum, the diagonal of the parallelogram, 6.08 cm long at 34.7 degrees. Right: the same two oscillations (thin solid and dashed) and their sum (thick) over one period. The sum is again a sinusoid of the same period, and peaks 34.7 degrees of a cycle before the first oscillation.](../../../figures/mechanics/oscillations/phasor-addition.svg)

## Same line, different frequencies: beats

If the frequencies differ, one phasor gains on the other and the parallelogram opens and closes. For equal amplitudes, use $\cos a + \cos b = 2\cos\frac{a - b}2\cos\frac{a + b}2$:

$$
A\cos\omega_1t + A\cos\omega_2t = 2A\cos\left(\frac{\omega_1 - \omega_2}2\,t\right)\cos\left(\frac{\omega_1 + \omega_2}2\,t\right) .
$$

When $\omega_1$ and $\omega_2$ are close, the second factor is a fast oscillation at the average frequency and the first a slow envelope. The envelope has frequency $|f_1 - f_2|/2$, with $f = \omega/2\pi$, but the ear hears a maximum each time its *size* is largest, whether positive or negative. That happens twice per cycle of the envelope, so the **beat frequency** is

$$
f_\text{beat} = |f_1 - f_2| .
$$

Two strings at $440$ and $442\unit{Hz}$ are heard as one note at $441\unit{Hz}$ whose loudness swells twice per second. Tuning one string until the beats slow down and stop makes the two frequencies equal.

![Beats: the sum of two oscillations of slightly different frequencies is a fast oscillation whose amplitude is modulated by a slow envelope. Here the maxima come twice per second, so the two frequencies differ by 2 Hz.](../../../figures/mechanics/oscillations/beats.svg)

Unequal amplitudes give beats without silence. The angle between the phasors is $(\omega_1 - \omega_2)t$ plus a constant, so the length of the diagonal swings between $A_1 + A_2$ and $|A_1 - A_2|$. If the second string has $0.6$ of the amplitude of the first, the amplitude varies between $1.6$ and $0.4$ in the same unit, and the intensity, proportional to its square, by a factor $16$.

## Perpendicular lines: Lissajous figures

Now let a point oscillate along $x$ and $y$ at once, as a pendulum bob does when it is free to swing in both directions:

$$
x = A\cos\omega_xt, \qquad y = B\cos(\omega_yt + \delta) .
$$

**Equal frequencies.** Expand $y/B = \cos\omega t\cos\delta - \sin\omega t\sin\delta$ and replace $\cos\omega t$ by $x/A$. This gives $\sin\omega t\sin\delta = (x/A)\cos\delta - y/B$. Multiply $\sin^2\omega t + \cos^2\omega t = 1$ by $\sin^2\delta$ and insert both expressions:

$$
\frac{x^2}{A^2} - \frac{2xy}{AB}\cos\delta + \frac{y^2}{B^2} = \sin^2\delta .
$$

The path is an ellipse inside the rectangle of sides $2A$ and $2B$. For $\delta = 0$ or $\pi$ it closes up into a diagonal line. For $\delta = \pm\pi/2$ its axes lie along $x$ and $y$, and with $A = B$ it is a circle. Where it crosses $x = 0$, $|y| = B|\sin\delta|$, which lets one read the phase difference from the picture.

**Different frequencies.** If $\omega_x/\omega_y = p/q$ with $p$ and $q$ whole numbers without common factors, the point returns to its start after $p$ oscillations along $x$ and $q$ along $y$, and the curve closes. It is a **Lissajous figure**. In general it touches each vertical side of the rectangle $p$ times and each horizontal side $q$ times; for special phases it collapses into an arc run back and forth. If the ratio is irrational the curve never closes and passes as close as one likes to every point of the rectangle.

![Lissajous figures for frequency ratios $\omega_x : \omega_y$ of 1:1, 1:2 and 2:3 with a phase difference of $\pi/4$. Counting the points of contact with a vertical and a horizontal side gives back the ratio.](../../../figures/mechanics/oscillations/lissajous.svg)

If the ratio is almost simple, the figure turns slowly through all its shapes. For $100.0$ and $100.2\unit{Hz}$ the phase difference grows by a full cycle in $1/0.2 = 5.0\unit{s}$, so a small frequency difference can be timed with a stopwatch.

## Checks and common mistakes

- **Limits.** With $A_2 = 0$ the phasor formula gives $A = A_1$. With $\varphi_2 = \varphi_1$ it gives $A = A_1 + A_2$. When $f_1 \to f_2$ the beats become infinitely slow and the steady sum returns.
- **Adding amplitudes as plain numbers.** $3 + 4 = 7$ holds only in phase. For many oscillations with random phases the cross terms average to zero, so it is the *squares* that add: $N$ equal amplitudes $A$ give a mean square $NA^2$.
- **Halving the beat frequency.** The factor $\tfrac12$ is in the envelope, not in what is heard.
- **Expecting a third tone in the sum.** The sum contains just the two original frequencies. The beat is a change of strength, not an oscillation at $f_1 - f_2$; a nonlinear detector is needed to produce one.
- **Taking $\varphi$ from the tangent alone.** $S/C$ leaves two angles; the signs of $C$ and $S$ choose.

## Connections

Sums of more terms lead a long way. A periodic motion of period $T$, if reasonably smooth, is a sum of harmonic motions with frequencies $n/T$, its [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md). By superposition, a linear [driven oscillator](driven-oscillator.md) can then be solved one harmonic at a time. [Coupled oscillators](coupled-oscillators.md) exchange energy by the beats of two normal modes. For waves, where the phase difference depends on position, the same phasor sum gives [interference](../mechanical-waves/superposition-of-waves.md).
