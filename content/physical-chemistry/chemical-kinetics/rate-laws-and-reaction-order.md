---
id: physical-chemistry/chemical-kinetics/rate-laws-and-reaction-order
title: "Rate laws and reaction order"
summary: "How the rate depends on concentrations, the rate constant and its units, and finding orders by initial rates and isolation."
prerequisites: [physical-chemistry/chemical-kinetics/rate-of-reaction]
tags: [chemical-kinetics, rate-law, reaction-order, rate-constant, initial-rates]
aliases: ["Legge cinetica", "Equazione cinetica e ordine di reazione", "Legge di velocità"]
references:
  - title: "Chemistry 2e, Rate Laws"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68789/index.cnxml"
    license: "CC-BY-4.0"
    note: "Rate law, orders, units of k, initial rates; laws of NO2 + CO, 2 NO + Cl2 and NO + O3, with the rate constant of the last at 25 °C."
  - title: "Rate equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rate_equation"
    license: "CC-BY-SA-4.0"
    note: "Isolation (flooding) method, log-log plot of initial rates, order 1.5 for acetaldehyde pyrolysis, order −1 in oxygen for ozone decomposition."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Most reactions slow down as their reactants are used up, and go faster when more reactant is supplied. A **rate law** turns this observation into an equation: it gives the rate of reaction as a function of the concentrations present at that moment, at a fixed temperature. With it one can predict how fast a mixture never tried before will react.

The rate law is found by experiment. The balanced equation compares only the beginning with the end, while the rate is decided by what happens on the way, so the exponents in a rate law cannot be read from the coefficients. For the same reason the rate law is informative: it is the main evidence about the steps by which a reaction takes place.

## The rate law and the orders

For a reaction with reactants A and B, the [rate of reaction](rate-of-reaction.md) $v$ is very often found to follow a product of powers,

$$
v = k\,[\mathrm{A}]^m[\mathrm{B}]^n
$$

Here:

- $[\mathrm{A}]$ and $[\mathrm{B}]$ are the concentrations at the instant considered, in $\mathrm{mol/L}$;
- $m$ is the **order of reaction** with respect to A, and $n$ the order with respect to B. They are pure numbers;
- $m+n$ is the **overall order**;
- $k$ is the **rate constant**. It does not depend on the concentrations of A and B, but it changes with temperature, with the solvent, and with the presence of a catalyst.

The order tells how sensitive the rate is to one substance. Doubling $[\mathrm{A}]$ multiplies the rate by $2^m$: no change for order zero, twice for order one, four times for order two.

Some measured rate laws show how loosely the orders are tied to the coefficients.

| Reaction | Rate law | Comment |
|---|---|---|
| $\mathrm{NO + O_3 \rightarrow NO_2 + O_2}$ | $k[\mathrm{NO}][\mathrm{O_3}]$ | orders equal to the coefficients |
| $\mathrm{2\,NO + Cl_2 \rightarrow 2\,NOCl}$ | $k[\mathrm{NO}]^2[\mathrm{Cl_2}]$ | orders equal to the coefficients |
| $\mathrm{NO_2 + CO \rightarrow NO + CO_2}$ (100 °C) | $k[\mathrm{NO_2}]^2$ | zero order in $\mathrm{CO}$, a reactant |
| $\mathrm{CH_3CHO \rightarrow CH_4 + CO}$ (pyrolysis) | $k[\mathrm{CH_3CHO}]^{3/2}$ | fractional order |
| $\mathrm{2\,O_3 \rightarrow 3\,O_2}$ (excess $\mathrm{O_2}$) | $k[\mathrm{O_3}]^2[\mathrm{O_2}]^{-1}$ | negative order in the product |

The last line shows that a rate law can contain products. It can also contain catalysts, which do not appear in the balanced equation at all.

## Units of the rate constant

The rate always has the dimension concentration/time, so the units of $k$ must compensate for the powers of concentration. For overall order $N$,

$$
[k] = \frac{\mathrm{mol\,L^{-1}\,s^{-1}}}{(\mathrm{mol\,L^{-1}})^{N}} = \mathrm{(mol/L)^{1-N}\,s^{-1}}
$$

| Overall order | Unit of $k$ |
|---|---|
| 0 | $\mathrm{mol\,L^{-1}\,s^{-1}}$ |
| 1 | $\mathrm{s^{-1}}$ |
| 2 | $\mathrm{L\,mol^{-1}\,s^{-1}}$ |
| 3 | $\mathrm{L^2\,mol^{-2}\,s^{-1}}$ |

