---
id: nuclear-physics/decays/radioactive-decay-law
title: "Radioactive decay law"
summary: "Exponential decrease of unstable nuclei with a constant decay probability, defined by half-life and mean lifetime."
prerequisites: []
tags: [nuclear-physics, radioactivity, half-life, mean-lifetime, activity, exponential-decay]
aliases: [legge del decadimento radioattivo, decadimento radioattivo, tempo di dimezzamento]
references:
  - title: "Exponential decay"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Exponential_decay"
    license: "CC-BY-SA-4.0"
    note: "Decay constant, separation of variables, mean lifetime as the expected survival time, mean lifetime = half-life / ln 2."
  - title: "Radioactive decay"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Radioactive_decay"
    license: "CC-BY-SA-4.0"
    note: "Activity A = lambda N; becquerel and curie (3.7e10 Bq); discovery by Becquerel in 1896; randomness of single decays; small environmental effects, e.g. 0.9% for Be-7."
  - title: "Iodine-131"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Iodine-131"
    license: "CC-BY-SA-4.0"
    note: "Half-life 8.0249 days, beta-minus decay followed by gamma emission."
  - title: "Carbon-14"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbon-14"
    license: "CC-BY-SA-4.0"
    note: "Half-life 5700 ± 30 years; radiocarbon dating developed by Willard Libby."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
An unstable nucleus does not age. A nucleus of iodine-131 made a minute ago and one made a week ago are equally likely to decay in the next second; nothing inside them keeps track of time. That single fact, a **constant probability of decay per unit time**, is the whole content of the radioactive decay law. For one nucleus it means the moment of decay is random and cannot be predicted. For a sample of billions of nuclei it means that a fixed *fraction* decays in each equal interval of time, so the number left falls exponentially. Two numbers summarize the rate: the **half-life**, the time in which half of the nuclei decay, and the **mean lifetime**, the average time a nucleus survives. Radioactivity was discovered by Henri Becquerel in 1896, and this law has been the bookkeeping rule of nuclear physics ever since.

## Statement

Let $N(t)$ be the number of undecayed nuclei of one kind at time $t$, with $N(0) = N_0$. Each nucleus decays in a short interval $\dd t$ with probability $\lambda\,\dd t$, where the **decay constant** $\lambda$ (unit $\mathrm{s^{-1}}$) is a property of the nuclide. Then

$$
\frac{\dd N}{\dd t} = -\lambda N, \qquad N(t) = N_0\,e^{-\lambda t} = N_0\,e^{-t/\tau} = N_0\,2^{-t/t_{1/2}},
$$

with the **mean lifetime** $\tau$ and the **half-life** $t_{1/2}$ given by

$$
\tau = \frac{1}{\lambda}, \qquad t_{1/2} = \frac{\ln 2}{\lambda} = \tau \ln 2 \approx 0.693\,\tau .
$$

What a detector measures is not $N$ but the **activity**, the number of decays per second,

$$
A(t) = -\frac{\dd N}{\dd t} = \lambda N(t) = A_0\,e^{-\lambda t}.
$$

Its SI unit is the **becquerel**, $1\unit{Bq} = 1$ decay per second. The older **curie** is $1\unit{Ci} = 3.7\times10^{10}\unit{Bq}$. Activity decays with the same half-life as the number of nuclei, because the two are proportional.

## Derivation

Take one nucleus and divide the time $t$ into $n$ short steps of length $t/n$. In each step it survives with probability $1 - \lambda t/n$, and because the decay probability does not depend on the nucleus's past, the steps are independent, so the probabilities multiply:

$$
P_\text{survive}(t) = \lim_{n\to\infty}\left(1 - \frac{\lambda t}{n}\right)^{n} = e^{-\lambda t}.
$$

With $N_0$ independent nuclei, the expected number left is $N_0 P_\text{survive}(t)$, which is the law above. Equivalently, the expected number decaying in $\dd t$ is $\lambda N\,\dd t$, so $\dd N = -\lambda N\,\dd t$. This is a separable [first-order ODE](../../differential-equations/ordinary-differential-equations/first-order-odes.md): $\dd N/N = -\lambda\,\dd t$ integrates to $\ln(N/N_0) = -\lambda t$.

The half-life follows from setting $e^{-\lambda t_{1/2}} = 1/2$, so $\lambda t_{1/2} = \ln 2$. The mean lifetime is the average decay time. A nucleus decays between $t$ and $t + \dd t$ if it survives to $t$ and then decays, with probability $e^{-\lambda t}\,\lambda\,\dd t$. The mean of this exponential distribution is

$$
\langle t \rangle = \int_0^\infty t\,\lambda e^{-\lambda t}\,\dd t = \frac{1}{\lambda} = \tau,
$$

found by integrating by parts. The mean exceeds the half-life because a few nuclei survive for many half-lives and pull the average up.

