---
id: experimental-methods/measurement-and-uncertainty/random-and-systematic-errors
title: Random and systematic errors
summary: "The distinction between statistical fluctuations of measurements and reproducible biases, and how to estimate them."
prerequisites: [experimental-methods/measurement-and-uncertainty/significant-figures]
tags: [measurement, uncertainty, systematic-error, standard-deviation, standard-error, calibration]
aliases: [errori casuali e sistematici, errori accidentali e sistematici]
references:
  - title: "Observational error"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Observational_error"
    license: "CC-BY-SA-4.0"
    note: "Random errors reduced by averaging, constant systematic ones not; zero and proportional errors, drift, calibration against known quantities, pendulum timed with a stopwatch."
  - title: "Standard error"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Standard_error"
    license: "CC-BY-SA-4.0"
    note: "Standard error of the mean as standard deviation over root n for independent readings, its estimate from the sample, difference from the standard deviation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Time the swing of a pendulum ten times and you get ten slightly different numbers. Your thumb is a little early once and a little late the next time. Average the readings and these slips largely cancel. Now suppose that the stopwatch itself runs slow. Every reading is too short by the same fraction, the ten numbers agree with each other just as well as before, and the average is wrong by exactly as much as each reading. No amount of repetition will reveal it. These are the two ways in which a measurement can miss the truth: **random errors**, which change from one repetition to the next, and **systematic errors**, which do not.

The distinction matters because the two are found and reduced in different ways. Random errors show themselves in the scatter of the data and shrink by averaging. Systematic errors are silent, and only a change of method, a comparison or a calibration exposes them.

## Splitting the error of a reading

Let $X$ be the true value of a quantity and $x_1,\dots,x_n$ the results of $n$ repeated measurements, all in the same unit. Write each reading as

$$
x_i = X + b + \varepsilon_i .
$$

Here $b$ is the **systematic error** or **bias**: the part of the error that is the same in every repetition. The term $\varepsilon_i$ is the **random error**: it differs from reading to reading and averages to zero over an imaginary endless series, $\langle\varepsilon_i\rangle = 0$, where $\langle\cdot\rangle$ denotes that long-run average. Its typical size is the **standard deviation** $\sigma$, defined by $\sigma^2 = \langle\varepsilon_i^2\rangle$. All three have the unit of $x$.

We assume that the conditions do not change during the series, so that $b$ and $\sigma$ are constants, and that the random errors are **independent**: one reading does not influence the next, so $\langle\varepsilon_i\varepsilon_j\rangle = 0$ for $i\ne j$.

Two words describe the two parts. A measurement is **precise** if $\sigma$ is small and **accurate**, in the everyday sense used here, if the result is close to the truth, which needs a small $b$ too. Precision can be judged from the data alone; accuracy cannot.

## What averaging does, and what it cannot do

The mean of the readings is

$$
\bar x = \frac1n\sum_{i=1}^n x_i = X + b + \frac1n\sum_{i=1}^n\varepsilon_i .
$$

Its long-run average is $X + b$, because every $\varepsilon_i$ averages to zero. Its scatter about that value is

$$
\sigma_{\bar x}^2 = \left\langle\left(\frac1n\sum_i\varepsilon_i\right)^2\right\rangle
= \frac{1}{n^2}\left(\sum_i\langle\varepsilon_i^2\rangle + \sum_{i\ne j}\langle\varepsilon_i\varepsilon_j\rangle\right) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n} .
$$

The cross terms vanish by independence. So the random error of a mean is

$$
\sigma_{\bar x} = \frac{\sigma}{\sqrt n},
$$

called the **standard error of the mean**. For the total error, $\bar x - X = b + (\bar x - X - b)$; squaring and averaging, the product of the two terms drops out because the second averages to zero, and

$$
\left\langle(\bar x - X)^2\right\rangle = b^2 + \frac{\sigma^2}{n} .
$$

This formula is the whole story. The second term goes to zero as $n$ grows; the first does not contain $n$ at all. Once $\sigma/\sqrt n$ is smaller than $|b|$, further readings are wasted effort.

![Left: twelve simulated readings from each of two instruments. A scatters widely around the true value (dotted line); B is tight, but its readings gather around a shifted value. Right: the root-mean-square error of the mean of n readings, on logarithmic scales. For A (solid) it keeps falling as one over the square root of n; for B (dashed) it levels off at the size of the bias. From four readings on, the crude but unbiased instrument A does better](../../../figures/experimental-methods/measurement-and-uncertainty/averaging-and-bias.svg)

## Estimating the random error from the data

We do not know $\sigma$, but the scatter of the readings about their mean reveals it. Let $\bar\varepsilon = \frac1n\sum_i\varepsilon_i$. Then $x_i - \bar x = \varepsilon_i - \bar\varepsilon$: both $X$ and $b$ cancel. Summing the squares,

$$
\sum_i(x_i-\bar x)^2 = \sum_i\varepsilon_i^2 - 2\bar\varepsilon\sum_i\varepsilon_i + n\bar\varepsilon^2 = \sum_i\varepsilon_i^2 - n\bar\varepsilon^2 ,
$$

since $\sum_i\varepsilon_i = n\bar\varepsilon$. The long-run average of the right side is $n\sigma^2 - n(\sigma^2/n) = (n-1)\sigma^2$. Therefore

$$
s^2 = \frac{1}{n-1}\sum_{i=1}^n(x_i-\bar x)^2
$$

has $\sigma^2$ as its average, and $s$ is the usual estimate of $\sigma$. Dividing by $n$ would underestimate the scatter, because the readings are compared with their own mean, which sits closer to them than the true centre does. The estimated standard error is $s/\sqrt n$.

