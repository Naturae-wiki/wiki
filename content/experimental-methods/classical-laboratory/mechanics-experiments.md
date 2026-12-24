---
id: experimental-methods/classical-laboratory/mechanics-experiments
title: Mechanics experiments
summary: Typical laboratory measurements in mechanics such as pendulums, free fall and elastic oscillations.
prerequisites: []
tags: [laboratory, measurement, pendulum, free-fall, oscillations, uncertainty]
aliases: [esperienze di laboratorio di meccanica, misura di g]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The first laboratory course in physics is usually built on a handful of mechanics experiments: timing a pendulum, dropping a ball through light gates, hanging masses on a spring and letting it oscillate. Their physics is simple, and that is the point. Because the theory is known, what is learned is how to measure: how to turn a law into a straight line that data can test, how to time something to a fraction of a percent with a hand-held stopwatch, how large each source of error is, and how to tell random scatter from a bias that repeating the measurement will never remove. Most of these experiments end with a value of the acceleration of gravity $g$ or of a spring constant $k$, which can be compared with an accepted value as a check on the whole procedure.

## The simple pendulum

A small heavy bob on a light string of length $L$, swinging through small angles, has period $T=2\pi\sqrt{L/g}$, as derived on the [simple pendulum](../../mechanics/oscillations/simple-pendulum.md) page. Solving for $g$,

$$
g=\frac{4\pi^2L}{T^2},
$$

where $L$ is measured from the pivot to the centre of the bob. Three practical rules make the measurement good.

- **Time many swings.** Human reaction time adds an error of order $0.1$ to $0.2\unit{s}$ to each start and stop of a stopwatch, but that error does not grow with the number of swings. Timing 20 swings and dividing by 20 makes it twenty times smaller per period. Start counting at zero as the bob passes the lowest point, where it moves fastest and its passage is sharpest.
- **Keep the amplitude small.** The formula assumes small angles. The true period is longer by a factor $1+\theta_0^2/16+\dots$ for an amplitude $\theta_0$ in radians, as shown on the page on the [large-amplitude pendulum](../../mechanics/oscillations/large-amplitude-pendulum.md): about $0.19\%$ at $10^\circ$ and $0.77\%$ at $20^\circ$ (panel b of the figure).
- **Use several lengths.** Plotting $T^2$ against $L$ should give a straight line through the origin with slope $4\pi^2/g$. A straight-line fit uses all the data at once, shows any point that is off, and, if an intercept is allowed, absorbs a constant error in where $L$ is measured from.

## Free fall and elastic oscillations

**Free fall.** A ball released from rest falls a height $h=\tfrac12gt^2$ in a time $t$ (see [free fall](../../mechanics/kinematics/free-fall.md)), so $g=2h/t^2$. Times are short, under half a second for a metre, so they are taken electronically: the ball is released by an electromagnet and stops a timer at a light gate or a contact plate. The release delay of the magnet, and the drag of the air for light balls, are the main biases; timing two different heights and using the difference removes a constant delay.

**Spring oscillations.** A mass $m$ hanging from a spring of stiffness $k$ stretches it by $\Delta x=mg/k$ at rest (the [spring force](../../mechanics/newtonian-dynamics/spring-force.md) balances the weight), and, displaced, oscillates with period $T=2\pi\sqrt{m/k}$ as a [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md). Measuring $k$ both ways, statically from extensions and dynamically from periods, tests the model. The spring's own mass $m_\text{s}$ also moves: in the usual approximation it adds $m_\text{s}/3$ to the oscillating mass, so $T=2\pi\sqrt{(m+m_\text{s}/3)/k}$.

## Uncertainties

Each measured quantity $x$ comes with an uncertainty $\delta x$. For a result of the form $g=4\pi^2L/T^2$, small relative errors add in quadrature when they are independent, each weighted by its power in the formula:

$$
\frac{\delta g}{g}=\sqrt{\left(\frac{\delta L}{L}\right)^2+\left(2\,\frac{\delta T}{T}\right)^2}.
$$

