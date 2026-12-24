---
id: biochemistry/enzymes/michaelis-menten-kinetics
title: "Michaelis-Menten kinetics"
summary: "The saturation of an enzyme by its substrate, derived with the steady-state approximation, and the meaning of the Michaelis constant and turnover number."
prerequisites: [biochemistry/enzymes/enzyme-catalysis, physical-chemistry/chemical-kinetics/steady-state-approximation]
tags: [enzyme-kinetics, michaelis-constant, turnover-number, steady-state, saturation]
aliases: [equazione di Michaelis-Menten, cinetica enzimatica, costante di Michaelis]
references:
  - title: "Beyond the Michaelis-Menten equation: Accurate and efficient estimation of enzyme kinetic parameters"
    author: "Boseung Choi, Grzegorz A. Rempala, Jae Kyoung Kim"
    url: "https://doi.org/10.1038/s41598-017-17072-z"
    license: "CC-BY-4.0"
    note: "Mechanism, definitions of K_M and k_cat, Briggs-Haldane derivation, condition of low enzyme, specificity constants of chymotrypsin, urease and fumarase."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Add more substrate to a fixed amount of enzyme and the reaction speeds up, at first in proportion. Then the gain shrinks, and in the end further substrate makes no difference. The reason is that each enzyme molecule needs a certain time for one cycle. A ticket office behaves in the same way: when few people arrive, the number served per hour depends on the arrivals; when there is a queue, it depends only on how fast the clerks work.

The **Michaelis-Menten equation** describes this saturation with two numbers, one for the speed of the busy enzyme and one for the concentration of substrate that keeps it half busy.

## Mechanism and assumptions

An enzyme $\mathrm{E}$ binds its substrate $\mathrm{S}$ reversibly, and the complex $\mathrm{ES}$ gives the product $\mathrm{P}$ and the free enzyme, as in [enzyme catalysis](enzyme-catalysis.md):

$$
\mathrm{E + S} \underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}} \mathrm{ES} \overset{k_\text{cat}}{\longrightarrow} \mathrm{E + P}
$$

Here $k_1$ is in $\mathrm{L\,mol^{-1}\,s^{-1}}$, $k_{-1}$ and $k_\text{cat}$ in $\mathrm{s^{-1}}$, and square brackets are concentrations in $\mathrm{mol/L}$. Three assumptions are made.

1. The rate is measured at the beginning, when there is almost no product. The reverse reaction can then be left out. This is the **initial rate** $v$.
2. The enzyme is scarce compared with the substrate. Little substrate is tied up in the complex, and $[\mathrm{S}]$ is practically the concentration that was added.
3. After a very short time $[\mathrm{ES}]$ changes slowly compared with the rates at which the complex is formed and consumed: the [steady-state approximation](../../physical-chemistry/chemical-kinetics/steady-state-approximation.md) applies to it.

## Derivation

The rate of the reaction is that of the last step, $v = k_\text{cat}[\mathrm{ES}]$. The concentration of the complex is not known, but the total concentration of enzyme is:

$$
[\mathrm{E}]_\text{T} = [\mathrm{E}] + [\mathrm{ES}]
$$

In the steady state, formation and consumption of $\mathrm{ES}$ balance:

$$
k_1[\mathrm{E}][\mathrm{S}] = (k_{-1}+k_\text{cat})[\mathrm{ES}]
$$

Collect the rate constants in one quantity, the **Michaelis constant**:

$$
K_\text{M} = \frac{k_{-1}+k_\text{cat}}{k_1}
$$

It is a concentration, in $\mathrm{mol/L}$, since $\mathrm{s^{-1}}/(\mathrm{L\,mol^{-1}\,s^{-1}}) = \mathrm{mol/L}$. The balance becomes $[\mathrm{E}] = K_\text{M}[\mathrm{ES}]/[\mathrm{S}]$. Put this in the total:

$$
[\mathrm{E}]_\text{T} = [\mathrm{ES}]\left(\frac{K_\text{M}}{[\mathrm{S}]}+1\right)
\quad\Rightarrow\quad
[\mathrm{ES}] = \frac{[\mathrm{E}]_\text{T}[\mathrm{S}]}{K_\text{M}+[\mathrm{S}]}
$$

Multiplying by $k_\text{cat}$ gives the result:

