---
id: climate-science/feedbacks-and-sensitivity/climate-feedbacks
title: "Climate feedbacks and the Planck response"
summary: "The feedback framework: forcing, response and feedback parameters, the stabilising Planck response, and how feedbacks add."
prerequisites: [climate-science/climate-system-and-forcing/radiative-forcing]
tags: [climate, feedbacks, planck-response, climate-sensitivity]
aliases: [retroazioni climatiche, feedback climatici, risposta di Planck]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Climate change feedbacks"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climate_change_feedbacks"
    license: "CC-BY-SA-4.0"
    note: "Sign convention and linear sum, Planck response about -3.8 from the derivative of the Stefan-Boltzmann law, water vapour 1.85, albedo 0.35, cloud 0.42 W/m2/K with ranges."
  - title: "Climate sensitivity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climate_sensitivity"
    license: "CC-BY-SA-4.0"
    note: "About 1 C for doubled carbon dioxide without feedbacks; assessed sensitivity 3 C, range 2.5 to 4 C (IPCC 2021)."
---

Push a ball lying at the bottom of a bowl and it moves until the slope balances your push. How far it goes depends on the push and on the steepness of the bowl. The climate is similar. A forcing pushes it out of balance, the temperature rises, and the planet radiates more until it balances the push. The steepness of the bowl is the rate at which the energy lost to space increases with temperature.

That rate is not fixed by the law of thermal radiation alone. A warmer world has more water vapour, less ice and different clouds, and each of these changes the energy budget again. These are the **feedbacks**. Most of them make the bowl shallower, so the same push moves the climate further.

## Forcing, response and feedback parameter

Let $N$ be the net downward radiation at the top of the atmosphere, averaged over the globe, in $\mathrm{W/m^2}$. In equilibrium $N=0$. It depends on the external agent, whose effect is the [radiative forcing](../climate-system-and-forcing/radiative-forcing.md) $\Delta F$, on the surface temperature $T$, and on properties $x_i$ of the climate that change with temperature: water vapour, ice, clouds and so on. For a small change, expand to first order:

$$
N=\Delta F+\left(\frac{\partial N}{\partial T}+\sum_i\frac{\partial N}{\partial x_i}\frac{\dd x_i}{\dd T}\right)\Delta T .
$$

Each term in the bracket is a **feedback parameter**, in $\mathrm{W\,m^{-2}\,K^{-1}}$:

$$
N=\Delta F+\lambda\,\Delta T,\qquad \lambda=\lambda_P+\sum_i\lambda_i .
$$

In this convention $\lambda$ multiplies the warming in the *net downward* flux. A positive term amplifies a change, a negative one damps it. Many texts, including the page on [climate models](../../geophysics/climate-and-energy/climate-models.md), use the opposite sign and write $N=F-\lambda T$. Check before copying a number.

A new equilibrium has $N=0$, so

$$
\Delta T_\text{eq}=-\frac{\Delta F}{\lambda}.
$$

It exists and is stable only if $\lambda<0$. Then a planet that is too warm loses energy and cools back. The time needed depends on the heat capacity, not on $\lambda$ alone.

Three assumptions are hidden here: the changes are small, each $x_i$ is a function of the global mean temperature, and only processes that act within the time considered are included. Slow ones, such as the retreat of ice sheets, are usually left out.

## The Planck response

The first term is what would happen if the whole troposphere warmed as much as the surface and nothing else changed. The planet would simply emit more. Write the outgoing infrared as $\epsilon\sigma T^4$, with $T=288\unit{K}$ the surface temperature and $\epsilon\approx0.61$ the effective emissivity that sums up the greenhouse effect. Then

$$
\lambda_P=-\frac{\dd}{\dd T}\left(\epsilon\sigma T^4\right)=-4\epsilon\sigma T^3\approx-3.3\unit{W\,m^{-2}\,K^{-1}} .
$$

If the planet is treated as a black body at its emission temperature of $255\unit{K}$, the result is $-4\sigma(255)^3=-3.8$. The difference comes from what is held fixed. The first version assumes that emission from every level grows in the same proportion as $T^4$ at the surface. Detailed radiation calculations give values nearer to the first, and in what follows $\lambda_P=-3.3$, with size $\lambda_0=3.3$.

The Planck response is the great stabiliser of the climate. Some authors do not call it a feedback at all, but the reference to which feedbacks are compared. With it alone, a doubling of carbon dioxide, $\Delta F=3.9\unit{W/m^2}$, would warm the surface by $3.9/3.3\approx1.2\unit{K}$. This number is hardly disputed.

## How feedbacks combine

Divide by $\lambda_0$ and define the dimensionless **feedback factors** $f_i=\lambda_i/\lambda_0$. With $\Delta T_0=\Delta F/\lambda_0$ the warming from the Planck response alone,

