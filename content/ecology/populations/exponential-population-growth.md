---
id: ecology/populations/exponential-population-growth
title: "Exponential population growth"
summary: "Growth at a constant rate per individual, in continuous and discrete time, doubling times, and when it occurs."
prerequisites: [ecology/populations/scope-of-ecology, differential-equations/ordinary-differential-equations/first-order-odes]
tags: [ecology, population-dynamics, exponential-growth, doubling-time, per-capita-rate]
aliases: [crescita esponenziale delle popolazioni, crescita malthusiana, tasso intrinseco di accrescimento]
references:
  - title: "Biology 2e, Environmental Limits to Population Growth"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66690/index.cnxml"
    license: "CC-BY-4.0"
    note: "Per capita birth and death rates, dN/dt = rN, sign of r, biotic potential, J-shaped curve, need for unlimited resources."
  - title: "Echoes from the past: Regional variations in recovery within a harbour seal population"
    author: "S. M. J. M. Brasseur et al."
    url: "https://doi.org/10.1371/journal.pone.0189674"
    license: "CC-BY-4.0"
    note: "Hunting bans, epizootics of 1988 and 2002, moult counts, annual growth rates of 7.2, 12.7 and 8.7%, maximum rate of about 13%, slowing growth."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Every new organism comes from organisms that already exist. A population of a thousand can therefore produce about ten times as many offspring in a year as a population of a hundred in the same conditions, and it also loses about ten times as many members to death. If each individual's average contribution stays the same, the increase is proportional to the number present. That is exponential growth.

It is the starting point of population ecology because it describes what a population does when nothing about its situation changes. Departures from it show that something has: food, space, enemies, weather or the mix of ages.

## Counting births and deaths

Let $N(t)$ be the number of individuals at time $t$. Four processes change it: births, deaths, immigration and emigration. Suppose first that the population is **closed**, so that nobody enters or leaves. In a short time $\Delta t$

$$
\Delta N = \text{births} - \text{deaths} = b N\,\Delta t - d N\,\Delta t .
$$

Here $b$ is the **per capita birth rate**, the average number of births per individual per unit time, and $d$ is the per capita death rate. Both have the dimension of one over time. Divide by $\Delta t$ and let it become small:

$$
\frac{\dd N}{\dd t} = (b-d)N = rN, \qquad r = b-d .
$$

The **per capita growth rate** $r$ is positive if births outnumber deaths, negative if deaths outnumber births, and zero if they balance. The exponential model consists of one assumption: $r$ is constant. It does not depend on $N$ or on time.

Two rates must be kept apart. The growth rate of the *population*, $\dd N/\dd t$, is in individuals per year and rises as $N$ rises. The growth rate *per individual*, $\frac{1}{N}\frac{\dd N}{\dd t}=r$, is in one over years and stays the same.

## Solving the equation

The equation is a separable [first-order ODE](../../differential-equations/ordinary-differential-equations/first-order-odes.md). For $N>0$, divide by $N$ and integrate from $0$ to $t$:

$$
\int_{N_0}^{N}\frac{\dd N'}{N'} = \int_0^t r\,\dd t' \;\Longrightarrow\; \ln\frac{N}{N_0} = rt \;\Longrightarrow\; N(t) = N_0\,e^{rt} .
$$

Taking the logarithm gives $\ln N = \ln N_0 + rt$. On a logarithmic vertical axis exponential growth is a **straight line**, and its slope is $r$ if natural logarithms are used. This is the practical test for it. A curve that bends upwards on ordinary axes might follow many laws, but only a constant per capita rate gives a straight line on the logarithmic plot.

## Doubling time

The population has doubled when $e^{rT_2} = 2$, so

$$
T_2 = \frac{\ln 2}{r} \approx \frac{0.693}{r} .
$$

The starting number has dropped out. Going from 50 to 100 takes as long as going from 50,000 to 100,000. If $r$ is negative, the same algebra gives a halving time $\ln 2/|r|$.

## Growth in steps

Many species breed in one season of the year, and many populations are counted once a year. It is then natural to use a step of one year:

$$
N_{t+1} = \lambda N_t \;\Longrightarrow\; N_t = N_0\,\lambda^t .
$$

The **finite rate of increase** $\lambda$ is a pure number, the factor by which the population is multiplied in one step. The population grows if $\lambda>1$ and shrinks if $\lambda<1$. Strictly this is called geometric growth. It agrees with the continuous model at every whole step if

$$
\lambda = e^{r\,\Delta t}, \qquad r = \frac{\ln\lambda}{\Delta t},
$$

where $\Delta t$ is the length of the step. For slow growth $\ln\lambda\approx\lambda-1$, so a population growing by 2% a year has $r=0.0198\unit{yr^{-1}}$. For fast growth the two differ a good deal: $\lambda=2$ means an increase of 100% per step but $r\,\Delta t=0.693$.

