---
id: ecology/populations/logistic-population-growth
title: "Logistic population growth"
summary: "Growth that slows as a population nears its carrying capacity: solution of the equation, maximum yield, and the Allee effect."
prerequisites: [ecology/populations/exponential-population-growth, differential-equations/ordinary-differential-equations/stability-of-ode-solutions]
tags: [ecology, population-dynamics, logistic-growth, carrying-capacity, density-dependence, allee-effect]
aliases: [crescita logistica delle popolazioni, equazione logistica, capacità portante]
references:
  - title: "Biology 2e, Environmental Limits to Population Growth"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66690/index.cnxml"
    license: "CC-BY-4.0"
    note: "Logistic equation, meaning of K, S-shaped curve, decline above K, intraspecific competition, fluctuations around K in wild populations."
  - title: "Echoes from the past: Regional variations in recovery within a harbour seal population"
    author: "S. M. J. M. Brasseur et al."
    url: "https://doi.org/10.1371/journal.pone.0189674"
    license: "CC-BY-4.0"
    note: "Counts of 10,285 (2003) and 23,722 (2014), K = 34,000 (95% CI 25,000-43,000), maximum increase of about 13% a year."
  - title: "Allee effect"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Allee_effect"
    license: "CC-BY-SA-4.0"
    note: "Definition, strong and weak effects, critical size, mechanisms (mates, cooperative defence and feeding), Allee's goldfish work of the 1930s."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A population that grows exponentially would sooner or later run out of something. As numbers rise, each individual finds less food, fewer nesting sites or more disease, so that it leaves fewer offspring or dies sooner. The per capita growth rate falls. When it reaches zero, births just balance deaths and the population stops growing.

The logistic model is the simplest way to write this down. It adds a single number to [exponential growth](exponential-population-growth.md), the population size at which growth stops.

## From crowding to the equation

Let $b$ and $d$ be the per capita birth and death rates. They are **density-dependent** if they change with the population size $N$. Take the simplest change, a straight line for each:

$$
b = b_0 - \alpha N, \qquad d = d_0 + \beta N, \qquad \alpha,\beta\ge 0,\quad \alpha+\beta>0 .
$$

The per capita growth rate is their difference:

$$
\frac{1}{N}\frac{\dd N}{\dd t} = (b_0-d_0) - (\alpha+\beta)N .
$$

Call $r=b_0-d_0$, assumed positive, the rate in an almost empty habitat. The right side vanishes at $N=r/(\alpha+\beta)$, which is named the **carrying capacity** $K$. With $\alpha+\beta=r/K$,

$$
\frac{\dd N}{\dd t} = rN\left(1-\frac{N}{K}\right).
$$

$N$ and $K$ are numbers of individuals (or densities), and $r$ is in one over time. When $N\ll K$ the bracket is close to 1 and growth is nearly exponential. At $N=K$ growth stops, and above $K$ the population declines. In this derivation $K$ is not a wall but a balance. It depends on birth and death rates as well as on resources, and it changes when they change.

## Solving the equation

The equation is separable. For $0<N<K$, split the fraction:

$$
\frac{K}{N(K-N)} = \frac1N+\frac1{K-N}
\;\Longrightarrow\;
\int_{N_0}^{N}\left(\frac1{N'}+\frac1{K-N'}\right)\dd N' = rt .
$$

The integral is the change in $\ln\frac{N}{K-N}$, so

$$
\frac{N}{K-N} = \frac{N_0}{K-N_0}\,e^{rt} .
$$

The ratio of places filled to places left grows exponentially. Solving for $N$,

$$
N(t) = \frac{K}{1+\dfrac{K-N_0}{N_0}\,e^{-rt}} .
$$

The same formula holds for $N_0>K$. **Checks:** at $t=0$ it gives $N_0$; as $t\to\infty$ it gives $K$; and for $K\to\infty$ it reduces to $N_0e^{rt}$.

Starting from a small number the curve is S-shaped. The population grows fastest where $rN(1-N/K)$ is greatest. Its derivative $r(1-2N/K)$ is zero at $N=K/2$, where

$$
\left(\frac{\dd N}{\dd t}\right)_\text{max} = r\,\frac K2\cdot\frac12 = \frac{rK}{4} .
$$

## Stability

The steady states are $N=0$ and $N=K$. By [linearisation](../../differential-equations/ordinary-differential-equations/stability-of-ode-solutions.md), the sign of $f'(N)=r(1-2N/K)$ decides. At zero $f'(0)=r>0$: unstable, so a few founders are enough to start growth. At the carrying capacity $f'(K)=-r<0$: stable. A small disturbance shrinks as $e^{-rt}$, so $1/r$ sets the time scale of the return: after that time about 37% of the disturbance is left.

![Left: a population starting at 0.05K follows the S-shaped logistic curve, steepest at K/2, while the exponential with the same r leaves it early; a population starting at 1.5K declines to K. Right: growth rate against size for logistic growth (solid) and for growth with a strong Allee effect (dashed). The dotted line is a constant harvest of 0.21rK. Filled dots are stable steady states, open dots unstable ones; those on the dotted line belong to the harvested logistic population. The state N = 0 is not marked: it is unstable for the logistic curve and stable for the Allee curve.](../../../figures/ecology/populations/logistic-growth-and-allee-effect.svg)