$$
v = \frac{v_\text{max}[\mathrm{S}]}{K_\text{M}+[\mathrm{S}]}, \qquad v_\text{max} = k_\text{cat}[\mathrm{E}]_\text{T}
$$

The **maximum rate** $v_\text{max}$, in $\mathrm{mol\,L^{-1}\,s^{-1}}$, would be reached if every enzyme molecule were in the form $\mathrm{ES}$. At any other concentration $v/v_\text{max}$ is the fraction of enzyme that is occupied.

## Reading the curve

Three points fix the shape of the curve, a branch of a hyperbola.

- **Little substrate**, $[\mathrm{S}] \ll K_\text{M}$: $v \approx (k_\text{cat}/K_\text{M})[\mathrm{E}]_\text{T}[\mathrm{S}]$. The reaction is first order in the substrate, and most of the enzyme is free.
- **Half saturation**, $[\mathrm{S}] = K_\text{M}$: $v = v_\text{max}/2$. This is the practical meaning of $K_\text{M}$.
- **Much substrate**, $[\mathrm{S}] \gg K_\text{M}$: $v \approx v_\text{max}$, zero order in the substrate.

The approach to the plateau is slow. The rate is $10\%$ of $v_\text{max}$ at $[\mathrm{S}] = K_\text{M}/9$ and $90\%$ at $9K_\text{M}$, so the substrate must increase $81$ times to go from one to the other.

![Left: rate against substrate concentration in reduced units. The solid curve starts along the dotted line, whose slope corresponds to k_cat/K_M, reaches half the maximum at one K_M, and is still visibly below the dashed plateau at ten K_M. Right: fraction of enzyme in the complex after mixing, for three constant substrate concentrations and the rate constants of the worked example; the steady state is reached within a few milliseconds.](../../../figures/biochemistry/enzymes/saturation-curve-and-pre-steady-state.svg)

## What the constants mean

**The turnover number** $k_\text{cat}$ is the largest number of substrate molecules that one active site converts per second. Its inverse is the time of one cycle at saturation. In mechanisms with more steps after binding the equation keeps its form, but $k_\text{cat}$ becomes a combination of several rate constants, dominated by the slowest step.

**The Michaelis constant** is often called the affinity of the enzyme for the substrate. This needs care. The dissociation constant of the complex, here as a concentration, is $K_S = k_{-1}/k_1$, so

$$
K_\text{M} = K_S + \frac{k_\text{cat}}{k_1}
$$

In this mechanism $K_\text{M}$ is never smaller than $K_S$. The two nearly coincide if $k_\text{cat} \ll k_{-1}$, that is, if the substrate leaves many times before it reacts. Then binding is a pre-equilibrium.

**The specificity constant** $k_\text{cat}/K_\text{M}$, in $\mathrm{L\,mol^{-1}\,s^{-1}}$, is the second-order rate constant for free enzyme meeting free substrate. When two substrates compete for the same enzyme, the ratio of their rates is the ratio of $(k_\text{cat}/K_\text{M})[\mathrm{S}]$, at any degree of saturation. It has an upper limit:

$$
\frac{k_\text{cat}}{K_\text{M}} = k_1\,\frac{k_\text{cat}}{k_{-1}+k_\text{cat}} < k_1
$$

An enzyme cannot convert molecules faster than it meets them, and $k_1$ cannot exceed the rate of encounter by diffusion, typically of the order of $10^8$ to $10^{10}\unit{L\,mol^{-1}\,s^{-1}}$ in water. Reported values cover an enormous range: about $0.12$ for chymotrypsin with a poor substrate (the ethyl ester of N-acetylglycine), $4\times10^5$ for urease with urea, and $1.6\times10^8\unit{L\,mol^{-1}\,s^{-1}}$ for fumarase with fumarate. The last lies at the lower end of the diffusion range: a sizeable share of the encounters must lead to product.

## Worked example

Take an imaginary enzyme with $k_1 = 1.0\times10^7\unit{L\,mol^{-1}\,s^{-1}}$, $k_{-1} = 900\unit{s^{-1}}$, $k_\text{cat} = 100\unit{s^{-1}}$ and $[\mathrm{E}]_\text{T} = 1.0\times10^{-8}\unit{mol/L}$. Then

$$
K_\text{M} = \frac{900+100}{1.0\times10^7} = 1.0\times10^{-4}\unit{mol/L}, \qquad v_\text{max} = 100\times1.0\times10^{-8} = 1.0\times10^{-6}\unit{mol\,L^{-1}\,s^{-1}}
$$