Two consequences are useful. The unit of a tabulated $k$ reveals the overall order. And rate constants of different overall order cannot be compared: asking whether $5\unit{s^{-1}}$ is larger than $5\unit{L\,mol^{-1}\,s^{-1}}$ is like comparing a length with an area. What can be compared are the rates, once concentrations are given.

For gas reactions concentrations are often counted in molecules per cubic centimetre. Dividing by the Avogadro constant and converting litres, $1\unit{L\,mol^{-1}\,s^{-1}} = 1.66\times10^{-21}\unit{cm^3\,s^{-1}}$ per molecule.

## Finding orders from initial rates

Once a reaction has run for a while its mixture contains products, all the concentrations have changed together, and it is hard to tell which one is responsible for the change in rate. The **method of initial rates** avoids this. Several mixtures are prepared, and for each the rate is measured at the very start, while the composition is still the known initial one. Between two mixtures only one concentration is changed.

If runs 1 and 2 have the same $[\mathrm{B}]_0$, dividing one rate law by the other removes $k$ and B:

$$
\frac{v_2}{v_1} = \left(\frac{[\mathrm{A}]_{0,2}}{[\mathrm{A}]_{0,1}}\right)^{m}
\qquad\Rightarrow\qquad
m = \frac{\ln(v_2/v_1)}{\ln\left([\mathrm{A}]_{0,2}/[\mathrm{A}]_{0,1}\right)}
$$

With more than two runs, a graph uses all of them. Taking logarithms of the rate law at fixed $[\mathrm{B}]_0$,

$$
\log_{10} v = m\log_{10}[\mathrm{A}]_0 + \log_{10}\left(k[\mathrm{B}]_0^{\,n}\right)
$$

(each quantity divided by its unit), so $\log_{10}v$ against $\log_{10}[\mathrm{A}]_0$ is a straight line of slope $m$.

![Initial rates on logarithmic scales for the reaction of nitrogen monoxide with chlorine, from constructed data. Circles: NO varied with chlorine at 0.015 mol/L, slope 1.98, second order. Squares: chlorine varied with NO at 0.020 mol/L, slope 0.98, first order. The dotted horizontal line shows what a zero-order reactant would give.](../../../figures/physical-chemistry/chemical-kinetics/orders-from-log-log-plot.svg)

## Worked example: nitrogen monoxide and chlorine

The rates below are constructed to resemble an experiment with an uncertainty of a few per cent. The reaction is $\mathrm{2\,NO + Cl_2 \rightarrow 2\,NOCl}$, and $v$ is the rate of reaction (the consumption of $\mathrm{Cl_2}$).

| Run | $[\mathrm{NO}]_0$ / $\mathrm{(mol/L)}$ | $[\mathrm{Cl_2}]_0$ / $\mathrm{(mol/L)}$ | $v_0$ / $\mathrm{(mol\,L^{-1}\,s^{-1})}$ |
|---|---|---|---|
| 1 | 0.020 | 0.015 | $2.36\times10^{-5}$ |
| 2 | 0.040 | 0.015 | $9.71\times10^{-5}$ |
| 3 | 0.020 | 0.060 | $9.30\times10^{-5}$ |
| 4 | 0.030 | 0.030 | $1.10\times10^{-4}$ |

**Order in NO** (runs 1 and 2): the rate grows by $9.71/2.36 = 4.11$ when the concentration doubles, so $m = \ln 4.11/\ln 2 = 2.04$, that is, 2 within the uncertainty.

**Order in chlorine** (runs 1 and 3): the rate grows by $3.94$ when the concentration is multiplied by 4, so $n = \ln 3.94/\ln 4 = 0.99$, that is, 1.

**Rate constant**: $k = v_0/([\mathrm{NO}]_0^2[\mathrm{Cl_2}]_0)$ gives $3.93$, $4.05$ and $3.88$ in runs 1 to 3. The mean is $k = 3.95\unit{L^2\,mol^{-2}\,s^{-1}}$.

**Check**: run 4 has not been used yet. The law predicts

$$
v_0 = 3.95\times(0.030)^2\times0.030 = 1.07\times10^{-4}\unit{mol\,L^{-1}\,s^{-1}}
$$

within $3\%$ of the measured value. A rate law should be tested in this way, on a mixture that did not serve to build it.

