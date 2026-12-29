---
id: mechanical-engineering/manufacturing-and-reliability/statistical-process-control
title: "Statistical process control"
summary: "Control charts that tell chance variation from a real change, and capability indices."
prerequisites: [mechanical-engineering/machine-elements/tolerances-and-fits, probability-and-statistics/probability/central-limit-theorem]
tags: [quality, control-charts, process-capability, manufacturing]
aliases: ["controllo statistico di processo", "carte di controllo", "indici di capacità del processo"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Control chart"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Control_chart
    license: CC-BY-SA-4.0
    note: "Compared: common and special causes, 3-sigma limits, 0.27% false alarms, run length 370, one in 22 at 2 sigma, weak detection of small shifts. Capability formulas are not in it."
---

A lathe turns shafts to a nominal diameter of 20 mm. No two shafts are exactly equal: the material, the temperature and the clamping vary a little from piece to piece. Suppose that the last few shafts came out slightly large. Should the operator correct the machine? If the deviation is ordinary scatter, a correction adds a new disturbance to a process that was fine. If the tool has worn, waiting produces scrap. **Statistical process control** gives a rule for this decision. First measure how much the process varies when nothing special is happening. Then react when a result would be very unlikely under that ordinary variation.

It is useful to name the two kinds of variation. **Common causes** are the many small influences that are always present. **Special causes** are identifiable changes, such as a chipped tool or a new batch of steel. A process affected by common causes alone is called **in control**. Its individual results are random, but their distribution stays the same and can be predicted.

## The control chart

Take a small sample, called a subgroup, of $n$ consecutive pieces at regular intervals. Let $\mu$ be the process mean and $\sigma$ the standard deviation of single pieces, both here in $\mathrm{\mu m}$ or $\mathrm{mm}$. If the pieces are independent, the subgroup mean $\bar x$ has mean $\mu$ and standard deviation $\sigma/\sqrt n$. By the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md), its distribution is closer to a normal one than that of single pieces, although strongly skewed scatter needs larger subgroups.

Plot $\bar x$ against time, with a centre line at $\mu$ and two **control limits**

$$
\mathrm{UCL} = \mu + \frac{3\sigma}{\sqrt n}, \qquad \mathrm{LCL} = \mu - \frac{3\sigma}{\sqrt n} .
$$

A point outside the limits is a signal: look for a special cause. The letters stand for upper and lower control limit.

In practice $\sigma$ is not known. It is estimated from the scatter *inside* the subgroups, which are taken quickly so that a slow drift hardly enters them. Let $R$ be the range of a subgroup, its largest value minus its smallest, and $\bar R$ the average of $R$ over many subgroups. For normal data the expected range is $d_2\sigma$, where $d_2$ depends only on $n$; for $n = 5$ it is $2.326$. Hence $\hat\sigma = \bar R/d_2$, and the limits become

$$
\bar{\bar x} \pm A_2\bar R, \qquad A_2 = \frac{3}{d_2\sqrt n} = \frac{3}{2.326\cdot\sqrt5} = 0.577 ,
$$

where $\bar{\bar x}$ is the average of all subgroup means. A second chart, of $R$ itself, watches the spread. For $n = 5$ the tabulated upper limit is $2.114\,\bar R$ and the lower limit is zero. Read the range chart first: if the spread is not stable, $\bar R$ is not a sound basis for the limits on the mean.

![Left: simulated chart of the mean of five shafts, for a standard deviation of 4 µm. After subgroup 15 the process mean rises by 4 µm. Squares mark points outside the limits; the first is number 22. Right: average number of subgroups until a signal, against the size of the shift, for single pieces and for subgroups of five.](../../../figures/mechanical-engineering/manufacturing-and-reliability/control-chart-and-run-length.svg)

## False alarms and speed of detection

Why three standard deviations? Every limit is a compromise between two errors, as in any [hypothesis test](../../experimental-methods/statistics-for-physics/hypothesis-testing.md). Let $\Phi$ be the standard normal distribution function. For a normal process in control, the probability that a point falls outside is

$$
\alpha = 2\,[1 - \Phi(3)] = 0.0027 .
$$

If successive points are independent and each signals with probability $p$, the first signal comes at point $m$ with probability $(1-p)^{m-1}p$. This is a [geometric distribution](../../probability-and-statistics/probability/geometric-and-negative-binomial-distributions.md), and its mean, the **average run length**, is

$$
\mathrm{ARL} = \sum_{m=1}^{\infty} m\,(1-p)^{m-1}p = \frac1p .
$$

In control, $\mathrm{ARL} = 1/0.0027 = 370$ points between false alarms. Limits at two standard deviations would give one every $22$ points on average, and the operator would soon ignore them.