## Worked example: how well is K known?

After an epidemic in 2002, counts of harbour seals (*Phoca vitulina*) in the Wadden Sea rose from 10,285 in 2003 to 23,722 in 2014. A logistic model fitted to forty years of counts gave $K=34{,}000$. With this $K$, the two counts fix $r$:

$$
r = \frac{1}{11\unit{yr}}\left[\ln\frac{23722}{34000-23722}-\ln\frac{10285}{34000-10285}\right]
= \frac{0.836+0.835}{11\unit{yr}} = 0.152\unit{yr^{-1}} .
$$

Growth would have been fastest at a count of 17,000, about 5.5 years after 2003, with $rK/4\approx1{,}300$ more seals counted each year.

The fit also gave a 95% confidence interval for $K$ from 25,000 to 43,000. Repeating the calculation at its ends gives $r=0.298$ and $r=0.124\unit{yr^{-1}}$. The curves pass through the same two counts, but for 2030 they predict 25,000 or 38,700. The upper value of $K$ agrees better with the maximum increase estimated for this species, about 13% a year or $r=0.122\unit{yr^{-1}}$. The lesson is general: while a population is still well below $K$, its growth says little about where it will stop.

## Harvesting and maximum yield

Suppose that a constant number $H$ is removed per unit time:

$$
\frac{\dd N}{\dd t} = rN\left(1-\frac NK\right)-H .
$$

Steady states satisfy $N^2-KN+HK/r=0$, so

$$
N_\pm = \frac K2\left(1\pm\sqrt{1-\frac{4H}{rK}}\right).
$$

They exist only if $H\le rK/4$. This limit is the **maximum sustainable yield**, taken from a population held at $K/2$. The upper state is stable and the lower one unstable.

Take an imaginary fish stock with $K=50{,}000$ tonnes and $r=0.4\unit{yr^{-1}}$. The maximum yield is $5{,}000$ tonnes a year. A catch of $4{,}200$ gives $N_+=35{,}000$ and $N_-=15{,}000$ tonnes. If a bad year leaves only $14{,}000$, the same catch now exceeds growth, and the stock is gone in about 14 years. With a catch of $5{,}500$, just 10% above the maximum, there is no steady state, and an untouched stock is exhausted in 40 years.

Aiming exactly at the maximum is therefore dangerous: the two states merge there, and if $r$ or $K$ has been overestimated and the catch is not reduced, the stock collapses. Removing a constant *fraction* $h$ per unit time is safer. The steady state is then $K(1-h/r)$, stable for every $h<r$, and the yield $hK(1-h/r)$ has the same maximum $rK/4$, at $h=r/2$.

## The Allee effect

In the logistic model the per capita rate is highest when the population is nearly empty. Many real populations do worse when they are sparse. Mates are hard to find, plants receive too little pollen, and animals that hunt or keep watch in groups lose the benefit. An increase of individual fitness with population size or density, at low numbers, is an **Allee effect**, after Warder Clyde Allee, who studied it in the 1930s.

It is *weak* if the per capita rate is reduced at low numbers but stays positive, and *strong* if it becomes negative below a critical size $A$. A simple model of the strong case, with a rate constant $s>0$ and $0<A<K$, is

$$
\frac{\dd N}{\dd t} = sN\left(1-\frac NK\right)\left(\frac NA-1\right).
$$

Now there are three steady states. Differentiating the right side gives $-s$ at $N=0$, $s(1-A/K)$ at $N=A$ and $-s(K/A-1)$ at $N=K$. Zero and $K$ are stable; $A$ is unstable and separates them. A population pushed below $A$ declines to extinction even if whatever pushed it has gone. For the same reason, an introduction of too few individuals can fail in a habitat that could support many.

## Common mistakes and limits

- **"The population grows fastest when it is smallest."** In the logistic model this is true per individual. The number added per unit time is greatest at $K/2$.
- **Taking $K$ as a constant of nature.** It differs between places, seasons and years.
- **Expecting an exact S.** The straight-line fall of the per capita rate is an assumption. In many species crowding acts mainly near $K$, and the fastest growth is then above $K/2$.
- **Forgetting delays.** The continuous model approaches $K$ without crossing it. Real populations often overshoot, because crowding today affects births later. In a step-by-step version, the [logistic map](../../mechanics/nonlinear-dynamics-and-chaos/logistic-map.md), a large growth rate produces cycles and even chaos.
- **Confusing regulation with any cause of death.** A frost that kills the same fraction at every density lowers numbers, but the fraction does not rise with crowding.

## Connections

The page adds one limit to [exponential population growth](exponential-population-growth.md) and uses the [stability of ODE solutions](../../differential-equations/ordinary-differential-equations/stability-of-ode-solutions.md). The loss of the steady state at $H=rK/4$ is a saddle-node [bifurcation](../../mechanics/nonlinear-dynamics-and-chaos/bifurcations.md). Adding a second species that uses the same resources gives the model of *interspecific competition*; adding a predator gives *predator–prey dynamics*, where the prey's own limit damps the cycles. The equation for occupied patches in *metapopulations* has the same form, and the Allee effect returns in the *extinction of small populations*.