![The decay law. The solid blue curve is the expected fraction left, with dots at one, two, three and more half-lives, where it has fallen to 1/2, 1/4, 1/8. The dashed red line is the tangent at t = 0; it reaches zero at the mean lifetime τ ≈ 1.44 half-lives, where the curve is at 1/e (red square). The ochre staircase is one simulated sample of 40 nuclei, each decaying at random.](../../../figures/nuclear-physics/decays/exponential-decay-curve.svg)

The figure shows both faces of the law. The smooth curve is the average; the staircase is what forty real nuclei might do. Each step is one decay at a random moment, and the staircase wanders around the curve. The number of decays counted in a fixed time interval follows the [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md), so a count of $n$ decays carries a relative statistical uncertainty of about $1/\sqrt{n}$. For the $10^{15}$ or more nuclei in a typical sample the fluctuations are invisible and the exponential is exact for all practical purposes.

## Worked examples

**Iodine-131.** This isotope, used in thyroid treatment, decays by beta emission with a half-life of $t_{1/2} = 8.02$ days. Its decay constant is $\lambda = \ln 2 / 8.02\unit{d} = 0.0864\unit{d^{-1}}$ and its mean lifetime $\tau = 11.6$ days. After 30 days the fraction left is

$$
\frac{N}{N_0} = 2^{-30/8.02} = 2^{-3.74} \approx 0.075,
$$

so about $7.5\%$ remains. To find the activity of one microgram, count the nuclei: $N = (10^{-6}\unit{g})/(131\unit{g/mol}) \times 6.022\times10^{23}\unit{mol^{-1}} = 4.60\times10^{15}$. In seconds, $\lambda = 0.0864/86\,400\unit{s} = 1.00\times10^{-6}\unit{s^{-1}}$, so

$$
A = \lambda N \approx 1.00\times10^{-6}\unit{s^{-1}} \times 4.60\times10^{15} = 4.6\times10^{9}\unit{Bq},
$$

about $0.12\unit{Ci}$. A microgram, far too little to see, is an intensely radioactive source; after 30 days its activity has fallen to $0.075 \times 4.6\times10^9 \approx 3.4\times10^{8}\unit{Bq}$.

**Radiocarbon dating.** Living organisms keep the ratio of carbon-14 to ordinary carbon at the atmospheric level; after death the carbon-14 decays with $t_{1/2} = 5700$ years. If a piece of wood has $30\%$ of the original carbon-14 per gram of carbon, then $2^{-t/t_{1/2}} = 0.30$ and

$$
t = t_{1/2}\,\log_2\frac{1}{0.30} = 5700\unit{yr} \times 1.737 \approx 9900\unit{yr}.
$$

## Checks

- **Dimensions.** $\lambda t$ must be a pure number, so $\lambda$ is an inverse time, and $\tau$ and $t_{1/2}$ are times. The activity $\lambda N$ is a number per second.
- **Limits.** At $t = 0$ the formula gives $N_0$. As $t \to \infty$, $N \to 0$ but never reaches it in the smooth formula; in reality the last nucleus decays after a finite, random time. At $t = \tau$, $N/N_0 = 1/e \approx 0.368$, and at $t = t_{1/2}$ exactly one half.
- **Initial slope.** The tangent at $t = 0$ has slope $-\lambda N_0$ and reaches zero at $t = \tau$: if the initial decay rate continued unchanged, the sample would be gone in one mean lifetime. The figure shows this.

## Common mistakes

- **"Two half-lives and it is all gone."** Each half-life removes half of what is *left*: after two half-lives a quarter remains, after ten about $0.1\%$.
- **Confusing $\tau$ and $t_{1/2}$.** They differ by the factor $\ln 2$. Tables of nuclides usually list half-lives; particle physics usually quotes mean lifetimes.
- **Mixing time units.** If $t_{1/2}$ is in days, $\lambda$ comes out per day; to get becquerels it must be converted to $\mathrm{s^{-1}}$.
- **Thinking the decay rate depends on age or surroundings.** A surviving nucleus has the same future as a new one. Temperature, pressure and chemistry change decay rates only in special cases and only slightly, for example by about $0.9\%$ for the electron capture of beryllium-7 in different materials.
- **Applying the law to a nuclide that is also being produced.** If the parent is fed by another decay, or by a reactor, $\dd N/\dd t$ gets an extra source term and is no longer a pure exponential.

## Connections

This page needs no nuclear prerequisites: it uses only the exponential solution of a first-order equation and the idea of a constant probability, which is the same reasoning as in the [mean free path](../../thermodynamics/kinetic-theory-of-gases/mean-free-path-of-gas-molecules.md) of gas molecules. Later pages build on it. If a nuclide can decay in several ways, each mode $i$ has its own partial constant and $\lambda = \sum_i \lambda_i$; *alpha decay* and *beta decay* explain where those constants come from, and why they range over many orders of magnitude. *Decay chains* add the source term from a parent nuclide, $\dd N_2/\dd t = \lambda_1 N_1 - \lambda_2 N_2$, which leads to secular and transient equilibrium. The activity defined here is also the starting point of [dosimetry](../../medical-physics/medical-physics/radiation-dosimetry.md), which turns decays into absorbed dose.