How precise is an order? If each rate has a relative uncertainty of $5\%$, their ratio is uncertain by about $\sqrt2\times5\% = 7\%$, and the order by $0.07/\ln(\text{ratio of concentrations})$. That is $0.10$ if the concentration is doubled, but only $0.03$ if it is changed tenfold. Wide concentration ranges are what distinguishes order 1 from order 1.2.

## Isolating one reactant

In the **isolation method** all the reactants but one are present in large excess. Their concentrations then hardly change during the whole run, and can be absorbed in the constant:

$$
v = k[\mathrm{A}]^m[\mathrm{B}]^n \approx k'[\mathrm{A}]^m, \qquad k' = k[\mathrm{B}]_0^{\,n}
$$

The reaction behaves as if it had order $m$ only. When $m = 1$ this is called **pseudo-first-order** behaviour, and $k'$, in $\mathrm{s^{-1}}$, is the pseudo-first-order rate constant. Repeating the experiment with other excess concentrations of B and plotting $k'$ against $[\mathrm{B}]_0$ gives $n$ and $k$: for $n=1$ the graph is a straight line of slope $k$.

As an example take $\mathrm{NO + O_3}$, first order in each, with $k = 2.20\times10^7\unit{L\,mol^{-1}\,s^{-1}}$ at $25\,^\circ\mathrm{C}$. With $[\mathrm{NO}]_0 = 1.0\times10^{-6}\unit{mol/L}$ and $[\mathrm{O_3}]_0 = 1.0\times10^{-8}\unit{mol/L}$, even complete reaction of the ozone lowers $[\mathrm{NO}]$ by just $1\%$. So

$$
k' = 2.20\times10^7\unit{L\,mol^{-1}\,s^{-1}}\times1.0\times10^{-6}\unit{mol/L} = 22\unit{s^{-1}}
$$

and the initial rate is $22\times1.0\times10^{-8} = 2.2\times10^{-7}\unit{mol\,L^{-1}\,s^{-1}}$.

A reactant that is also the solvent is isolated automatically. In dilute aqueous solution $[\mathrm{H_2O}]\approx55\unit{mol/L}$ stays constant, and the order in water remains hidden inside $k'$.

## When there is no single order

Not every rate law is a product of powers. A common form, met when a reactant must first occupy a limited number of sites on a surface or an enzyme, is

$$
v = \frac{a[\mathrm{A}]}{1+b[\mathrm{A}]}
$$

with $a$ and $b$ constants. The log-log slope can still be calculated at each concentration, as an *apparent order*:

$$
\frac{\dd\ln v}{\dd\ln[\mathrm{A}]} = 1 - \frac{b[\mathrm{A}]}{1+b[\mathrm{A}]} = \frac{1}{1+b[\mathrm{A}]}
$$

It is 1 when $b[\mathrm{A}]\ll1$ and 0 when $b[\mathrm{A}]\gg1$. This is where most zero-order behaviour comes from: the sites are full, so more A cannot help. It also explains why zero order cannot last until the reactant is exhausted. An order is therefore a statement about a *range* of concentrations.

## Common mistakes

- **Copying coefficients into exponents.** It works for single-step reactions, and by coincidence for some others; the table above has counterexamples.
- **Confusing the rate with the rate constant.** The rate changes during the reaction; $k$ does not, at fixed temperature.
- **Thinking that a zero-order reactant is unnecessary.** Without $\mathrm{CO}$ the reaction in the table could not form $\mathrm{CO_2}$. Zero order says that the rate does not depend on *how much* is present, within the range studied.
- **Losing a factor of 2.** Some authors define $k$ with the rate of consumption of a reactant instead of $v$. For NO above, $-\dd[\mathrm{NO}]/\dd t = 2v = 2k[\mathrm{NO}]^2[\mathrm{Cl_2}]$, so the constant they report is twice ours. Always check the definition.
- **Using a forward rate law near equilibrium.** The reverse reaction then contributes to the net rate and needs its own term.

## Connections

This page builds on the [rate of reaction](rate-of-reaction.md) and its stoichiometric numbers. *Integrated rate laws* solve $v = k[\mathrm{A}]^m$ as a differential equation, giving concentrations at any time and a second way to find the order. The *Arrhenius equation* describes how $k$ varies with temperature. *Elementary reactions and mechanisms* explain why orders have the values they do, including zero, fractional and negative ones. The saturating law of the last section returns in the *Langmuir isotherm* and in enzyme kinetics.