The factor 2 comes from $T^2$: differentiating, $\dd g/g=\dd L/L-2\,\dd T/T$. Random errors, such as the scatter of hand timing, shrink as the square root of the number of repetitions; systematic errors, such as a wrong length or a stopwatch that runs fast, do not shrink at all, and must be found by changing the method, as in the fit with an intercept or the two-height method above.

![(a) Squared period against length for an illustrative set of five pendulum lengths, each timed over 20 swings, with the least-squares line; the slope gives g. (b) Fractional increase of the period with amplitude: the exact result and the first correction, nearly the same below 30 degrees](../../../figures/experimental-methods/classical-laboratory/pendulum-g-measurement.svg)

## Worked examples

**One length.** A pendulum of length $L=1.000\pm0.002\unit{m}$ makes 20 swings in $40.10\pm0.20\unit{s}$, so $T=2.005\pm0.010\unit{s}$ and $g=4\pi^2\times1.000/2.005^2\approx9.82\unit{m/s^2}$. The relative uncertainty is $\sqrt{0.002^2+(2\times0.005)^2}\approx0.010$, so $g=9.82\pm0.10\unit{m/s^2}$. The timing dominates: halving $\delta L$ would hardly help, timing 40 swings would.

**Several lengths.** In panel (a), lengths of $0.30$ to $1.10\unit{m}$ give $T^2$ values from $1.22$ to $4.45\unit{s^2}$ (an illustrative set, made with small timing offsets of a few hundredths of a second). The least-squares slope is $4.035\pm0.026\unit{s^2/m}$, so $g=4\pi^2/4.035=9.78\pm0.06\unit{m/s^2}$, and the intercept, $-0.005\unit{s^2}$, is consistent with zero.

**Free fall.** For $h=1.000\unit{m}$, $t=\sqrt{2h/g}\approx0.452\unit{s}$. A timing error of $1\unit{ms}$ changes $g$ by $2\times0.001/0.452\approx0.44\%$, so the timer must be good to a fraction of a millisecond for a result as good as the pendulum's.

**Spring.** A $0.200\unit{kg}$ mass stretches a spring by $0.098\unit{m}$: $k=0.200\times9.81/0.098\approx20.0\unit{N/m}$. The predicted period is $2\pi\sqrt{0.200/20.0}\approx0.628\unit{s}$, but with a $30\unit{g}$ spring it is $2\pi\sqrt{0.210/20.0}\approx0.644\unit{s}$, a $2.5\%$ difference that a careful measurement easily sees.

## Checks

- **Dimensions.** $L/T^2$ is $\mathrm{m/s^2}$, and so is $h/t^2$; $m/k$ is $\mathrm{kg/(N/m)}=\mathrm{s^2}$.
- **Size of the neglected effects.** A bob of radius $r=2\unit{cm}$ on $L=1\unit{m}$ makes the pendulum a [physical pendulum](../../mechanics/oscillations/physical-pendulum.md), with moment of inertia larger by $\tfrac25mr^2$; this changes $g$ by only $2r^2/(5L^2)\approx0.016\%$. An amplitude of $10^\circ$ changes it by $0.38\%$, twice the period change. Comparing such estimates with the stated uncertainty shows which effects need correcting.
- **Agreement.** A result is consistent with an accepted value if they differ by less than about two combined uncertainties; $9.78\pm0.06$ against $9.81$ differs by half an uncertainty.

## Common mistakes

- **Measuring $L$ to the top of the bob,** not its centre.
- **Timing one swing,** or counting "one" at the start, which gives 21 swings for 20.
- **Large amplitudes,** which bias $g$ low because the period is too long.
- **Quoting too many digits:** the uncertainty fixes the last meaningful digit of the result.
- **Treating a systematic error as random:** repeating the same biased measurement only makes the wrong answer look more precise.

## Connections

These experiments test the physics of [simple](../../mechanics/oscillations/simple-pendulum.md) and [physical pendulums](../../mechanics/oscillations/physical-pendulum.md), the [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md) and [free fall](../../mechanics/kinematics/free-fall.md). The treatment of their data rests on the [Gaussian distribution](../../probability-and-statistics/probability/gaussian-distribution.md) and the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md), which justify adding independent errors in quadrature and averaging repeated readings. The same habits, linearizing a law, fitting, and separating random from systematic errors, carry over to every later laboratory.