The step $x_i-\bar x = \varepsilon_i-\bar\varepsilon$ also proves the warning of the introduction: $b$ has disappeared, so **no statistic built from the scatter can say anything about a constant bias**.

With few readings $s$ is itself uncertain. For Gaussian errors its relative uncertainty is about $1/\sqrt{2(n-1)}$, which is $24\%$ for ten readings. That is why an uncertainty deserves one or two [significant figures](significant-figures.md), not five.

## Finding systematic errors

Systematic errors usually come from one of a few places, and each has its own test.

- **Instrument.** A scale that does not read zero when empty adds a constant (*zero error*). A clock that runs slow, or a stretched tape, multiplies by a constant (*scale error*). Test: read the zero, and compare with a better standard, that is, **calibrate**.
- **Drift.** An instrument that warms up changes during the series, so $b$ is not even constant. Test: plot the readings in time order, and alternate between the sample and a reference.
- **Method or theory.** The formula used neglects something, such as air drag or heat loss. Test: vary the neglected effect on purpose and see whether the result moves.
- **Observer.** Parallax, or the wish to agree with the expected value. Test: swap observers, or hide the expected answer until the analysis is complete.

A bias that is *known* should be corrected. What remains is the uncertainty of the correction, written $u_\text{sys}$: a judgement of how large the remaining bias could reasonably be. If the random and systematic contributions are independent of each other, they are commonly combined in quadrature,

$$
u = \sqrt{\frac{s^2}{n} + u_\text{sys}^2} ,
$$

by the same reasoning that gave $b^2+\sigma^2/n$ above, with $u_\text{sys}^2$ standing for the average of the unknown $b^2$. Many experiments prefer to quote the two parts separately.

## Worked example: timing a pendulum

Ten swings of a pendulum are timed ten times with a hand-held stopwatch (illustrative data, in seconds):

$$
18.52,\ 18.41,\ 18.60,\ 18.47,\ 18.55,\ 18.38,\ 18.49,\ 18.63,\ 18.45,\ 18.50 .
$$

**Random part.** The mean is $\bar x = 18.500\unit{s}$. The squared deviations add up to $0.0558\unit{s^2}$, so $s = \sqrt{0.0558/9}\unit{s} = 0.079\unit{s}$, and the standard error is $s/\sqrt{10} = 0.025\unit{s}$.

**Calibration.** Checked against a reference time signal, the stopwatch shows $598.8\unit{s}$ when $600.0\unit{s}$ have passed, so it runs slow by $0.2\%$. All readings must be multiplied by $600.0/598.8 = 1.0020$, giving $18.537\unit{s}$. The correction, $0.037\unit{s}$, is larger than the standard error, yet nothing in the ten numbers hinted at it. The comparison itself is good to about $0.2\unit{s}$ in $600\unit{s}$, which leaves $0.006\unit{s}$.

**Reaction time.** Delays at the start and at the stop mostly cancel, but one may be habitually longer. Suppose tests with a second observer limit the difference to about $0.03\unit{s}$. This is a bias of unknown sign: it gives an uncertainty, not a correction.

**Result.** The systematic part is $u_\text{sys} = \sqrt{0.006^2 + 0.03^2}\unit{s} = 0.031\unit{s}$, and in total (computed with unrounded values)

$$
u = \sqrt{0.025^2 + 0.031^2}\unit{s} = 0.039\unit{s} .
$$

Ten swings last $18.54\pm0.04\unit{s}$, so the period is $1.854\pm0.004\unit{s}$.

**Is it worth taking more data?** With a hundred readings the random part falls to $0.008\unit{s}$, but the total only to $0.032\unit{s}$. With a thousand it is $0.031\unit{s}$. A better plan is to time fifty swings instead of ten: the reaction error stays the same while the measured time is five times longer, so its effect on the period falls by five.

## Checks and limiting cases

- **Dimensions.** $\sigma$, $s$, $b$ and $u$ all carry the unit of $x$; $n$ is a pure number.
- **One reading.** For $n=1$, $\sigma_{\bar x}=\sigma$ as it must be, and $s$ is $0/0$: a single reading says nothing about its own scatter.
- **No random error.** If $\sigma\to0$ the error is $|b|$ for every $n$. A coarse digital display can do this: identical readings do not mean a perfect measurement, because the scatter is hidden below the last digit.

## Common mistakes and limits

- **Quoting $s$ for $s/\sqrt n$, or the reverse.** $s$ describes one reading and stays about the same as $n$ grows; $s/\sqrt n$ describes the mean.
- **Taking agreement for accuracy.** Consistent readings show precision only.
- **Averaging correlated readings.** If neighbouring readings share the same slow fluctuation, the cross terms above do not vanish, and $\sigma/\sqrt n$ is too optimistic when the correlation is positive.
- **Calling mistakes errors.** A misread digit is a blunder. It should be found and removed for a stated reason, not averaged in.
- **Thinking the label is absolute.** The same cause can be either type. The offset of one ruler is systematic for whoever uses that ruler, but becomes random across a class in which everyone has a different one.

## Connections

This page completes the reporting rules of [significant figures](significant-figures.md) by saying where the uncertainty comes from; many timing measurements like the example appear in [mechanics experiments](../classical-laboratory/mechanics-experiments.md). The step from many small independent causes to bell-shaped random errors is the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md). *Error propagation* takes the uncertainties found here and carries them through a formula, for example from a period to the value of $g$. The *Guide to the Expression of Uncertainty in Measurement* replaces the pair random/systematic by the way each uncertainty is *evaluated*, from repeated readings or from other knowledge.