Now let the mean shift by $\Delta$. In units of $\sigma/\sqrt n$, the distribution of $\bar x$ moves by $\Delta\sqrt n/\sigma$, so the probability of a signal is

$$
p = \Phi\!\left(-3 + \frac{\Delta\sqrt n}{\sigma}\right) + \Phi\!\left(-3 - \frac{\Delta\sqrt n}{\sigma}\right) .
$$

For $\Delta = \sigma$ and $n = 5$ this is $\Phi(-0.764) = 0.222$, plus a negligible second term, and $\mathrm{ARL} = 4.5$. With single pieces, $n = 1$, the same shift takes $44$ points on average. Averaging sharpens the chart. Small shifts remain hard to see: for $\Delta = 0.5\sigma$ and $n = 5$ the average run is $33$ points. Extra rules, such as a signal after eight successive points on one side of the centre line, find small shifts sooner, but they add false alarms.

## Capability: comparing with the tolerance

Control limits describe what the process *does*. The [tolerance](../machine-elements/tolerances-and-fits.md) describes what the drawing *asks*. A stable process may still be too coarse for the job. Let $\mathrm{USL}$ and $\mathrm{LSL}$ be the upper and lower specification limits. The capability indices are

$$
C_p = \frac{\mathrm{USL} - \mathrm{LSL}}{6\sigma}, \qquad
C_{pk} = \frac{\min(\mathrm{USL} - \mu,\ \mu - \mathrm{LSL})}{3\sigma} .
$$

Both are pure numbers. $C_p$ compares the width of the tolerance with the width $6\sigma$ that contains $99.73\%$ of a normal process. $C_{pk}$ also accounts for the position of the mean: it measures the distance to the nearer limit. The two are equal when the process is centred, and otherwise $C_{pk} < C_p$. Note that $\sigma$ here is that of single pieces, not $\sigma/\sqrt n$, because the customer receives single pieces.

## Worked example

The shaft must be $20.000 \pm 0.015\unit{mm}$. Twenty-five subgroups of five pieces give $\bar{\bar x} = 20.003\unit{mm}$ and $\bar R = 9.3\unit{\mu m}$.

**Limits.** $A_2\bar R = 0.577\cdot9.3 = 5.4\unit{\mu m}$, so the means should stay between $19.9976$ and $20.0084\unit{mm}$. The upper limit for the range is $2.114\cdot9.3 = 19.7\unit{\mu m}$. Suppose that all points lie inside and show no pattern: the process is in control.

**Capability.** The standard deviation is $\hat\sigma = 9.3/2.326 = 4.0\unit{\mu m}$. Then

$$
C_p = \frac{30}{6\cdot4.0} = 1.25, \qquad C_{pk} = \frac{15 - 3}{3\cdot4.0} = 1.00 .
$$

If the diameters are normal, the upper limit is $3\sigma$ away, and about $1350$ shafts per million are out of tolerance, nearly all of them too large. Moving the mean to $20.000\unit{mm}$ makes both indices $1.25$, and the fraction falls to about $180$ per million. Here a single adjustment reduces the defects more than sevenfold without a better machine. To go further, the spread itself must be reduced.

The example shows why the two comparisons are separate. The process is in control, yet it is off centre. No point on the chart reveals this, because the chart is centred on what the process does.

## Checks, mistakes and limits

- **Limiting cases.** For $\Delta = 0$ the formula for $p$ returns $2\Phi(-3) = \alpha$. For a very large shift $p \to 1$ and the signal comes at the first point after it.
- **Drawing the tolerance on the chart of means.** Means scatter less than pieces, by $\sqrt n$. A mean inside the tolerance does not show that every piece is.
- **Adjusting after every piece.** If each deviation is only noise and the setting is changed by its full amount in the opposite direction, the next result contains two independent errors. The variance doubles, and the spread grows by a factor of $\sqrt2$.
- **Quoting capability for an unstable process.** If the mean wanders, $\sigma$ and $\mu$ describe no fixed distribution, and the index predicts nothing.
- **Forgetting the uncertainty of the index.** From $125$ pieces in groups of five, the range estimate of $\sigma$ has a relative uncertainty of about $7\%$, and so has $C_p$.
- **Trusting the far tails.** The numbers per million assume a normal shape far from the mean, where there are few data to test it.

The simple chart also assumes independent points. In a process sampled faster than it changes, neighbouring points are correlated, and the within-group scatter underestimates the natural variation. False alarms then become frequent. Measurement error adds to the scatter too, so the gauge must be finer than the process.

A steady trend on the chart of a [machining](machining.md) process may show tool wear before any piece is out of tolerance. Control charts keep production uniform; what happens to the parts later, during their life in service, is the subject of [reliability engineering](reliability-engineering.md).