Changing the time unit also needs care. An increase of 12.7% a year is not $12.7/12=1.06\%$ a month, but $1.127^{1/12}-1=1.00\%$, because each month's increase adds to the next.

## Worked example: seals after hunting

Harbour seals (*Phoca vitulina*) in the Wadden Sea, off the Netherlands, Germany and Denmark, had been reduced by hunting, which was banned region by region between 1962 and the 1970s. Aerial surveys during the August moult counted 3,571 seals in 1974 and 8,670 in 1987. Epidemics of a distemper virus then killed about half of the population in 1988 and again in 2002. After each one the numbers climbed again.

For the first period the two counts, 13 years apart, give

$$
\lambda = \left(\frac{8670}{3571}\right)^{1/13} = 1.071, \qquad r=\ln\lambda=0.068\unit{yr^{-1}} .
$$

A fit to the counts of all the years in that period gives 7.2% a year, close to the 7.1% from the end points alone. Between the epidemics, from 1989 to 2001, the fitted increase was 12.7% a year:

$$
r=\ln 1.127=0.1196\unit{yr^{-1}}, \qquad T_2=\frac{0.6931}{0.1196\unit{yr^{-1}}}=5.8\unit{yr}.
$$

**Check.** The count of 2001 was 16,738. At this rate, when did the population pass its level of 1987 again? The time needed to grow from 8,670 to 16,738 is $\ln(16738/8670)/0.1196=5.5\unit{yr}$, which points to 1995 or 1996. The surveys show the old level regained by 1995.

![Seals counted in the Wadden Sea in 1974, 1987, 2001, 2003 and 2014 (dots), with exponential curves for the periods before, between and after the two epidemics. On the linear scale (left) each curve bends upwards. On the logarithmic scale (right) each is a straight line, and the steepest line, period II, has the highest growth per individual. Lines I and III join two counts, at 7.1% and 7.9% a year; line II runs back from the 2001 count at the fitted rate.](../../../figures/ecology/populations/seal-counts-exponential-growth.svg)

Surveys miss the animals that are in the water, but this hardly matters for $r$. If the same fraction is seen each year, the fraction cancels in $N/N_0$.

## When populations grow this way

The rate $r$ is not a fixed property of a species. It depends on temperature, food, enemies and the ages of the individuals. Its highest value, reached in favourable conditions without crowding, is the **intrinsic rate of increase** $r_\text{max}$. For harbour seals it is estimated to be about 13% a year, so the population between the epidemics was growing almost as fast as it can.

Growth is close to exponential when resources per individual are plentiful and remain so for several generations. Typical cases are:

- a population recovering after hunting, an epidemic or another sharp reduction, like the seals;
- a species newly arrived in a suitable place;
- microorganisms in fresh medium, during the exponential phase of the [bacterial growth curve](../../microbiology/bacteria/bacterial-growth-curve.md).

It does not last. If the seals had kept to 12.7% a year for another century, the count of 16,738 would have been multiplied by $1.127^{100}\approx1.6\times10^5$, to about 2.6 billion. Long before such numbers are reached, food, space, disease or predators lower births or raise deaths. In the seals growth had already slowed after 2003, to a fitted 8.7% a year (7.9% from the end points alone), perhaps an early sign of crowding.

## Common mistakes and limits

- **"Exponential" does not mean "fast".** A population growing by 0.1% a year grows exponentially, with a doubling time of about 690 years. A shrinking one can follow the same law.
- **More individuals added each year does not mean a rising $r$.** With constant $r$ the yearly addition grows because $N$ grows.
- **Averages over variable years.** If $\lambda$ alternates between 1.5 in good years and 0.6 in bad ones, the arithmetic mean is 1.05, yet every two years multiply the population by $1.5\times0.6=0.9$, and it declines. The relevant average is the geometric mean, here $\sqrt{0.9}=0.95$.
- **Small numbers.** The model gives an average. In a population of ten, chance decides whether two or five die this year, and extinction is possible even with $r>0$.
- **Ages.** Juveniles and old individuals do not reproduce like adults. The rate settles to a constant only when birth and death rates at each age are steady *and* the proportions of the ages have settled. After a disturbance the growth rate can be temporarily higher or lower.
- **Movement.** In an open population immigration can look like reproduction. In the Dutch part of the Wadden Sea the count rose by 17.9% a year between the epidemics, more than seals are thought able to achieve by breeding; the authors suggest that animals moved in from neighbouring regions.

## Connections

The population as a unit of study comes from the [scope of ecology](scope-of-ecology.md), and the mathematics from [first-order ODEs](../../differential-equations/ordinary-differential-equations/first-order-odes.md). Letting the per capita rate fall as numbers rise leads to *logistic population growth*. Splitting the population by age explains where $r$ comes from: *survivorship and life tables* calculate it from births and deaths at each age, and *age-structured populations* replace the number $\lambda$ by a matrix. The same law describes the early spread of *invasive species* and of parasites through their hosts, and it is the yardstick for the changing rates in *human population growth*.
