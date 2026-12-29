---
id: mechanical-engineering/manufacturing-and-reliability/reliability-engineering
title: "Reliability engineering"
summary: "Failure rate and the bathtub curve, exponential and Weibull lifetimes, redundancy, and mean time between failures."
prerequisites: [probability-and-statistics/probability/random-variables]
tags: [reliability, failure-rate, weibull, redundancy, maintenance]
aliases: ["ingegneria dell'affidabilità", "affidabilità", "curva a vasca da bagno"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Weibull distribution"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Weibull_distribution
    license: CC-BY-SA-4.0
    note: "Compared: survival function, failure rate, mean life with the gamma function, meaning of shape below, equal to or above 1, exponential case, straight-line plot of slope k."
  - title: "Reliability engineering"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Reliability_engineering
    license: CC-BY-SA-4.0
    note: "Compared: definition of R(t) as an integral of the density, redundancy and the need to avoid common-cause failures, two-out-of-three voting. The article questions the bathtub curve."
---

Nobody can say on which day a given pump will fail. Yet for a thousand equal pumps in equal service one can say quite well how many will fail this year. Reliability engineering works with this second kind of statement. It treats the time to failure as a [random variable](../../probability-and-statistics/probability/random-variables.md) and asks three practical questions. What is the chance that the machine survives its mission? Does the risk grow with age, so that replacing old parts makes sense? And how much is gained by installing a second machine beside the first?

## Reliability and failure rate

Let $T$ be the time to failure of a component, in hours, with cumulative distribution $F(t)$ and density $f(t) = \dd F/\dd t$. The **reliability** is the probability of surviving beyond $t$:

$$
R(t) = P(T > t) = 1 - F(t), \qquad R(0) = 1 .
$$

It is a pure number. The **failure rate**, or hazard, is the probability of failing per unit time *for a component that is still working at age* $t$:

$$
\lambda(t) = \lim_{\Delta t\to0}\frac{P(t < T \le t + \Delta t \mid T > t)}{\Delta t} = \frac{f(t)}{R(t)} .
$$

Its unit is $\mathrm{h^{-1}}$ or $\mathrm{year^{-1}}$. The condition matters: $f$ counts failures as a fraction of all the components that started, $\lambda$ as a fraction of the survivors.

Since $f = -\dd R/\dd t$, the definition is a differential equation for $R$. Separate the variables and integrate from $0$, where $R = 1$:

$$
\frac{\dd R}{R} = -\lambda(t)\,\dd t \quad\Rightarrow\quad R(t) = \exp\!\left(-\int_0^t\lambda(t')\,\dd t'\right) .
$$

So the failure rate determines the whole distribution. The **mean time to failure** follows by an integration by parts:

$$
\mathrm{MTTF} = \int_0^\infty t f\,\dd t = \Big[-tR\Big]_0^\infty + \int_0^\infty R\,\dd t = \int_0^\infty R(t)\,\dd t ,
$$

because $tR \to 0$ at infinity whenever the mean is finite.

## The bathtub curve, exponential and Weibull lives

For many products the failure rate against age is imagined as a bathtub, shown on the left in the figure. At first it falls: units with defects fail early and leave the population. Then it is roughly constant, with failures caused by chance events such as overloads. Finally it rises, as [fatigue](../../materials-engineering/mechanical-behaviour/fatigue-of-materials.md), wear or corrosion accumulate. The three parts need not all be present in a real product.

**Constant rate.** If $\lambda$ does not depend on age,

$$
R(t) = e^{-\lambda t}, \qquad \mathrm{MTTF} = \int_0^\infty e^{-\lambda t}\,\dd t = \frac1\lambda .
$$

This is the [exponential distribution](../../probability-and-statistics/probability/exponential-and-gamma-distributions.md). It has no memory: a unit that has survived is as good as new, and replacing it in advance brings nothing.

**Weibull.** A flexible model for all three parts is

$$
R(t) = e^{-(t/\eta)^k}, \qquad \lambda(t) = \frac{k}{\eta}\left(\frac{t}{\eta}\right)^{k-1}, \qquad \mathrm{MTTF} = \eta\,\Gamma\!\left(1 + \frac1k\right),
$$

where $\eta$, a time, is the **characteristic life**, $k$ is the dimensionless **shape parameter** and $\Gamma$ is the gamma function. The rate follows from differentiating the exponent. It falls with age if $k < 1$, is constant if $k = 1$ and rises if $k > 1$. At $t = \eta$ we have $R = e^{-1} = 0.368$ for every $k$: by then $63.2\%$ have failed. To fit data, take logarithms twice:

$$
\ln\left(-\ln R\right) = k\ln t - k\ln\eta ,
$$

so on suitable axes Weibull lifetimes lie on a straight line of slope $k$.

![Left: a bathtub curve built as the sum of three Weibull failure rates, with shape 0.5 (early failures), 1 (chance) and 5 (wear-out). Right: reliability of arrangements of equal, independent components with constant failure rate. The label 1 of 2 means that one working component out of two is enough. The dot marks where 2 of 3 and a single unit are equal, at $\lambda t = \ln 2$.](../../../figures/mechanical-engineering/manufacturing-and-reliability/bathtub-curve-and-redundancy.svg)

## Series, parallel and voting

Now combine components that fail **independently**. A system is in *series* if it needs every component, whatever the physical layout. The probabilities of survival multiply:

$$
R_\text{series} = R_1R_2\cdots R_n, \qquad \lambda_\text{series} = \lambda_1 + \lambda_2 + \dots + \lambda_n .
$$

The rates add because the exponents do, even when they depend on time. A series system is less reliable than its weakest part.

A system is in *parallel* if one working component is enough. It fails only if all fail, so now the probabilities of failure multiply:

$$
R_\text{parallel} = 1 - (1 - R_1)(1 - R_2)\cdots(1 - R_n) .
$$

This is **redundancy**. An intermediate case needs two working units out of three. With equal reliabilities $R$, either all three work, or exactly two do in one of three ways:

$$
R_{2/3} = R^3 + 3R^2(1 - R) = 3R^2 - 2R^3 .
$$

Voting among three sensors also exposes one wrong reading. It beats a single unit only when $3R^2 - 2R^3 > R$, that is $R > 0.5$.

For two parallel units with constant rate, $R = 2e^{-\lambda t} - e^{-2\lambda t}$, whose integral is $\mathrm{MTTF} = 2/\lambda - 1/(2\lambda) = 1.5/\lambda$. Doubling the hardware raises the mean life by only half. The real benefit is for short missions, as the example shows.

## Worked example

A pump has $\lambda = 2.0\times10^{-5}\unit{h^{-1}}$, constant, so $\mathrm{MTTF} = 50\,000\unit{h}$, or $5.7$ years. The mission is one year without repair, $t = 8760\unit{h}$, and $\lambda t = 0.175$.

| Arrangement | $R$ (one year) | Probability of failure |
|---|---|---|
| Two needed (series) | $0.704$ | $29.6\%$ |
| One pump | $0.839$ | $16.1\%$ |
| Two of three | $0.931$ | $6.9\%$ |
| One of two (parallel) | $0.974$ | $2.6\%$ |

A second pump lowers the risk of losing the function by a factor of about six, although the mean life grows by $50\%$ only.

**Common causes.** Suppose that $5\%$ of the failure probability $Q = 0.161$ comes from events that stop both pumps, such as a power cut or the same assembly error. A simple estimate for the pair is $(0.95\,Q)^2 + 0.05\,Q = 0.023 + 0.008 = 0.031$ instead of $0.026$. For better pumps the effect is much larger. With $Q = 0.01$ the independent value is $1.0\times10^{-4}$, and the estimate becomes $5.9\times10^{-4}$: the shared causes dominate.

**A part that wears.** The seal of the pump has a Weibull life with $k = 2$ and $\eta = 30\,000\unit{h}$. Its mean life is $30\,000\,\Gamma(1.5) = 26\,600\unit{h}$. The probability of surviving the first year is $0.918$. A seal that has reached one year survives the second with probability $R(2t)/R(t) = 0.774$, and one that has reached two years survives the third with $0.653$. Here preventive replacement makes sense. The age by which $10\%$ have failed is $\eta\sqrt{-\ln0.9} = 9740\unit{h}$. [Rolling bearings](../machine-elements/rolling-bearings.md) are rated in the same way, by the life that $90\%$ of them reach.

## Repair and availability

If a machine is repaired and returned to service, the mean working time between one failure and the next is the **mean time between failures**, MTBF. (Some authors include the repair time in it.) With mean time to repair MTTR, the long-run fraction of time in which the machine works is the **availability**

$$
A = \frac{\mathrm{MTBF}}{\mathrm{MTBF} + \mathrm{MTTR}} .
$$

For $\mathrm{MTBF} = 50\,000\unit{h}$ and $\mathrm{MTTR} = 24\unit{h}$, $A = 0.9995$, or $4.2\unit{h}$ of downtime per year on average. Halving the repair time helps exactly as much as doubling the time between failures.

## Checks, mistakes and connections

- **Limits.** For small $\lambda t$, one unit fails with probability $\lambda t$ and a parallel pair with probability $(\lambda t)^2$. The risk is squared, which is the power of redundancy.
- **"An MTBF of 50 000 h means it will last that long."** With a constant rate, $63\%$ of the units fail before the mean. The figure is a rate observed in many units, and it may hold only during the flat part of the bathtub. Wear can end the life of each unit much earlier.
- **Using the exponential law for wearing parts.** With the same mean, it gives the seal a survival of $0.719$ for *every* year. That is too pessimistic when the seal is new and too optimistic when it is old.
- **Assuming independence.** Redundant units share power, cooling, software, location and maintenance staff. Separation and diversity reduce the common causes.
- **Hidden failures.** A standby unit that fails silently protects nobody. Redundancy must be tested at intervals.
- **Ignoring the survivors in a test.** Units that have not failed when a test ends carry information. Averaging the failed ones alone underestimates the life.

Rates depend on load, temperature and environment, and numbers from one service cannot be moved blindly to another. [Statistical process control](statistical-process-control.md) attacks early failures at their origin, in production.