$$
\Delta T_\text{eq}=\frac{\Delta T_0}{1-f},\qquad f=\sum_if_i .
$$

There is another way to see it. The warming $\Delta T_0$ changes the $x_i$, which act as an extra forcing and add $f\Delta T_0$. This warming adds $f^2\Delta T_0$, and so on. For $|f|<1$ the sum $1+f+f^2+\dots$ is $1/(1-f)$. A positive feedback does not mean a runaway: each round is smaller than the last. It would run away only if $f$ reached $1$, that is, if $\lambda$ reached zero.

**Parameters add, warmings do not.** Take rounded values, in $\mathrm{W\,m^{-2}\,K^{-1}}$: [water vapour](water-vapour-feedback.md) $+1.85$ with [lapse rate](lapse-rate-feedback.md) $-0.80$, [surface albedo](ice-albedo-feedback.md) $+0.35$, [clouds](cloud-feedbacks.md) $+0.42$.

| Feedbacks included | $\lambda_i$ | $f$ | Amplification $1/(1-f)$ |
|---|---|---|---|
| vapour and lapse rate | $1.05$ | $0.32$ | $1.47$ |
| surface albedo | $0.35$ | $0.11$ | $1.12$ |
| clouds | $0.42$ | $0.13$ | $1.15$ |
| all together | $1.82$ | $0.55$ | $2.23$ |

Multiplying the three separate amplifications gives $1.88$, not $2.23$. Each feedback also acts on the warming produced by the others. For the same reason there is no unique answer to "how many degrees are due to clouds": it depends on whether clouds are added first or last.

![Left: imbalance N against warming for the same forcing and three values of the feedback parameter; the climate moves down each line and stops where N is zero. Right: equilibrium warming against the feedback factor for doubled carbon dioxide; equal steps in f give growing steps in temperature](../../../figures/climate-science/feedbacks-and-sensitivity/feedback-lines-and-gain.svg)

## Worked example: from feedbacks to sensitivity

With the values of the table, $\lambda=-3.3+1.82=-1.48$, and a doubling of carbon dioxide gives $3.93/1.48\approx2.7\unit{K}$.

The [Sixth Assessment Report](https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-7/) of the IPCC (2021) combined several estimates of each process and found $\lambda=-1.16\unit{W\,m^{-2}\,K^{-1}}$, with a very likely range from $-1.81$ to $-0.51$. The middle value gives

$$
\Delta T_\text{eq}=\frac{3.93}{1.16}\approx3.4\unit{K}.
$$

The difference between our sum and this one is $0.3\unit{W\,m^{-2}\,K^{-1}}$. It comes mainly from the vapour and lapse-rate terms, which are taken here from separate sources. It moves the result by $0.7\unit{K}$, a good measure of how delicate the subtraction is.

The ends of the range give $2.2$ and $7.7\unit{K}$. The range of $\lambda$ is symmetric about $-1.16$, but the range of warming is not. It stretches towards high values, because $\Delta T$ varies as $1/\lambda$. Halving the uncertainty of $f$ helps much more against the high values than against the low ones. Evidence from the observed warming and from past climates makes the highest values unlikely, and the final assessment of the [equilibrium climate sensitivity](equilibrium-climate-sensitivity.md) is $3\unit{K}$, with a likely range of $2.5$ to $4\unit{K}$.

## How feedbacks are measured

- **In models.** Multiply carbon dioxide suddenly, let the model run, and plot $N$ against $\Delta T$ year by year. The points fall near a line. Its intercept at $\Delta T=0$ is the forcing and its slope is $\lambda$, as in the left panel of the figure.
- **By components.** Radiation codes give $\partial N/\partial x_i$, called a *radiative kernel*. Multiplying by the change of $x_i$ per kelvin gives each $\lambda_i$.
- **From observations.** Satellites have measured $N$ since around 2000, and thermometers and ocean probes record temperature and stored heat. Year-to-year variations, mainly El Niño, tell how $N$ responds, but the response to a brief local warming can differ from that to a lasting global one.

## Limits of the linear picture

In many models the points bend: $\lambda$ becomes less negative as centuries pass. The main reason is the pattern of warming. Some ocean regions warm late, and a kelvin there changes clouds differently from a kelvin elsewhere. This **pattern effect** means that the recent past may underestimate the final response. The parameter also depends on the starting climate, since a world with more ice has a stronger albedo feedback.

## Common mistakes

- **"Positive feedback" as "good" or as "unstable".** It means only that a change is amplified.
- **Confusing forcing and feedback.** Vapour evaporated by warming is a feedback; the carbon dioxide emitted by a power station is a forcing.
- **Mixing sign conventions** when adding values from different sources.
- **Using $\Delta T_\text{eq}$ for today's warming.** The ocean is still taking up heat, so the present response is smaller. [Energy balance models](energy-balance-models.md) include this delay.