while $K_S = 9.0\times10^{-5}\unit{mol/L}$, $10\%$ smaller. At $[\mathrm{S}] = 5.0\times10^{-5}\unit{mol/L}$ the rate is $v = v_\text{max}\times0.50/1.50 = 3.3\times10^{-7}\unit{mol\,L^{-1}\,s^{-1}}$.

*Is the steady state reached in time?* With $[\mathrm{S}]$ constant, $[\mathrm{ES}]$ approaches its final value as $1-e^{-t/\tau}$, with $1/\tau = k_1[\mathrm{S}]+k_{-1}+k_\text{cat} = 1500\unit{s^{-1}}$ and $\tau = 0.67\unit{ms}$. In that time a negligible part of the substrate has reacted. Integrating the full rate equations of the mechanism numerically gives, after $20\unit{ms}$, a rate of $3.33\times10^{-7}\unit{mol\,L^{-1}\,s^{-1}}$, equal to the formula.

*How long does it take to use half of the substrate?* If the product neither inhibits nor reacts back, $-\dd[\mathrm{S}]/\dd t = v$ can be integrated by separating variables:

$$
v_\text{max}\,t = [\mathrm{S}]_0-[\mathrm{S}] + K_\text{M}\ln\frac{[\mathrm{S}]_0}{[\mathrm{S}]}
$$

The first part is the zero-order law, the logarithm the first-order one. Starting from $1.0\times10^{-4}\unit{mol/L}$, half is consumed after $(0.50+\ln2)\times10^{-4}/10^{-6} = 119\unit{s}$. The numerical integration agrees.

## Measuring the parameters

One measures $v$ at several $[\mathrm{S}]$, from well below to well above $K_\text{M}$, with the same amount of enzyme, and fits the curve by non-linear regression. If all the points are at low $[\mathrm{S}]$, only the ratio $v_\text{max}/K_\text{M}$ can be found; if all are near the plateau, only $v_\text{max}$.

Taking the reciprocal of the equation gives a straight line, the **Lineweaver-Burk** plot:

$$
\frac1v = \frac{K_\text{M}}{v_\text{max}}\,\frac{1}{[\mathrm{S}]}+\frac{1}{v_\text{max}}
$$

The intercept on the vertical axis is $1/v_\text{max}$ and that on the horizontal axis $-1/K_\text{M}$. The plot is good for showing patterns, but poor for fitting without weights: reciprocals magnify the errors of the smallest rates, which then pull the line the most.

To obtain $k_\text{cat}$ from $v_\text{max}$ the concentration of *active* sites is needed. An impure or partly dead sample gives too small a value.

## Common mistakes and limits

- **Taking $v_\text{max}$ as a property of the enzyme.** It is proportional to the amount of enzyme. The property is $k_\text{cat}$.
- **Taking $K_\text{M}$ as half of $v_\text{max}$.** It is a concentration, the one at which the rate is half the maximum.
- **Using the equation with much enzyme.** The condition is $[\mathrm{E}]_\text{T} \ll K_\text{M}+[\mathrm{S}]_0$. In the example, with $[\mathrm{E}]_\text{T} = 2\times10^{-4}$ and $[\mathrm{S}]_0 = 5\times10^{-5}\unit{mol/L}$, the formula with the initial $[\mathrm{S}]_0$ gives more than twice the highest rate found by integrating the mechanism. Such ratios can occur inside cells.
- **Quoting constants without conditions.** Both parameters depend on temperature, pH and the ions present.
- **Expecting every enzyme to follow the curve.** Enzymes whose sites influence one another give sigmoidal curves, and some are slowed by an excess of substrate.
- **Taking a good fit as proof of the mechanism.** Many schemes with more steps lead to the same hyperbola.

## Connections

This is the [steady-state approximation](../../physical-chemistry/chemical-kinetics/steady-state-approximation.md) applied to the cycle described in [enzyme catalysis](enzyme-catalysis.md); the saturation is that of any catalyst with a limited number of sites. *Enzyme inhibition* studies how other molecules change $v_\text{max}$ and $K_\text{M}$, and *cooperativity and allosteric regulation* the enzymes that do not follow a hyperbola. The upper limit of the specificity constant comes from *diffusion-controlled reactions*.
